"""Selbsttests einzelner Funktionen (ohne laufenden Server). Aufruf: python tests/selftest.py
Läuft auch automatisch bei jedem Push (GitHub Actions, .github/workflows/pruefen.yml)."""
import base64
import hashlib
import os
import re
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ["TMH_DATA"] = tempfile.mkdtemp(prefix="hub-selbsttest-")
os.environ.setdefault("TMH_SERVER", "1")
sys.path.insert(0, str(ROOT))
import server  # noqa: E402
import website  # noqa: E402

server.init_db()
server.time.sleep = lambda s: None   # Bremse bei Fehlversuchen im Test überspringen
ok = 0


def check(cond, name):
    global ok
    if not cond:
        raise SystemExit(f"FEHLER: {name}")
    ok += 1


# Ordnernamen im Postfach (IMAP-UTF-7)
check(server.imap_utf7_decode("Entw&APw-rfe") == "Entwürfe" and server.imap_utf7_decode("A&-B") == "A&B", "UTF-7 lesen")

# Passwörter: neue Hashes, alte weiter gültig, unbekannte Stärken abgelehnt
h = server.hash_pw("geheim12345")
check(server.check_pw("geheim12345", h) and not server.check_pw("falsch", h) and not server.pw_needs_rehash(h), "scrypt neu")
salt = os.urandom(16)
old = "scrypt$" + salt.hex() + "$" + hashlib.scrypt(b"geheim12345", salt=salt, n=2 ** 14, r=8, p=1, dklen=32).hex()
check(server.check_pw("geheim12345", old) and server.pw_needs_rehash(old), "scrypt alt")
check(not server.check_pw("geheim12345", "scrypt1024$" + h.split("$", 1)[1]), "scrypt fremde Stärke")

# Erneute Bestätigung und Download-Schein
server.create_user("chef", "richtiges-pw-1", is_admin=True)
with server.db() as conn:
    uid = conn.execute("SELECT id FROM users WHERE username='chef'").fetchone()["id"]
    check(server.reauth_error(conn, {"id": uid}, "falsch", "", "127.0.0.1") == "Das Passwort stimmt nicht.", "Bestätigung falsches Passwort")
    check(server.reauth_error(conn, {"id": uid}, "richtiges-pw-1", "", "127.0.0.1") is None, "Bestätigung richtiges Passwort")
t = server.reauth_ticket_new(1, "backup")
check(not server.reauth_ticket_use(t, 2, "backup"), "Schein anderes Konto")
t = server.reauth_ticket_new(1, "backup")
check(server.reauth_ticket_use(t, 1, "backup") and not server.reauth_ticket_use(t, 1, "backup"), "Schein einmal")
t = server.reauth_ticket_new(1, "export")
check(not server.reauth_ticket_use(t, 1, "backup"), "Schein anderer Zweck")

# Mensch-Abfrage
ch = server.pow_new()
lim = 0xffffffff >> ch["d"]
n = 0
while int.from_bytes(hashlib.sha256(f"{ch['c']}:{n}".encode()).digest()[:4], "big") > lim:
    n += 1
tok = f"{ch['c']}:{n}"
check(server.pow_ok(tok), "Mensch-Abfrage gelöst")
check(not server.pow_ok(tok), "Mensch-Abfrage nur einmal")
check(not server.pow_ok("") and not server.pow_ok("a:1") and not server.pow_ok(None), "Mensch-Abfrage Unsinn")
c, _, _ = tok.rpartition(":")
fake = c[:-1] + ("0" if c[-1] != "0" else "1")
check(not server.pow_ok(f"{fake}:{n}"), "Mensch-Abfrage falsche Signatur")

# Gerätename
check(server.device_label("Mozilla/5.0 (Windows NT 10.0) Chrome/120.0 Safari/537.36") == "Chrome auf Windows", "Gerätename Windows")
check(server.device_label("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) Safari/604.1") == "Safari auf iPhone", "Gerätename iPhone")
check(server.device_label(None) == "Unbekanntes Gerät", "Gerätename leer")

# Uploads nach Inhalt
S = server.upload_sniff
check(S(b"\x89PNG\r\n\x1a\nxxxx", ".webp") == (".png", "image"), "Upload PNG")
check(S(b"%PDF-1.7", ".pdf") == (".pdf", "pdf"), "Upload PDF")
check(S(b"PK\x03\x04", ".docx") == (".docx", "office") and S(b"PK\x03\x04", ".jar") is None, "Upload ZIP")
check(S(b"Name;Ort\nA;B\n", ".csv") == (".csv", "text") and S(b"a;<script>", ".csv") is None, "Upload CSV")
check(S(b"<html><script>", ".html") is None and S(b"<svg onload=x>", ".svg") is None and S(b"MZ\x90\x00", ".exe") is None, "Upload verboten")

# Fehlerliste: nur Pfad, nie Parameter
try:
    raise ValueError("kaputt")
except ValueError as e:
    server.record_error("GET", "/api/x?geheim=1", e, {"username": "chef"})
it = server.SERVER_ERRORS[0]
check(it["path"] == "/api/x" and it["error"] == "ValueError: kaputt" and it["user"] == "chef", "Fehlerliste")
server.SERVER_ERRORS.clear()

# Beiträge: Familienbeitrag nur einmal je Familie, nichts doppelt, nur aktive Mitglieder
fts = {1: {"amount": 120.0, "per_family": 0}, 2: {"amount": 200.0, "per_family": 1}}
members = [
    {"id": 1, "status": "Aktiv", "fee_type_id": 1, "family": ""},
    {"id": 2, "status": "Aktiv", "fee_type_id": 2, "family": "Meyer"},
    {"id": 3, "status": "Aktiv", "fee_type_id": 2, "family": "meyer "},
    {"id": 4, "status": "Ausgetreten", "fee_type_id": 1, "family": ""},
    {"id": 5, "status": "Passiv", "fee_type_id": 1, "family": ""},
]
check(server.fee_plan(members, fts, set()) == [(1, 120.0), (2, 200.0), (5, 120.0)], "Beiträge Plan")
check(server.fee_plan(members, fts, {1, 2}) == [(5, 120.0)], "Beiträge nichts doppelt")

# Ausgebaut (1.8): Hallenbelegung und Finanz-Buchungen, Daten bleiben in der Datenbank
_retired = {"transactions", "arena_bookings", "boxes", "boarding_contracts", "nl_groups"}
check(_retired <= set(server.TABLES) and server.RETIRED_TABLES == _retired, "Ausgebaute Tabellen bleiben, API gesperrt")
check("## Newsletter" not in server.LEGAL_DATENSCHUTZ and "boarding_contracts" not in server.TABLE_AREAS_ANY, "Newsletter und Einsteller ausgebaut")
check("hallenplan" not in website.PAGES and website.REDIRECTS.get("hallenplan") == "/termine", "Hallenplan leitet auf Termine")

# Probereiten: ohne Einstellung zwei Vorschläge ohne Zeiten (keine Termine), Voltigieren nur mit Schalter, gesperrte Tage fallen weg
import json  # noqa: E402
with server.db() as conn:
    cfg = server.trial_config(conn)
    check([o["name"] for o in cfg["offers"]] == list(server.TRIAL_DEFAULT_OFFERS) and not server.trial_slots(conn, cfg), "Probereiten Standard ohne Termine")
    tues = date.today() + timedelta(days=1)
    while tues.weekday() != 1:
        tues += timedelta(days=1)
    server.set_setting(conn, "trial_config", json.dumps({"offers": [
        {"name": "Probestunde Reiten", "active": True, "days": [{"wd": 1, "time": "16:00"}, {"wd": 9, "time": "x"}]},
        {"name": "Voltigieren", "active": True, "volti": True, "days": [{"wd": 1, "time": "17:00"}]},
        {"name": "a|b<x>", "active": True, "days": []}], "blocked": [tues.isoformat()], "max": 1}))
    cfg = server.trial_config(conn)
    check(cfg["offers"][0]["days"] == [{"wd": 1, "time": "16:00"}] and cfg["offers"][2]["name"] == "abx", "Probereiten nur Gültiges")
    slots = server.trial_slots(conn)
    check(slots and all(o == "Probestunde Reiten" and d != tues.isoformat() for o, d, _ in slots), "Probereiten Termine ohne Volti und gesperrte Tage")
    server.set_setting(conn, "site_volti_on", "1")
    check(any(o == "Voltigieren" for o, _, _ in server.trial_slots(conn)), "Probereiten Voltigieren mit Schalter")
    server.set_setting(conn, "site_volti_on", "0")
o0, d0, t0 = slots[0]
book = lambda termin, email: server.Handler.trial_book(None, termin, "Mia Muster", "Eva Muster", email, "", "9", "keine", "Hallo")
check(book(f"{o0}|{d0}|{t0}", "") == "termin-mail", "Probereiten ohne E-Mail")
check(book(f"{o0}|2000-01-01|{t0}", "mia@example.org") == "voll", "Probereiten falscher Termin")
check(book(f"{o0}|{d0}|{t0}", "mia@example.org") == "termin", "Probereiten buchen")
check(book(f"{o0}|{d0}|{t0}", "mia@example.org") == "voll", "Probereiten Termin voll (1 Platz)")
with server.db() as conn:
    r = conn.execute("SELECT name, parent_name, offer, slot_date, age FROM trial_signups").fetchone()
check(r and r["parent_name"] == "Eva Muster" and r["offer"] == o0 and r["slot_date"] == d0 and r["age"] == "9", "Probereiten gespeichert")
html = website.render("kontakt", {"info": {}, "site": {}, "trial": {"slots": [{"offer": o0, "date": d0, "time": t0}]}})
check('name="termin"' in html and "trial-pick" in html and 'name="parent_name"' in html, "Kontaktformular mit Terminwahl und Elternname")
check('name="termin"' not in website.render("kontakt", {"info": {}, "site": {}, "trial": {"slots": []}}), "Kontaktformular ohne Termine")

# TOTP nach RFC 6238 Anhang B (SHA-1, T = 59 s), ausgelagert in krypto.py
import base64 as _b64  # noqa: E402
_sec = _b64.b32encode(b"12345678901234567890").decode()
check(server.totp_match(_sec, "287082", now=59) == 1 and not server.totp_match(_sec, "287082", last_step=1, now=59), "TOTP RFC 6238")

# Web Push: Verschlüsselung nach RFC 8291 Anhang A (Testwerte)
d64 = lambda x: base64.urlsafe_b64decode(x + "=" * (-len(x) % 4))
wp = server.webpush_encrypt(d64("BCVxsr7N_eNgVRqvHtD0zTZsEc6-VV-JvLexhqUzORcxaOzi6-AYWXvTBHm4bjyPjs7Vd8pZGH6SRpkNtoIAiw4"), d64("BTBZMqHH6r4Tts7J_aSIgg"),
                            b"When I grow up, I want to be a watermelon", as_priv=int.from_bytes(d64("yfWPiYE-n46HLnH0KqZOF1fJJU3MYrct3AELtAQ-oRw"), "big"),
                            salt=d64("DGv6ra1nlYgDCS1FRnbzlw"))
check(wp == d64("DGv6ra1nlYgDCS1FRnbzlwAAEABBBP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A_yl95bQpu6cVPTpK4Mqgkf1CXztLVBSt2Ks3oZwbuwXPXLWyouBWLVWGNWQexSgSxsj_Qulcy4a-fN"), "Web Push RFC 8291")

# Webseite: jede Seite mit leeren Daten bauen, ohne externe Quellen
data = {"info": server.public_info(), "site": server.public_site(), "base": "https://example.org", "nav": server.public_nav(),
        "articles": [], "horses": [], "fees": [], "events": [], "membership_form": ""}
check("data-pow" in website.render("kontakt", data), "Formulare mit Mensch-Abfrage")
_nl = website.render("newsletter", data)
check("gibt es nicht mehr" in _nl and "<form" not in _nl.split("<main", 1)[-1] and "noindex" in _nl, "Newsletter-Seite nur noch Hinweis")
check("Ich bin ein Mensch" in website.render("kontakt", data, "mensch"), "Hinweis Mensch-Abfrage")
check(hashlib.sha256(server.LEGAL_DATENSCHUTZ.encode()).hexdigest() not in server.OLD_LEGAL_DATENSCHUTZ, "Datenschutz aktuell nicht als alt markiert")
for slug in website.PAGES:
    html = website.render(slug, data)
    check("<html" in html[:400].lower() and "</html>" in html, f"Webseite /{slug}")
    check("https://fonts." not in html and "<script src=\"http" not in html, f"Webseite /{slug} ohne externe Quellen")
pick = next(v for v, short, _, _ in website.CONTACT_TOPICS if short == "probestunde")
check(f'value="{website.e(pick)}" checked' in website.render("kontakt", {**data, "preselect": "probestunde"}), "Kontaktformular Vorauswahl")
check(website.CONTACT_TOPICS and [t[0] for t in website.CONTACT_TOPICS] == list(server.CONTACT_TOPICS), "Anliegen in server.py und website.py gleich")

# 1.10: Vereinstexte, Langtext-Format, Angebotskarten
r = website.rich("Erster Absatz\n\n## Titel\nText <b>\n- Schritt: im Schritt\n- zwei\n\n> Zitat")
check(r == '<p>Erster Absatz</p><h3>Titel</h3><p>Text &lt;b&gt;</p><ul class="checks"><li><b>Schritt:</b> im Schritt</li><li>zwei</li></ul>'
      '<blockquote class="pull"><p>Zitat</p></blockquote>', "Langtext-Format (Absatz, Überschrift, Liste, Zitat, kein HTML)")
check(website.intro_part("A\n\nB\n\n## C\n\nD") == "A\n\nB", "Über uns auf der Startseite nur bis zur ersten Zwischenüberschrift")
off = json.loads(server.clean_offers(json.dumps([{"name": "X" * 200, "image": "javascript:alert(1)", "fremd": "weg"}, "kaputt", {}])))
check(len(off) == 1 and len(off[0]["name"]) == 80 and off[0]["image"] == "" and "fremd" not in off[0], "Angebote: bereinigt, gekürzt, Bild nur aus der Mediathek")
check(server.clean_offers("kein json") == "[]", "Angebote: kaputtes JSON wird leere Liste")
std = json.loads(server.DEFAULT_SETTINGS["site_lessons_cards"])
check([o["name"] for o in std] == ["Ponyzwerge", "Ponyhelden", "Ponyprofis", "Pferde-Akademie"], "Standardangebote aus den Vereinsdokumenten")
check(not any(website.re.search("[–—]", str(v)) for k, v in server.DEFAULT_SETTINGS.items() if k.startswith("site_") and k not in ("site_impressum", "site_datenschutz")),
      "Standardtexte ohne Gedankenstriche")
html = website.render("reitunterricht", {**data, "offers": json.loads(server.clean_offers(server.DEFAULT_SETTINGS["site_lessons_cards"]))})
check(html.count('class="pcard') == 4 and 'id="angebot-ponyhelden"' in html and 'href="/reitunterricht#angebot-ponyhelden"' in html
      and html.count('class="area ') == 5 and "Pony-Starter" in html, "Reitunterricht: 4 Karten, Details mit Anker, 5 Bereiche, Preistabelle")
check('id="angebot-pferde-akademie"' not in html and "Platzhalter: Beschreibung Pferde-Akademie" in html, "Angebot ohne Text: nur Karte, fehlende Beschreibung gelb markiert")
check("einstellplatz" not in website.render("anlage", data).lower().replace("einstellplätze", ""), "Anlage ohne Knopf Einstellplatz")

# Dokumente: nur öffentliche mit vorhandener Datei auf der Webseite, signierte Links, Office als Download
server.MEDIA.mkdir(parents=True, exist_ok=True)
(server.MEDIA / "antrag.pdf").write_bytes(b"%PDF-1.4 test")
(server.MEDIA / "formular.docx").write_bytes(b"PK test")
with server.db() as conn:
    for t, c, f, pub in (("Beitrittsantrag", "Mitgliedschaft", "/media/antrag.pdf", 1), ("Formular", "Sonstiges", "/media/formular.docx", 1),
                         ("Protokoll", "Sonstiges", "/media/antrag.pdf", 0), ("Ohne Datei", "Sonstiges", "/media/fehlt.pdf", 1)):
        conn.execute("INSERT INTO documents (title, category, file, public) VALUES (?, ?, ?, ?)", (t, c, f, pub))
docs = server.public_documents()
check([d["title"] for d in docs] == ["Beitrittsantrag", "Formular"] and all(d["url"].startswith("/bild/") for d in docs), "Dokumente nur öffentlich und vorhanden")
html = website.render("downloads", {**data, "documents": docs})
check("Beitrittsantrag" in html and "Protokoll" not in html and 'formular.docx" download' in html and "Word, 1 KB" in html, "Downloads-Seite")
check("Beitrittsantrag" in website.render("mitgliedschaft", {**data, "documents": docs}) and "Formular<" not in website.render("mitgliedschaft", {**data, "documents": docs}),
      "Mitgliedschaft zeigt nur Kategorie Mitgliedschaft")

# Termine: Anmeldung über die Webseite, erst mit Passwort, ab Tag X für alle, solange Plätze frei sind
d = lambda n: (date.today() + timedelta(days=n)).isoformat()
with server.db() as conn:
    eid = conn.execute("INSERT INTO events (title, date, public, signup_on, max_entries, signup_password, open_date) VALUES ('Lehrgang', ?, 1, 1, 2, 'Pferd', ?)",
                       (d(20), d(10))).lastrowid
    ev_row = lambda: conn.execute("SELECT * FROM events WHERE id=?", (eid,)).fetchone()
    check(server.event_signup_state(conn, ev_row())["state"] == "intern", "Termin vor Tag X nur mit Passwort")
    check(server.event_signup_state(conn, ev_row(), today=d(10))["state"] == "offen", "Termin ab Tag X für alle")
    check(server.event_signup_state(conn, ev_row(), today=d(21))["state"] == "zu", "Termin nach dem Datum zu")
form = {"name": "Mia", "email": "mia@example.org", "consent": "1"}
check(server.event_signup(eid, form) == "passwort" and server.event_signup(eid, {**form, "password": "falsch"}) == "passwort", "Termin falsches Passwort")
check(server.event_signup(eid, {**form, "email": "kaputt"}) == "fehler", "Termin ohne gültige E-Mail")
check(server.event_signup(eid, {**form, "password": " Pferd "}) == "ok", "Termin mit Passwort angemeldet")
with server.db() as conn:
    conn.execute("UPDATE events SET open_date=? WHERE id=?", (d(0), eid))
check(server.event_signup(eid, form) == "ok" and server.event_signup(eid, form) == "voll", "Termin ab Tag X ohne Passwort, dann ausgebucht")
pev = next(x for x in server.public_events() if x["id"] == eid)
check(pev["signup"]["state"] == "voll" and "Pferd" not in str(server.public_events()), "Öffentliche Termine ohne Passwort")
with server.db() as conn:
    r = conn.execute("SELECT source, email, status FROM event_entries WHERE event_id=?", (eid,)).fetchall()
check(len(r) == 2 and all(x["source"] == "Webseite" and x["email"] == "mia@example.org" for x in r), "Termin-Anmeldungen gespeichert")
html = website.render("termin", {**data, "event": {**pev, "signup": {"state": "intern", "free": 1, "open_date": d(10)}}})
check('name="password"' in html and "für alle ab" in html and 'action="/termine/' in html and "data-pow" in html, "Terminseite mit Passwortfeld")
html = website.render("termin", {**data, "event": pev})
check("Ausgebucht" in html and "<form class=\"contact\"" not in html, "Terminseite ausgebucht ohne Formular")
check("Zur Anmeldung" in website.render("termine", {**data, "events": [pev]}), "Terminliste mit Link zur Anmeldung")
html = website.render("termine", {**data, "events": [{**pev, "file": "/bild/abc/plakat.jpg"}, {**pev, "id": pev["id"] + 1, "file": "/bild/abc/text.pdf"}]})
check('<img src="/bild/abc/plakat.jpg"' in html and 'href="/bild/abc/text.pdf"' in html and '<img src="/bild/abc/text.pdf"' not in html, "Ausschreibungsbild in der Terminliste")

# News: HTML-Filter, Blockprüfung, nur veröffentlichte Artikel ab ihrem Datum
bad = ['<a href="javascript:alert(1)">x</a>', '<a href=" jav&#x09;ascript:alert(1)">x</a>', '<p onclick="x">a</p>', '<img src=x onerror=alert(1)>',
       '<scr<script>ipt>alert(1)</script>', '<a href="//evil.org">x</a>', '<svg><a href="/ok">y</a></svg>', '<iframe src="https://x.org"></iframe>']
out = "".join(website.clean_html(x) for x in bad)
check(not re.search(r"<(script|img|svg|iframe)|on[a-z]+=|javascript|href=", out, re.I), "News HTML-Filter entfernt Gefährliches")
check(website.clean_html('<a href="https://x.org">a</a><b>fett') == '<a href="https://x.org" target="_blank" rel="noopener">a</a><b>fett</b>', "News HTML-Filter lässt Erlaubtes")
bl = server.article_blocks(json.dumps([{"t": "cta", "text": "a", "link": "javascript:x"}, {"t": "image", "src": "/media/../rsc.db"},
                                       {"t": "x", "text": "?"}, {"t": "p", "text": "Hallo", "evil": "1"}]), "k")
check(bl == [{"t": "cta", "text": "a", "label": "", "link": ""}, {"t": "p", "text": "Hallo"}], "News Blöcke geprüft")
with server.db() as conn:
    for t, st, dt in (("Online", "Veröffentlicht", d(0)), ("Entwurf", "Entwurf", d(0)), ("Geplant", "Veröffentlicht", d(3))):
        conn.execute("INSERT INTO articles (title, status, date, format, body, notes) VALUES (?, ?, ?, 'Text', 'Text', 'geheim')", (t, st, dt))
arts = server.public_articles()
check([a["title"] for a in arts] == ["Online"] and "geheim" not in str(arts), "News nur veröffentlicht, ohne Notizen")
check("Online" in website.render("news-artikel", {**data, "article": arts[0]}), "News-Artikel")

# Hub ohne Inline-Handler und Inline-Skripte (strenge CSP), Klicks nur über data-do
for f in [ROOT / "static" / "index.html", *sorted((ROOT / "static").glob("*.js")), *sorted((ROOT / "static" / "pages").glob("*.js"))]:
    t = f.read_text(encoding="utf-8")
    check(not re.search(r"""[\s"'`]on(click|submit|change|input|load|error|key\w+|mouse\w+|focus|blur)\s*=\s*["'`]""", t), f"keine Inline-Handler in {f.name}")
check("<script>" not in (ROOT / "static" / "index.html").read_text(encoding="utf-8"), "index.html ohne Inline-Skript")

print(f"Selbsttest ok ({ok} Prüfungen)")
