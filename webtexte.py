"""Standardtexte der Webseite (aus den Vereinsdokumenten, Stand 1.10). Im Hub unter Webseite > Texte änderbar.
Format der Langtexte: Leerzeile = neuer Absatz, „## “ = Zwischenüberschrift, „- “ = Liste, „> “ = hervorgehobener Satz.
Ausgelagert aus server.py, dort in DEFAULT_SETTINGS eingesetzt. Gilt nur für leere Felder (SITE_TEXTS_VERSION)."""

import json

ABOUT = """Wir sind mehr als ein Reitsportverein. Wir sind eine Gemeinschaft, die durch die Liebe zum Pferd verbunden ist.

Der Reitsportclub Frya Fresena e. V. ist ein Verein, der seinen besonderen Fokus auf die Heranführung von Kindern an die Welt der Pferde legt. Wir möchten möglichst vielen Kindern und Jugendlichen die Möglichkeit eröffnen, ihre Träume zu leben, ihrem Hobby nachzugehen und ihre Leidenschaft für Pferde zu entdecken und weiterzuentwickeln.

Dabei spielt es für uns keine Rolle, ob ein Kind zum ersten Mal einem Pony begegnet oder bereits reiterliche Erfahrungen gesammelt hat. Wir möchten jedem die Möglichkeit geben, sich individuell zu entfalten, eigene Ziele zu verfolgen und seinen persönlichen Weg in der Welt der Pferde zu finden.

## Gemeinschaft, die verbindet

Für uns bedeutet Vereinsleben weit mehr als die Teilnahme am Reitunterricht.

Wir stehen für ein herzliches Miteinander, gegenseitige Unterstützung, Wertschätzung und Zusammenhalt. Wir möchten einen Ort schaffen, an dem sich Kinder, Jugendliche und ihre Familien willkommen fühlen, neue Freundschaften entstehen und aus einem gemeinsamen Hobby eine besondere Gemeinschaft wächst.

Ob im Reitunterricht, bei gemeinsamen Veranstaltungen, spannenden Ferienprogrammen oder besonderen Erlebnissen rund um das Pferd: Wir möchten ein lebendiges und abwechslungsreiches Vereinsleben gestalten, das Menschen zusammenbringt.

## Was uns am Herzen liegt

Wir möchten Begeisterung wecken, Möglichkeiten schaffen und Kinder auf ihrem Weg begleiten. Dabei geht es uns nicht darum, wer am schnellsten vorankommt oder die größten Erfolge erzielt, sondern darum, dass jeder die Möglichkeit bekommt, über sich hinauszuwachsen und die Freude am Pferd zu bewahren.

Wir möchten gemeinsam mit unseren Mitgliedern einen Verein gestalten, der von Engagement, Zusammenhalt und Leidenschaft lebt. Einen Verein, in dem jeder seinen Platz finden, sich einbringen und ein Teil von etwas Besonderem werden kann.

> Gemeinsam erleben. Gemeinsam wachsen. Gemeinsam Leidenschaft leben."""

HISTORY = """Seit 1989 verbindet der Reitsportclub Frya Fresena die Liebe zum Pferd mit einer Leidenschaft, die von Generation zu Generation weitergegeben wird.

Die Geschichte unseres Vereins begann im Jahr 1989, als Annegret und Gerd Damm den Reitsportclub Frya Fresena mit viel Herzblut und einer gemeinsamen Vision gründeten. Auf der eigenen Reitanlage entstand ein Ort, an dem die Begeisterung für Pferde weit über das Reiten hinausging. Neben dem Reitsport waren auch die Zucht, die Aufzucht, der Beritt und die Vermarktung von Pferden ein wichtiger Bestandteil des Vereins.

In diesem besonderen Umfeld wuchs auch Inga Damm auf. Bereits in jungen Jahren entdeckte sie ihre Liebe zu Pferden und entwickelte eine Leidenschaft, die sie bis heute begleitet. Gemeinsam mit ihren Erfolgspferden Captin und Longi feierte sie im Laufe ihrer reiterlichen Karriere zahlreiche Erfolge in schweren Springprüfungen in Ostfriesland.

Doch was über all die Jahre geblieben ist, sind nicht allein die sportlichen Erinnerungen, sondern vor allem die tiefe Verbundenheit zum Pferd und die vielen wertvollen Erfahrungen, die diese besonderen Tiere ermöglichen.

## Ein neues Kapitel für die nächste Generation

Mit Inga Damm als geschäftsführendem Vorstand beginnt nun ein neues Kapitel in der Geschichte des Reitsportclubs Frya Fresena. Mit frischen Ideen, neuen Perspektiven und der tiefen Verbundenheit zu den eigenen Wurzeln möchte sie dem Verein neues Leben einhauchen.

Dabei liegt uns eines ganz besonders am Herzen: Wir möchten wieder mehr Kinder für Pferde begeistern und ihnen die Möglichkeit geben, mit diesen wundervollen Tieren aufzuwachsen.

Mit Stolz blicken wir auf unsere Geschichte zurück und mit großer Vorfreude auf das, was vor uns liegt. Wir möchten unsere Tradition bewahren, neue Wege gehen und die Begeisterung für Pferde an die nächste Generation weitergeben.

> Denn die schönsten Geschichten beginnen manchmal mit kleinen Händen, die zum ersten Mal eine Pferdenase streicheln.

Seit 1989 mit dem Herzen beim Pferd. Heute und in Zukunft für die nächste Generation."""

BOARD = """Vorsitzende/Geschäftsführerin | Inga Damm
Vorsitzende | Kerstin Lappins
Ansprechpartner Unterricht | Inga Damm & Kim Rohlfs"""

LESSONS_INTRO = """Unserem Gruppenunterricht liegt ein sorgfältig ausgearbeitetes pädagogisches Konzept zugrunde, das auf die individuellen Bedürfnisse und den jeweiligen Entwicklungsstand der Kinder abgestimmt ist.

Durch den Umgang mit Pferden fördern wir die kindliche Entwicklung auf spielerische und altersgerechte Weise. Gleichzeitig schaffen wir bereits hier die Grundsteine für die spätere reiterliche Ausbildung.

Die folgenden fünf Entwicklungsbereiche bilden das Fundament all unserer Unterrichtskonzepte."""

LESSONS_AREAS = """Motorische Entwicklung
- Förderung des Gleichgewichtssinns
- Verbesserung der Körperkoordination
- Förderung der Grob- und Feinmotorik
- Spielerische Stärkung der Rumpfmuskulatur
- Entwicklung des eigenen Körperbewusstseins
- Verbesserung der räumlichen Orientierung

Kognitive Entwicklung
- Erkennen und Zuordnen von Farben, Formen und Gegenständen
- Förderung der Konzentrationsfähigkeit
- Verstehen und Umsetzen von Aufgaben
- Spielerische Erweiterung des Wortschatzes
- Förderung der Merkfähigkeit
- Kennenlernen und Verstehen von Zusammenhängen

Soziale Entwicklung
- Rücksichtnahme gegenüber anderen Kindern und Tieren
- Erlernen und Einhalten von Gruppenregeln
- Abwarten und gegenseitiges Helfen
- Förderung der Kommunikationsfähigkeit
- Entwicklung eines Gemeinschaftsgefühls
- Übernahme von Verantwortung

Emotionale Entwicklung
- Aufbau und Stärkung des Selbstvertrauens
- Entwicklung von Mut und Selbstständigkeit
- Behutsamer Abbau von Unsicherheiten
- Wahrnehmung eigener Bedürfnisse und Grenzen
- Aufbau einer vertrauensvollen Beziehung zum Pony
- Erleben persönlicher Erfolgsmomente

Sensorische Entwicklung
- Wahrnehmung unterschiedlicher Materialien und Oberflächen
- Bewusstes Erleben von Bewegungen
- Wahrnehmung von Geräuschen, Gerüchen und Berührungen
- Förderung der taktilen Wahrnehmung (Tastsinn)
- Förderung der vestibulären Wahrnehmung (Gleichgewichtssinn)
- Förderung der propriozeptiven Wahrnehmung (Körper- und Tiefenwahrnehmung)"""

LESSONS_OUTRO = """## Individuelle Förderung in unseren Unterrichtsgruppen

Auf diesem gemeinsamen Fundament bauen sämtliche weiterführenden, gruppenspezifischen Förderinhalte und reiterlichen Lernziele auf. Unsere Unterrichtskonzepte sind so gestaltet, dass die Anforderungen mit zunehmendem Alter, Entwicklungsstand und Erfahrungsniveau der Kinder wachsen.

Dabei stehen Freude, Vertrauen, Gemeinschaft und die persönliche Entwicklung stets im Mittelpunkt. Jedes Kind darf in seinem eigenen Tempo lernen, Erfahrungen sammeln und über sich hinauswachsen.

> Wir möchten nicht nur das Reiten lehren, sondern Kinder durch die Begegnung mit Pferden ein Stück auf ihrem Lebensweg begleiten."""

# Angebote als Karten (Hub: Webseite > Texte > Reitunterricht > Angebote). Stichpunkte für die Karte aus den Texten zusammengefasst.
OFFERS = [
    {"name": "Ponyzwerge", "tagline": "Mit kleinen Schritten die große Welt der Ponys entdecken.", "age": "2 bis 4 Jahre",
     "price": "25,00 €", "unit": "1x monatlich", "badge": "", "image": "",
     "points": "Spielerischer Einstieg mit gut ausgebildeten Ponys\nEltern begleiten ihr Kind im Parcours\nMotto: Alles kann, nichts muss\nWiederkehrende Abläufe geben Sicherheit",
     "text": """Wir haben das Konzept der Ponyzwerge ins Leben gerufen, um selbst den Kleinsten die Welt der Pferde und Ponys nahezubringen. Wir möchten einen Teil zur Entwicklung der Liebe zum Pony beitragen. Mit unseren gut ausgebildeten Ponys erleichtern wir einen altersgerechten Einstieg in geschützter Umgebung.

Bei uns steht im Alter von 2 bis 4 Jahren nicht das klassische Erlernen des Reitens im Vordergrund, sondern vielmehr die Freude am Erleben. Die Kinder sollen auf ihre ganz eigene Weise die Ponys kennenlernen und sich in ihrem eigenen Tempo entwickeln.

Wir fördern damit positive Erfahrungen, Vertrauen, eigene Fähigkeiten und den respektvollen Umgang mit den Tieren. Durch den spielerisch gestalteten Unterricht auf und mit dem Pony fördern wir zusätzlich die ganzheitliche kindliche Entwicklung.

Auch die Eltern spielen in diesem Unterricht eine zentrale Rolle. Sie begleiten ihr Kind aktiv und passiv (je nach Bedarf) dabei, den Parcours zu meistern.

> Unser Motto ist: „Alles kann, nichts muss.“ Wir arbeiten ohne Druck und mit immer wiederkehrenden Abläufen, was den Kindern Sicherheit und Orientierung vermittelt."""},
    {"name": "Ponyhelden", "tagline": "Über sich hinauswachsen, Vertrauen gewinnen und gemeinsam neue Abenteuer erleben.", "age": "3 bis 6 Jahre",
     "price": "93,00 €", "unit": "wöchentlich", "badge": "", "image": "",
     "points": "Einstieg ohne Vorkenntnisse möglich\nAltersgerechte Geschicklichkeitsparcours\nFühren, Putzen und Vorbereiten des Ponys\nAn der Longe auf dem Voltigiergurt",
     "text": """Unsere Ponyhelden bauen auf dem Unterricht der Ponyzwerge auf. Ein Einstieg ohne Vorkenntnisse ist jedoch jederzeit möglich, da wir gruppenübergreifend arbeiten und jedes Kind individuell fördern.

Altersgerechte Geschicklichkeitsparcours fördern spielerisch die Weiterentwicklung bestehender Fähigkeiten und schaffen neue Herausforderungen. Die Kinder übernehmen unter Anleitung erste Aufgaben rund ums Pony, wie das Führen, Putzen und Vorbereiten für den Reitunterricht.

Nach dem spielerischen Einstieg wird Schritt für Schritt an der reiterlichen Ausbildung gearbeitet. An der Longe lernen die Kinder auf einem Voltigiergurt, den Bewegungen des Ponys und ihren eigenen Fähigkeiten zunehmend zu vertrauen. Langfristiges Ziel ist die Entwicklung eines sicheren, ausbalancierten und zunehmend unabhängigen Sitzes in allen drei Grundgangarten.

- Schritt: Im Schritt erlernen die Kinder einen sicheren Grundsitz, entwickeln ein Gefühl für die Bewegungen des Ponys und verbessern durch gezielte Übungen ihr Gleichgewicht und ihre Koordination.
- Trab: Im Trab stehen die Entwicklung des Rhythmusgefühls, die Verbesserung der Körperspannung sowie die Stabilisierung des Sitzes und das Mitgehen in der Bewegung im Vordergrund.
- Galopp: Die Kinder werden behutsam an die dritte Gangart herangeführt. Dabei werden insbesondere das Gleichgewicht, die Sicherheit im Sitz und das Vertrauen in das Pony sowie in die eigenen Fähigkeiten gestärkt.

> Das Erlernen einer neuen Gangart erfolgt ausschließlich entsprechend dem individuellen Entwicklungsstand des Kindes, ohne Leistungsdruck und im eigenen Tempo."""},
    {"name": "Ponyprofis", "tagline": "Vom spielerischen Einstieg zum selbstständigen Reiten.", "age": "6 bis 10 Jahre",
     "price": "97,00 €", "unit": "wöchentlich", "badge": "", "image": "",
     "points": "Reiterliche Grundausbildung auf dem Sattel\nImmer nur ein Kind reitet zur gleichen Zeit\nVerantwortung für das eigene Pony\nRegelmäßige Theorieeinheiten",
     "text": """Die Ponyprofis bilden die weiterführende Stufe der Ponyhelden. Hier beginnt die reiterliche Grundausbildung auf dem Sattel: vom Longenunterricht bis hin zum selbstständigen Reiten. Einsteiger sammeln zunächst auf dem Reitgurt Erfahrungen, um Vertrauen und Sicherheit aufzubauen.

Außerhalb des Sattels übernehmen die Kinder zunehmend eigenständig Verantwortung für ihr Pony und dessen Versorgung.

Trotz des Gruppenunterrichts reitet immer nur ein Kind zur gleichen Zeit. Dies ermöglicht eine individuelle, auf den jeweiligen Ausbildungsstand und die Bedürfnisse des Kindes abgestimmte Förderung ohne Leistungsdruck.

## Reiterliche Ausbildungsinhalte

- Entwicklung eines ausbalancierten und unabhängigen Sitzes
- Gezielter Aufbau von Muskulatur, Körperspannung und Kondition
- Erlernen und Festigen aller drei Grundgangarten auf dem Sattel
- Erlernen des Leichttrabens und Aussitzens
- Erarbeitung eines sicheren Galoppsitzes
- Erlernen der korrekten Zügelführung
- Erlernen und Koordinieren der Gewichts-, Schenkel- und Zügelhilfen
- Selbstständiges Anreiten, Anhalten und Lenken
- Selbstständige Gangartenwechsel und Temporegulierung
- Erlernen einfacher Hufschlagfiguren
- Schrittweiser Übergang vom Longenunterricht zum freien Reiten

Ergänzt wird die praktische Ausbildung durch regelmäßige Theorieeinheiten. Dabei soll reiterliches Fachwissen nicht nur erlernt, sondern auch verstanden und praktisch angewendet werden.

> Unser Ziel ist das sichere, selbstständige und pferdegerechte Reiten in allen drei Grundgangarten sowie die Schaffung einer fundierten Grundlage für die weiterführende reiterliche Ausbildung."""},
    {"name": "Pferde-Akademie", "tagline": "", "age": "", "price": "100,00 €", "unit": "wöchentlich", "badge": "", "image": "",
     "points": "", "text": ""},
]

LESSONS_PRICES = """Ponyzwerge | 1x monatlich | 25,00 €
Pony-Starter | wöchentlich | 85,00 €
Ponyhelden | wöchentlich | 93,00 €
Ponyprofis | wöchentlich | 97,00 €
Pferde-Akademie | wöchentlich | 100,00 €"""

HORSES_INTRO = """Was wäre unser Verein ohne unsere wundervollen Vierbeiner? Sie sind es, die Kinderaugen zum Leuchten bringen, kleine und große Träume wahr werden lassen und jeden Besuch bei uns zu etwas Besonderem machen.

Ob kleiner Frechdachs, gemütlicher Kuschelbär oder geduldiger Lehrmeister: Jedes unserer Pferde hat seinen ganz eigenen Charakter und genau das macht sie so liebenswert. Mit ihnen werden erste Unsicherheiten überwunden, kleine und große Erfolge gefeiert und ganz besondere Freundschaften geschlossen.

Für uns sind unsere Schulpferde viel mehr als nur Partner im Reitunterricht. Sie sind ein Teil unserer Familie. Deshalb ist es uns besonders wichtig, dass auch sie sich bei uns wohlfühlen, genügend Zeit zum Pferdsein haben und genauso viel zurückbekommen, wie sie uns jeden Tag schenken.

Derzeit begleiten uns drei Ponys und zwei Pferde dabei, täglich Kinderaugen zum Leuchten zu bringen.

> Neugierig geworden? Dann lernt unsere vierbeinigen Herzensbrecher kennen und findet heraus, wer vielleicht schon bald euer Lieblingspony wird."""

FACILITY_TEXT = """Unsere Reitanlage bietet mit sechs Pferdeboxen, einem Reitplatz, einem Paddock und einem Reitzelt ideale Möglichkeiten für einen abwechslungsreichen Reitunterricht. Während wir bei schönem Wetter die Zeit auf unserem Reitplatz genießen, bietet uns das Reitzelt auch bei schlechter Witterung einen geschützten Ort zum gemeinsamen Lernen und Reiten.

Wir möchten einen Ort schaffen, an dem sich Mensch und Pferd gleichermaßen wohlfühlen, Kinder ihrer Leidenschaft nachgehen können und viele schöne gemeinsame Erinnerungen entstehen."""

FACILITY_FACTS = """6 Innenboxen mit ganztägigem Paddockgang (witterungsabhängig)
1 Reitplatz 20 x 50 m
1 Paddock mit Heu ad libitum
1 Reitzelt"""

BOARDING = """Da unser Fokus auf der Förderung der Kinder- und Jugendarbeit liegt, bieten wir auf unserer Anlage keine Einstellplätze für externe Pferde an.

Neben unseren Schulpferden haben lediglich zwei Privatpferde unserer Reitpädagogen bei uns ihr Zuhause. Damit ermöglichen wir ihnen, ihre eigene Leidenschaft für die Pferde mit ihrer beruflichen Tätigkeit zu verbinden."""

DIRECTIONS = """Unsere Reitanlage ist verkehrsgünstig gelegen und bequem über die Autobahn A31 zu erreichen. Nehmt hierfür die Autobahnausfahrt Riepe und folgt der Beschilderung in Richtung Riepe/Ihlow. Von der Autobahnabfahrt aus erreicht ihr uns in nur etwa drei Minuten.

Wir freuen uns auf euren Besuch!"""

SITE_TEXTS = {
    "site_about_title": "Gemeinsam mehr erleben",
    "site_about": ABOUT,
    "site_history_title": "Verwurzelt in Tradition, getragen von Leidenschaft",
    "site_history": HISTORY,
    "site_board": BOARD,
    "site_lessons_title": "Mehr als nur Reiten",
    "site_lessons_intro": LESSONS_INTRO,
    "site_lessons_areas_title": "Fünf Entwicklungsbereiche",
    "site_lessons_areas": LESSONS_AREAS,
    "site_lessons_outro": LESSONS_OUTRO,
    "site_lessons_cards": json.dumps(OFFERS, ensure_ascii=False),
    "site_lessons_prices": LESSONS_PRICES,
    "site_lessons_prices_note": "Die Preise sind zzgl. der Beiträge für die Vereinsmitgliedschaft.",
    "site_horses_intro": HORSES_INTRO,
    "site_facility_title": "Reitplatz, Reitzelt und Stall",
    "site_facility_text": FACILITY_TEXT,
    "site_facility_facts": FACILITY_FACTS,
    "site_boarding_text": BOARDING,
    "site_directions": DIRECTIONS,
}
