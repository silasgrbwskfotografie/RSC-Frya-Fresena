# RSC Frya Fresena Hub

Öffentliche Webseite und Vereinsverwaltung des Reitvereins **RSC Frya Fresena e. V.**: Mitglieder und Beiträge, Pferde und Stall, Reitunterricht,
Turniere und Lehrgänge, Medien, Beiträge, mit Konten, Gruppen und Rechten.
Betreiber: Silas (Admin). Sprache der Oberfläche, Texte und Antworten: **Deutsch**. Entstanden aus der Vorlage eines anderen Vereins-Hubs (gleiche Technik), alle sportartfremden Teile sind entfernt.

## Arbeitsweise mit Silas

- Texte ohne Gedankenstriche (– und —), das wirkt nach KI. `noDashes()` im Frontend.
- Rechner: Windows 11, PowerShell 5.1. Git über GitHub Desktop: `C:\Users\silas\AppData\Local\GitHubDesktop\app-<Version>\resources\app\git\cmd\git.exe` (neueste Version nehmen, der Ordner wechselt bei Updates).
- **Commit nur nach „Ja, committen“.** Pushen macht Silas in GitHub Desktop. Ordner `.claude/` nie committen.
- **Kein lokaler Testserver, keine Vorschau, keine Testskripte gegen einen laufenden Server.** Nur Syntaxprüfungen und kleine Selbsttests einzelner Funktionen, am Ende sagen, was nicht getestet ist.
- Vor Löschen, Überschreiben oder Stoppen bestehender Dienste fragen. Auf dem VPS nichts selbst ausführen, Silas macht das.
- Keine Fakten erfinden (Adresse, Vorstand, Bankdaten, Beiträge, Preise, Zeiten, Pferde, Impressum, Fotos). Fehlendes als `placeholder()` (gelb) und in `PLATZHALTER.md`.
- Keine Passwörter, Tokens oder Zugangsdaten in Code, Befehle oder Chat.

## Aufbau

- `server.py`: der komplette Server in **Python 3 Standardbibliothek** (keine pip-Pakete). `http.server` + `sqlite3`, Datenbank `data/rsc.db`.
  Ausgelagert und per Import zurückgeholt: `rechtstexte.py` (`LEGAL_IMPRESSUM`, `LEGAL_DATENSCHUTZ`, `OLD_LEGAL_DATENSCHUTZ`), `krypto.py` (Web Push P-256/AES-GCM, `b64u`, TOTP), `webtexte.py` (`SITE_TEXTS`: Standardtexte der Webseite aus den Vereinsdokumenten).
  Neue Python-Dateien auch in `Dockerfile` (COPY) und `.github/workflows/pruefen.yml` eintragen.
  - `TABLES`: Schema der Fachtabellen. Neue Spalten hier eintragen, `init_db()` ergänzt sie beim Start (Migration per `ALTER TABLE`). Nur additiv ändern.
  - Konten/Rechte liegen bewusst **nicht** in `TABLES`: `users`, `sessions`, `groups`, `group_perms`, `user_groups`, `user_perms`, `user_2fa`, `secrets`, `audit_log` u. a. (`AUTH_TABLES`).
  - Generische REST-API: `GET/POST /api/<tabelle>`, `GET/PUT/DELETE /api/<tabelle>/<id>` (`api_table`). Sonderlogik dort: Löschen nimmt abhängige Zeilen mit (Gesundheit, Teilnahme, Nennungen, Helfer).
  - Spezielle Endpunkte: `/api/me`, `/api/profile`, `/api/dashboard`, `/api/navcounts`, `/api/fees/generate` (`fee_generate`, `fee_plan`: je Mitglied mit Beitragsart,
    Familienbeitrag `per_family` nur einmal je `members.family`, nichts doppelt),
    `/api/admin/...`, `/api/upload`, `/api/backup`, `/api/restore`, `/api/migrate`, `/api/settings`, `/api/website`, `/api/maintenance`,
    `/api/postfach`, `/api/mailtasks`, `/api/push`, `/api/notify`, `/healthz`.
  - Erinnerungen `notify_tick` (in `notify_loop`, ab `NOTIFY_HOUR`, jede nur einmal über `notify_sent`): Pferdegesundheit (`health_remind_days` vorher und am Tag,
    nur der jüngste Eintrag je Pferd und Art), Nennungsschluss und Termin (7 und 1 Tag). Arten in `NOTIFY_KINDS`.
- **Öffentliche Webseite unter `/`**, Hub unter **`/hub`**. `website.py` baut die Seiten serverseitig, ohne Datenbankzugriff, nur aus
  `public_info`, `public_horses`, `public_fees`, `public_events`, `public_articles` (Feld für Feld gebaut, nie Zeilen durchreichen).
  Seiten (`website.PAGES`): Start, Verein, Downloads, Reitunterricht (Voltigieren schaltbar `site_volti_on`), Schulpferde, Anlage, Termine,
  News, Mitgliedschaft, Kontakt, Impressum, Datenschutz; dazu `/links` (noindex), `/newsletter` (seit 1.9 nur Hinweis, 410), Wartungsseite. Andere übliche Adressen per 301 (`website.REDIRECTS`).
  `web/assets/`: `site.css` (als `<style>` im Kopf über `site_css()`), `site.js` (nur Einblenden und Menü), `logo.webp`. Nur Systemschriften.
  Bilder der Seiten im Hub (Webseite > Bilder, `website.IMAGE_SLOTS`, WebP aus dem Browser, `data/site`); ohne Bild Fläche in Vereinsfarbe mit Platzhalter (`page_hero`).
  Bilder und PDFs aus der Mediathek öffentlich nur signiert über `/bild/<sig>/<datei>` (`public_image`, `public_file`, Schlüssel `share_key` in `secrets`).
  Texte: Einstellungen `site_*` (`DEFAULT_SETTINGS`, leer = Platzhalter), Listen als Zeilen „links | rechts“ (`pairs()`: Vorstand), Preise „Leistung | Rhythmus | Preis“ (`price_table`).
  Langtexte über `rich()` (`paras_or_ph`): Leerzeile Absatz, „## “ Zwischenüberschrift, „- “ Liste, „> “ hervorgehobener Satz, nie HTML. Entwicklungsbereiche als Karten (`area_cards`).
  Angebote des Reitunterrichts als Karten: JSON in `site_lessons_cards` (`clean_offers`, `OFFER_FIELDS`, Bild nur `/media/` und öffentlich signiert über `public_offers`),
  Karten `offer_card`/`offer_grid` (Reitunterricht und Startseite, max. 4 nebeneinander), Abschnitt je Angebot mit Text (`offer_details`, Anker `angebot-<name>`), Hub-Editor `offerEditor` in `15-webseite.js`.
  Neue Standardtexte für bestehende Server: `SITE_TEXTS_VERSION` erhöhen (füllt nur leere Felder).
  Kontaktformular `POST /kontakt` -> `contact_requests` (Anliegen `CONTACT_TOPICS` in server.py, website.py und `01-grundlagen.js` gleich halten, Vorauswahl `?anliegen=probestunde|mitgliedschaft|frage`; Einstellplatz seit 1.10 entfernt).
  Termin-Anmeldung: `events.signup_on`, `signup_password` (nur `WRITE_FIELDS`), `open_date` (Tag X), Zustand `event_signup_state` (zu, voll, intern, offen),
  speichern `event_signup` -> `event_entries` (Quelle Webseite), Seite `/termine/<id>` (`page_event`), Löschung 12 Monate nach dem Termin.
  Dokumente: Tabelle `documents` (Bereich verein|medien schreiben, `SHARED_READ`), Hub-Seite `34-dokumente.js`, öffentliche über `public_documents`
  auf `/downloads` (`page_downloads`) und Kategorie Mitgliedschaft auf `/mitgliedschaft`. Öffentlich erlaubte Dateiarten `PUBLIC_FILE_EXT` (Office nur als Download).
  Probereiten: Anliegen Probestunde mit Termin (`trial_pick` in website.py, `trial_book`) -> `trial_signups` (Bereich unterricht|mitglieder), Angebote und Zeiten
  in der Einstellung `trial_config` (`trial_config`, `trial_slots`, `TRIAL_WEEKS`, Hub-Seite `33-probereiten.js`, API `/api/trial`), Löschung 12 Monate nach dem Termin.
  **Suchmaschinen**: `site_noindex` = 1 (Standard, vorläufige Domain) setzt auf jeder Seite `noindex, nofollow`, `robots.txt` sperrt alles, die Sitemap ist leer.
  Abschaltbar im Hub unter Webseite > Texte > Suchmaschinen. Strukturierte Daten (`org_ld` SportsOrganization, `event_ld`) nur ohne noindex.
- `static/`: Frontend des Hubs ohne Build (Vanilla JS, Hash-Router). `app.js` (API, Router, Formulare `editRecord`/`fieldHtml`, Rechte `can`, `PAGE_AREA`, Menü, Tab-Leiste, Darstellung hell/dunkel),
  `pages/*.js` mit gemeinsamem Bereich, Reihenfolge über die `<script>`-Liste in `index.html`. `01-grundlagen.js`: Auswahllisten, Feld-Definitionen `F.<tabelle>`, Hilfen
  (`simpleTable`, `dueBadge`, `downloadCsv`). Seiten: `02-uebersicht` (Widgets je Konto), `18-mitglieder-finanzen` (Mitglieder, Beiträge,
  Arbeitsdienste), `30-stall` (Pferde mit Gesundheit), `31-unterricht` (Reitstunden mit Teilnahme und Anwesenheit),
  `32-veranstaltungen` (Turniere, Lehrgänge, Nennungen, Ergebnisse, Helferplan), dazu Postfach, News, Mediathek, Webseite, Konten, Einstellungen, Admin.
  Feld-Optionen als Text oder `[Wert, Beschriftung]` (z. B. Wochentag `1` bis `7`). Farben nur über die Variablen oben in `style.css`
  (`--red` heißt aus der Vorlage so und ist die Akzentfarbe Tannengrün, `--red-text` Warnungen, `--gold`).
- Betrieb: `Dockerfile` (Port 8770, Benutzer 1000), `docker-compose.yml` (mit eigenem Caddy `rsc-caddy`), `docker-compose.proxy.yml` (hinter dem zentralen Proxy, nur `expose`, Netzwerk `proxy` external,
  Container `rsc-frya-hub`), `Caddyfile`, `deploy/caddy-proxy-block.txt` (Block für `/opt/docker/proxy/Caddyfile`, Variable `RSC_DOMAIN`), `.env` (nicht im Repo),
  `setup.sh` (`--proxy`), `update.sh`, `deploy/install-vps.sh` (komplette Installation hinter dem Proxy: klont, ruft `setup.sh --proxy`, ergänzt Proxy-`.env` und Caddyfile
  mit Sicherung, prüft im Wegwerf-Container, Proxy-Neustart nur nach Rückfrage, Test beider Seiten mit Zurückrollen; privates Repository über Deploy-Key
  `/root/.ssh/rsc_frya_deploy` nur per `core.sshCommand` im Repository, nie global), `deploy/installiere-vps.ps1` (Start vom PC: scp und ssh, ASCII ohne Umlaute
  wegen PowerShell 5.1), `server-haerten.sh` (nur frischer Server), Update-Helfer `deploy/updater/` (`rsc-updater.py`, hinter dem Proxy nur „check“ und „hub“,
  ebenso `UPD_ACTIONS` im Server). Anleitung `deploy/DEPLOY.md`. Projektordner auf dem VPS: `/opt/docker/apps/rsc-frya-fresena`.
- Daten zur Laufzeit in `data/` (nicht im Repo): `rsc.db`, `media/`, `site/`, `backups/`, `updater/`.

## Rechte-Modell

- Bereiche (`AREAS` in server.py, `AREA_SHORT` in `17-profil.js`, `PAGE_AREA` in `app.js`): `verein`, `mitglieder`, `finanzen`, `unterricht`, `stall`, `veranstaltungen`, `medien`, `postfach`, `wartung`.
- Stufen: 0 = kein Zugriff, 1 = Lesen, 2 = Bearbeiten. Admin (`users.is_admin`) darf alles. Effektiv = Ausnahme der Person (`user_perms`), sonst Maximum der Gruppen.
- Standardgruppen (`DEFAULT_GROUPS`, nur beim ersten Start): Vorstand, Kasse, Reitlehrer, Stall, Turnierteam, Medien, Wartung.
- Ausgebaut in 1.8: Finanz-Buchungen (`transactions`) und Hallenbelegung (`arena_bookings`). In 1.9: Boxen (`boxes`), Einsteller (`boarding_contracts`) und Newsletter (`nl_groups`, `nl_subscribers`, `nl_issues`).
  Tabellen bleiben (nur additiv), `RETIRED_TABLES` sperrt sie in der API.
- `TABLE_AREA` ordnet jede Tabelle einem Bereich zu, `TABLE_AREAS_ANY` erlaubt mehrere (Beiträge: Mitglieder|Finanzen,
  Arbeitsdienste: Mitglieder|Stall|Veranstaltungen, Anfragen: Mitglieder|Verein|Unterricht|Stall). Im Frontend `'a|b'` in `PAGE_AREA`/`data-area`.
- `SHARED_READ`: Nachschlage-Tabellen für Auswahllisten (Mitglieder, Pferde, Termine, Stunden, Beitragsarten, Mediathek, Dokumente), lesbar mit irgendeinem Leserecht.
  Dabei blendet `AREA_FIELDS` Kontaktdaten der Mitglieder und interne Pferdedaten aus, `WRITE_FIELDS` das Anmeldepasswort der Termine.
- `ADMIN_TABLES` (`hub_plans`, `admin_notes`): nur Admins. `SERVER_FIELDS` setzt nur der Server.
- Wartungsmodus wie gehabt (Bereich `wartung`, zählt nicht für `any_read`/`any_write`, ebenso `postfach`).
- Neue Tabelle: in `TABLES` und `TABLE_AREA`, Felder in `F`, Seite in `static/pages/`, Menüpunkt in `index.html` mit `data-area`, Eintrag in `PAGE_AREA`, Name in `TABLE_NAMES` (Protokoll).
- **Der Server prüft jede Anfrage.** Das Frontend blendet nur aus.

## Sicherheit (nicht aufweichen)

- Ohne Sitzung erreichbar: die Webseite (`website.PAGES`, `/news/<artikel>`, `/newsletter` (Hinweis), `/links`, `POST /kontakt`), `/bild/<sig>/<datei>` (nur signiert, nur Bilder und PDF),
  `/web/assets/...`, `/web/site/...`, `/signatur/<bild>.png`, `/sitemap.xml`, `/robots.txt`, `/api/public/<info|termine|pferde|beitraege>`,
  `/login`, `/setup` (nur lokal ohne Benutzer), `/invite`, `/passwort-vergessen`, `/passwort-neu`, `/healthz`, `/manifest.webmanifest`, `/sw.js`, Icons.
  Alles unter `/hub`, `/static`, `/media` und `/api` (außer `/api/public`) braucht eine Sitzung.
- Webseite: keine externen Schriften, Skripte, Tracker oder Einbettungen (ohne Ausnahme).
  Impressum und Datenschutz sind eigene Texte (`LEGAL_IMPRESSUM`, `LEGAL_DATENSCHUTZ` in `rechtstexte.py`), bei jeder Änderung der Vorlage den SHA-256 der alten Fassung in `OLD_LEGAL_DATENSCHUTZ`.
  Neue Datenverarbeitung (Formular, Dienst, Cookie) immer auch in der Datenschutzerklärung ergänzen.
- Domain/Basisadresse nur über `DOMAIN` in der `.env` (daraus `SITE_URL`), `base_url` nie aus `X-Forwarded-Host`.
- Schreibende Anfragen brauchen den Header `X-TMH: 1` (CSRF-Schutz). Passwörter scrypt, Sitzungen als Token-Hash, Cookie `rsc_session` HttpOnly, SameSite=Lax, Secure.
- Zwei-Faktor-Anmeldung (TOTP), Passwort vergessen, Einladungen, Sperre nach Fehlversuchen, Änderungsprotokoll `audit_log`, Serverumzug verschlüsselt (`.rschub`) wie gehabt.
- Link- und Dateifelder: `has_bad_link` lehnt gefährliche Schemata ab. Eingespielte Datenbanken über `db_check_import`.
- Content-Security-Policy in `end_headers`: Webseite und Hub nur eigene Skripte, keine Inline-Skripte (JSON-LD ist erlaubt), keine `on...=` im HTML.
  Klicks im Hub über `data-do="Aktion"` (+ `data-arg`) und `DO_ACTIONS` in `app.js`, sonst `addEventListener`/`.onclick` nach dem Rendern; Formulare mit `data-nosubmit`.
- Bankdaten (IBAN) stehen bewusst nicht im Hub, nur die SEPA-Mandatsreferenz.
- Heikle Admin-Aktionen nur nach erneuter Bestätigung (`reauth_error`: Passwort und 2FA): Backup und Export über einmaligen Schein (`POST /api/<backup|export>/ticket`,
  dann `GET ?t=`, 2 Minuten, `reauth_ticket_use`), Einspielen und Umzug-Import mit Header `X-Reauth` (Base64-JSON), Umzug-Export mit `auth_password`/`auth_code`.
  Im Hub `adminReauth()`, Download-Knöpfe mit `data-dl="backup|export"`.
- Passwort-Hash `scrypt32768$salt$hash` (`SCRYPT_N`), alte `scrypt$` (2^14) werden beim Login erneuert (`pw_needs_rehash`).
- Mensch-Abfrage `pow_ok` (Aufgabe `GET /pow`, `POW_BITS` 18, 10 Minuten, nur einmal) bei Login, Passwort vergessen und Kontakt.
  Im Browser `web/assets/pow.js` mit Platz `<div data-pow>` im Formular (`website.POW_BOX`), Anmeldeseiten über `web/assets/auth.js` (kein Inline-Skript).
- Sitzungen mit `last_seen`, Admins nach `ADMIN_IDLE_HOURS` (8) ohne Nutzung abgemeldet, bekannte Geräte in `login_devices`, Profil > Angemeldete Geräte (`/api/me/sessions`).
  Auffälliges über `security_alert` an alle Admins (Push und Mail, 30 Minuten Sperre je Schlüssel, steht auch im Protokoll).
- Uploads nur über `upload_sniff` (Inhalt statt Endung, `UPLOAD_MAX_MB`). Fehler an den Browser nur allgemein, Details über `record_error` unter Admin > Fehler.

## Konventionen

- Hub-Design „schlicht“ (1.1): letzter Abschnitt in `static/style.css` überschreibt die älteren. Keine Schatten (außer Dialog und Aufklappmenü), kein Verlauf, kein Glas,
  kein Hover-Versatz, Systemschrift auch für Titel und Zahlen (`tabular-nums`), Karten 8 px, Knöpfe 6 px, Plaketten 4 px. Akzent nur für Hauptknöpfe, aktiven Menüpunkt, Markierungen.
  Übersicht: Kopf, Kennzahlen-Leiste (`.dash-kpis`), Widgets mit Kopfzeile (`.dash-wh`/`.dash-wb`); Widget-Schlüssel in `02-uebersicht.js` nie umbenennen (gespeicherte `dash_layout`).
- Vereinsdesign aus dem Logo: Tannengrün `#0D393A`, Gold `#B0945C`. Logo `static/logo.png` (Hub) und `web/assets/logo.webp` (Webseite) nicht verändern.
- Keine externen Abhängigkeiten ohne guten Grund (Server: nur Standardbibliothek, Frontend: kein Build).
- Versionsnummer an zwei Stellen gleich halten: `VERSION` in server.py und `APP_VERSION` in static/app.js.
- Datenbank-Änderungen nur **additiv** (neue Tabellen/Spalten). Nie Spalten umbenennen oder löschen.

## Prüfen (ohne Server)

```
python -c "import ast; ast.parse(open('server.py', encoding='utf-8').read()); ast.parse(open('website.py', encoding='utf-8').read())"
python -m pyflakes server.py website.py rechtstexte.py krypto.py webtexte.py
node --check static/app.js; Get-ChildItem static/pages/*.js | ForEach-Object { node --check $_.FullName }
```

Selbsttests einzelner Funktionen (Wegwerf-Datenbank über `TMH_DATA`, kein Serverstart): `python -I tests/selftest.py` (Hash, Bestätigung, Uploads, `fee_plan`,
Probereiten, Termin-Anmeldung, Dokumente, News, Web Push, alle Webseiten). Neue Logik dort mit einer Prüfung ergänzen.
`tests/smoke.py` läuft nur in GitHub Actions gegen einen leeren Testserver (`.github/workflows/pruefen.yml`), nie lokal und nie gegen den echten Server.
Neue API-Pfade und Seiten dort ergänzen. Der Rauchtest schlägt fehl, sobald unter Admin > Fehler etwas steht.

## Ausliefern

1. Version in `server.py` und `static/app.js` hochzählen, Änderung in `CHANGELOG.md` eintragen.
2. Nach „Ja, committen“ committen, Silas pusht auf `main`.
3. Auf dem VPS (Silas): `cd /opt/docker/apps/rsc-frya-fresena && sudo bash update.sh`. Betrieb siehe `deploy/DEPLOY.md`.
