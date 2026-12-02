# Änderungen

## 1.10

- Webseite: Texte aus den Vereinsdokumenten (Verein, Reitunterricht, Schulpferde, Anlage) als Standardtexte. Sie füllen nur leere Felder, eigene Texte bleiben.
- Reitunterricht: Angebote als Karten nebeneinander (Bild, Name, Untertitel, Alter, Preis, Stichpunkte, „Probestunde anfragen“), darunter je Angebot ein
  ausführlicher Abschnitt mit „Auf einen Blick“. Fünf Entwicklungsbereiche als Karten, Preistabelle mit Rhythmus. Die ersten vier Karten auch auf der Startseite.
- Hub, Webseite > Texte: eigener Editor für die Angebote (hinzufügen, sortieren, entfernen, Bild aus der Mediathek), neue Felder für Überschriften,
  Entwicklungsbereiche, Text danach, Hinweis unter den Preisen und Anfahrt.
- Langtexte können jetzt Zwischenüberschriften („## “), Listen („- “) und hervorgehobene Sätze („> “) enthalten.
- Anlage: kein Knopf „Einstellplatz anfragen“ mehr, das Anliegen „Einstellplatz“ im Kontaktformular entfällt (der Verein bietet keine Einstellplätze an).
  Abschnitt Einstellplätze verschwindet, wenn der Text leer ist.
- Behoben: Dateifelder unter Webseite > Texte (z. B. Beitrittsantrag) ließen sich nicht hochladen.

## 1.9

- Ausgebaut: Boxen und Einsteller im Hub (Seiten, Box beim Pferd, Einstellervertrag in der Pferdeansicht, „Freie Boxen“ in der Übersicht,
  Erinnerung zum Vertragsende). Die Pferdeart „Einsteller“ und der Text zu Einstellplätzen auf der Webseite bleiben.
- Ausgebaut: Newsletter (Hub-Seite, Widget, Anmeldung im Fußbereich und auf der Kontaktseite, Double-Opt-In, Versand).
  /newsletter zeigt nur noch einen Hinweis (Status 410), damit alte Links aus Mails nicht ins Leere führen.
- Datenschutzerklärung: Abschnitt Newsletter entfernt. Eine unveränderte alte Fassung wird beim Start automatisch ersetzt.
- Die Daten (Boxen, Verträge, Newsletter-Gruppen, Abonnenten) bleiben in der Datenbank und im Backup, sind über Hub und API aber nicht mehr erreichbar.
  Unbestätigte und abgemeldete Abonnenten werden weiter wie zugesagt gelöscht.

## 1.8

- Ausgebaut: Finanzen > Buchungen (Einnahmen und Ausgaben), das Übersichts-Widget „Finanzen“ und „Bezahlte buchen“ bei den Beiträgen.
  Beiträge, Boxenmiete und das Recht „Finanzen“ bleiben. Schon gebuchte Beiträge lassen sich wieder ändern.
- Ausgebaut: Hallenbelegung im Hub (Seite, Widget, Wochenkalender, Knopf „Halle belegen“) und der öffentliche Hallenplan. /hallenplan leitet auf /termine.
- Die Daten (Buchungen, Belegungen) bleiben in der Datenbank und im Backup, sind über den Hub und die API aber nicht mehr erreichbar.

## 1.7.2

- News: Hinweis „Bitte keine Namen von Kindern und Jugendlichen“ steht jetzt auch im Block-Editor (vorher nur beim ausgeblendeten Textfeld).
- News: Reste aus der Vorlage entfernt (Beispielname beim Zitat, HTML-Import erkennt den Probestunden-Kasten).
- Selbsttests für den HTML-Filter, die Blockprüfung und dass nur veröffentlichte Artikel ohne Notizen erscheinen.

## 1.7.1

- Termine: Ist die Ausschreibung ein Bild, steht es direkt beim Termin (Liste unter Termine und Seite mit Anmeldung), Klick öffnet es groß. PDFs bleiben ein Link.

## 1.7

- Termine mit Anmeldung über die Webseite: im Hub beim Termin „Anmeldung über die Webseite“ einschalten. Formular unter /termine/<Nummer>
  (Name, E-Mail, optional Telefon, Pferd, Prüfung oder Gruppe, Nachricht), mit Mensch-Abfrage und Bestätigung per E-Mail. Die Anmeldung
  landet als Nennung beim Termin (Quelle „Webseite“), dazu Mail an die Kontaktadresse und Benachrichtigung „Anmeldung zu einem Termin“.
- Interne Anmeldung zuerst: mit „Passwort für Mitglieder“ geht die Anmeldung nur mit Passwort. Ab „Für alle offen ab (Tag X)“ ist sie
  automatisch für alle offen, solange Plätze frei sind. Ausgebucht oder nach dem Anmeldeschluss ist das Formular zu.
- Anmeldungen von außen (ohne Mitglied) werden 12 Monate nach dem Termin gelöscht. Datenschutzerklärung ergänzt (unveränderte alte Fassung wird ersetzt).

## 1.6

- Dokumente: neue Hub-Seite „Dokumente“ (für alle im Hub lesbar, pflegen mit Schreibrecht Verein oder Medien). Jedes Dokument hat Titel, Kategorie,
  Beschreibung, Reihenfolge und eine Datei (PDF, Word, Excel, OpenOffice) und ist entweder öffentlich oder nur intern.
- Webseite: neue Seite /downloads mit allen öffentlichen Dokumenten nach Kategorien (auch im Menü, im Hub ausblendbar), dazu die Kategorie
  „Mitgliedschaft“ auf der Seite Mitgliedschaft. Links nur signiert, Office-Dateien immer als Download. Weiterleitungen von /dokumente, /formulare, /antrag.

## 1.5.1

- Aufgeräumt: Rechtstexte (`rechtstexte.py`) und Kryptografie für Web Push und TOTP (`krypto.py`) liegen in eigenen Dateien.
  `server.py` holt sie per Import zurück, im Betrieb ändert sich nichts. Neuer Selbsttest für TOTP (RFC 6238).

## 1.5

- Probereiten: Beim Anliegen „Probestunde“ im Kontaktformular lässt sich ein freier Termin der nächsten 4 Wochen wählen. Mit Termin ist man direkt angemeldet
  und bekommt eine Bestätigung per E-Mail (Termin und Ort aus der Anschrift), ohne Termin bleibt es eine normale Anfrage.
- Hub > Unterricht > Probereiten: Anmeldungen mit Status und Notiz, dazu Angebote und Zeiten frei anlegen (vorgeschlagen: Probestunde Reiten, Voltigieren,
  ohne Zeiten), gesperrte Tage und Plätze pro Termin. Voltigieren-Angebote erscheinen nur, wenn Voltigieren auf der Webseite eingeschaltet ist.
- Neues freiwilliges Feld „Name der Eltern“ im Kontaktformular, auch bei den Anfragen im Hub.
- Anmeldungen werden 12 Monate nach dem Termin automatisch gelöscht. Datenschutzerklärung ergänzt (unveränderte alte Fassung wird ersetzt).

## 1.4

- Strenge Content-Security-Policy auch im Hub: nur eigene Skripte, keine Inline-Skripte und keine `onclick=` im HTML.
  Klicks laufen über `data-do` (Liste `DO_ACTIONS` in `app.js`), Formulare ohne Absenden über `data-nosubmit`, das Design-Skript liegt in `static/theme.js`.
- Skripte des Hubs mit Versionsstempel (`?v=`), damit Browser nach einem Update sicher die neue Fassung laden.
- Hinweisseite ohne Netz (App auf dem Startbildschirm) mit Link statt Skript.

## 1.3

- Mensch-Abfrage ohne fremde Dienste: Haken „Ich bin ein Mensch“ bei Anmeldung, Passwort vergessen, Kontaktformular und Newsletter.
  Der Browser löst eine kleine, vom Server signierte Rechenaufgabe (`/pow`, `web/assets/pow.js`), jede gilt 10 Minuten und nur einmal.
- Das Skript der Anmeldeseiten liegt jetzt in `web/assets/auth.js` statt in der Seite.
- Mein Profil > Angemeldete Geräte: wo das Konto angemeldet ist, mit letzter Nutzung, einzeln oder alle anderen abmelden.
- Admins werden nach 8 Stunden ohne Nutzung abgemeldet.
- Sicherheitswarnungen an alle Admins (Push und Mail, gleiche Warnung höchstens alle 30 Minuten): Admin-Anmeldung von neuem Gerät,
  viele Fehlversuche einer IP, gesperrtes Konto, Backup, Export, Einspielen und Serverumzug.
- Datenschutzerklärung um Mensch-Abfrage und Anmeldung im geschützten Bereich ergänzt (unveränderte alte Fassung wird ersetzt).

## 1.2

- Sicherheit: Backup herunterladen, Daten-Export, Backup einspielen und Serverumzug (Export und Import) nur nach erneuter Eingabe des eigenen Passworts
  und, wenn eingerichtet, des Codes der Zwei-Faktor-Anmeldung. Downloads laufen über einen einmaligen Schein, der 2 Minuten gilt. Fehlversuche zählen wie beim Login.
- Passwörter mit stärkerem scrypt (2^15). Ältere Hashes werden beim nächsten Login automatisch erneuert.
- Uploads werden am echten Inhalt erkannt (nicht an Endung oder Angabe des Browsers), mit Grenze je Art. HTML, SVG, Skripte und Programme werden abgelehnt.
- Serverfehler zeigen dem Browser keine Details mehr. Neu unter Admin > Fehler: die letzten 100 Fehler seit dem Start, mit Stelle im Code, leerbar.
- Updates bauen das Image mit frischem Basis-Image (`docker compose build --pull`).
- Automatische Prüfung bei jedem Push (GitHub Actions, `.github/workflows/pruefen.yml`): Syntax, Selbsttests (`tests/selftest.py`)
  und Rauchtest gegen einen leeren Testserver auf GitHub (`tests/smoke.py`), nie gegen den echten Server.

## 1.1

- Hub „schlicht und sachlich“ (nach dem Vorbild des Vereins-Hubs 5.19): ruhige Flächen, hell gebrochenes Weiß, dunkel Graphit statt Schwarz,
  keine Schatten, kein Schimmer, kein Glas, kein Logo im Hintergrund, Systemschrift für Titel und Zahlen. Tannengrün nur als Akzent.
- Leiste oben flach und durchgehend, aktiver Bereich unterstrichen. Handy: Leisten ohne Unschärfe, Bedienung unverändert.
- Übersicht neu: Kopf mit Datum und Knöpfen, Kennzahlen-Leiste mit Links, Widgets als Karten mit Kopfzeile und Zeilen statt Ringen und großen Zahlen.
  Gespeicherte Widget-Auswahl bleibt gültig (gleiche Schlüssel).
- Nachgezogen: rötlicher Fokusrahmen an Eingabefeldern, Schatten am Knopf „Neue Mail“ (Handy), an Planungskarten und der Webseiten-Vorschau entfernt.

## 1.0

- Erste Fassung für den RSC Frya Fresena e. V.: öffentliche Webseite (Start, Verein, Reitunterricht mit Voltigieren, Schulpferde, Anlage, Termine, Hallenplan,
  News, Mitgliedschaft, Kontakt, Impressum, Datenschutz, Newsletter, Sitemap, robots) und Hub unter /hub.
- Hub: Mitglieder mit Beitragsarten und Beiträgen (Familienbeitrag, Sammelbuchung), Arbeits- und Stalldienste mit Pflichtstunden, Anfragen aus dem Kontaktformular,
  Pferde mit Gesundheit und Erinnerungen, Boxen, Einsteller, Reitstunden und Kurse mit Teilnahme und Anwesenheit, Hallen- und Platzbelegung mit Prüfung auf Überschneidung,
  Turniere und Lehrgänge mit Nennungen, Ergebnissen und Helferplan.
- Übernommen aus der Vorlage: Konten, Gruppen, Rechte, Zwei-Faktor-Anmeldung, Einladungen, Passwort vergessen, Wartungsmodus, Backups, Serverumzug, Update-Manager,
  Änderungsprotokoll, Postfach, Newsletter, News, Mediathek, Finanzen, Webseite bearbeiten, Übersicht mit Widgets, helles und dunkles Design.
- Suchmaschinen standardmäßig ausgeschlossen (vorläufige Domain), abschaltbar im Hub.
- Betrieb mit eigenem Caddy oder hinter dem zentralen Proxy (`setup.sh --proxy`, Container `rsc-frya-hub`, Port 8770).
