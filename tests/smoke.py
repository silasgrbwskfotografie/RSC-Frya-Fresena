"""Rauchtest gegen einen laufenden Testserver (nur in GitHub Actions, nie gegen den echten Server).
Prüft Start, Webseite, Anmeldung, Hub, Rechte, Bestätigung für Downloads und dass dabei kein Serverfehler entsteht.
Aufruf: python tests/smoke.py http://127.0.0.1:8765 <Admin-Benutzer> <Admin-Passwort>"""
import base64
import hashlib
import http.cookiejar
import json
import re
import sys
import urllib.error
import urllib.request

BASE, USER, PW = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
jar = http.cookiejar.CookieJar()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **kw):
        return None


op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), NoRedirect)


def req(path, method="GET", data=None, headers=None):
    body = json.dumps(data).encode() if isinstance(data, dict) else data
    r = urllib.request.Request(BASE + path, data=body, method=method, headers={"Content-Type": "application/json", **(headers or {})})
    try:
        with op.open(r, timeout=20) as res:
            return res.status, dict(res.headers), res.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def check(cond, name):
    if not cond:
        raise SystemExit(f"FEHLER: {name}")
    print("ok  ", name)


def solve():
    st, _, b = req("/pow")
    d = json.loads(b)
    lim, n = 0xffffffff >> d["d"], 0
    while int.from_bytes(hashlib.sha256(f"{d['c']}:{n}".encode()).digest()[:4], "big") > lim:
        n += 1
    return f"{d['c']}:{n}"


st, h, b = req("/healthz")
check(st == 200 and json.loads(b)["ok"], "Healthcheck")
for path in ("/", "/verein", "/reitunterricht", "/pferde", "/anlage", "/termine", "/news", "/mitgliedschaft", "/downloads", "/kontakt",
             "/impressum", "/datenschutz"):
    st, h, b = req(path)
    check(st == 200 and b"<html" in b[:400].lower(), f"Webseite {path}")
    check("script-src 'self'" in h.get("Content-Security-Policy", ""), f"CSP Webseite {path}")
    check(b"noindex" in b, f"Webseite {path} noindex (Standard)")
st, h, b = req("/reitunterricht")
check(b.count(b'<article class="pcard') == 4 and b"angebot-ponyhelden" in b, "Reitunterricht mit Angebotskarten aus den Standardtexten")
st, h, b = req("/newsletter")
check(st == 410 and "nicht mehr".encode() in b, "Newsletter eingestellt (410 mit Hinweis)")
st, h, b = req("/hallenplan")
check(st == 301 and h.get("Location", "").startswith("/termine"), "Hallenplan leitet auf Termine")
st, h, b = req("/termine/999999")
check(st == 404, "Termin ohne Anmeldung nicht erreichbar")
st, h, b = req("/robots.txt")
check(st == 200 and b"Disallow: /\n" in b and b"Allow: /\n" not in b, "robots.txt sperrt alles (Standard)")
st, h, b = req("/hub")
check(st in (302, 303) and "/login" in h.get("Location", ""), "Hub ohne Anmeldung leitet um")
st, h, b = req("/api/me")
check(st == 401, "API ohne Anmeldung 401")
st, h, b = req("/login")
check(st == 200 and b"auth.js" in b and b"pow.js" in b and b"<script>" not in b, "Login-Seite ohne Inline-Skript")
st, h, b = req("/auth/login", "POST", {"username": USER, "password": PW}, {"X-TMH": "1"})
check(st == 400, "Login ohne Mensch-Abfrage abgelehnt")
st, h, b = req("/auth/login", "POST", {"username": USER, "password": "falsch-falsch", "pow": solve()}, {"X-TMH": "1"})
check(st in (401, 429), "Login mit falschem Passwort abgelehnt")
st, h, b = req("/auth/login", "POST", {"username": USER, "password": PW, "pow": solve()}, {"X-TMH": "1"})
check(st == 200 and json.loads(b).get("ok"), "Login mit Mensch-Abfrage")
st, h, b = req("/kontakt", "POST", b"name=Test&message=Hallo&email=test%40example.org&consent=1", {"Content-Type": "application/x-www-form-urlencoded"})
check(st in (302, 303) and "gesendet=mensch" in h.get("Location", ""), "Kontakt ohne Mensch-Abfrage abgelehnt")
st, h, b = req("/hub")
check(st == 200 and b"app.js?v=" in b, "Hub mit versionierten Skripten")
check("script-src 'self'" in h.get("Content-Security-Policy", ""), "Hub mit strenger CSP")
check(not re.search(rb"\son[a-z]+=", b) and b"<script>" not in b, "Hub ohne Inline-Skripte")
for src in re.findall(rb'<script src="([^"]+)"', b):
    st2, _, _ = req("/" + src.decode().lstrip("/"))
    check(st2 == 200, f"Skript {src.decode()}")
st, h, b = req("/api/me")
check(st == 200 and json.loads(b)["is_admin"], "Eigenes Konto")
for path in ("/api/dashboard", "/api/navcounts", "/api/settings", "/api/admin/info", "/api/admin/errors",
             "/api/me/sessions", "/api/trial", "/api/trial_signups", "/api/documents", "/api/members", "/api/horses", "/api/lesson_groups", "/api/events", "/api/fee_types"):
    st, h, b = req(path)
    check(st == 200, f"API {path}")
for path, m in (("/api/transactions", "GET"), ("/api/arena_bookings", "GET"), ("/api/fees/book", "POST"),
                ("/api/boxes", "GET"), ("/api/boarding_contracts", "GET"), ("/api/nl_groups", "GET"), ("/api/newsletter", "GET")):
    st, h, b = req(path, m, {} if m == "POST" else None, {"X-TMH": "1"})
    check(st == 404, f"Ausgebaut: {m} {path}")
st, h, b = req("/api/members", "POST", {"first_name": "Test"})
check(st == 403, "Schreiben ohne X-TMH abgelehnt")
st, h, b = req("/api/members", "POST", {"first_name": "Test", "last_name": "Person", "status": "Aktiv"}, {"X-TMH": "1"})
check(st in (200, 201), "Mitglied anlegen")
svg = "data:image/svg+xml;base64," + base64.b64encode(b"<svg onload=alert(1)>").decode()
st, h, b = req("/api/upload", "POST", {"data": svg, "name": "x.svg"}, {"X-TMH": "1"})
check(st == 400, "SVG-Upload abgelehnt")
png = "data:image/png;base64," + base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"\x00" * 32).decode()
st, h, b = req("/api/upload", "POST", {"data": png, "name": "x.png", "library": False}, {"X-TMH": "1"})
check(st == 200 and json.loads(b)["path"].endswith(".png"), "PNG-Upload")
st, h, b = req("/api/backup")
check(st == 403, "Backup nur mit Bestätigung")
st, h, b = req("/api/backup/ticket", "POST", {"password": "falsch-falsch"}, {"X-TMH": "1"})
check(st == 403, "Backup-Schein mit falschem Passwort abgelehnt")
st, h, b = req("/api/export/ticket", "POST", {"password": PW}, {"X-TMH": "1"})
check(st == 200, "Export-Schein mit Passwort")
url = json.loads(b)["url"]
st, h, b = req(url)
check(st == 200 and "attachment" in h.get("Content-Disposition", "") and "members" in json.loads(b), "Export mit Schein")
st, h, b = req(url)
check(st == 403, "Schein nur einmal")
st, h, b = req("/api/restore", "POST", b"x", {"X-TMH": "1", "Content-Type": "application/octet-stream"})
check(st == 403, "Einspielen nur mit Bestätigung")
st, h, b = req("/api/admin/errors")
errs = json.loads(b)["errors"]
check(not errs, "Keine Serverfehler: " + "; ".join(f"{e['path']} {e['error']}" for e in errs))
print("Rauchtest ok")
