# FOUR for Learning – verbindlicher Entwicklungsauftrag für GitHub Copilot

## Auftrag und Arbeitsweise
Arbeite als Senior-Entwicklungsteam für Webarchitektur, UX, Lexikografie, Deutschdidaktik, DaZ, Barrierefreiheit und Qualitätssicherung. Entwickle das bestehende Repository `zjbkn88s25-cell/four-schreibwortschatz` weiter, nicht einen neuen reduzierten Prototyp. Der folgende Auftrag und der eingebettete Masterplan sind gemeinsam zu lesen. Neuere Anforderungen in diesem Auftrag und Abschnitt 22 des Masterplans haben Vorrang. Historische Forschungsstände sind keine Freigaben.

1. Inventarisiere vorhandenen Code, Daten, Bilder, Vorlagen und Tests. Benenne fehlende Dateien; erfinde keine vorhandenen Funktionen.
2. Erstelle eine versionierte Anforderungsmatrix mit IDs, Status (offen/teilweise/implementiert/geprüft), Codepfad und Testnachweis für jede Anforderung. Bewahre bestehende Funktionen durch Regressionstests.
3. Arbeite in einer separaten Branch und kleinen zusammenhängenden Pull Requests. Kein automatischer Merge oder Deployment ohne Zustimmung. Keine kostenpflichtigen Dienste ohne Zustimmung.
4. Implementiere tatsächlich Code, Datenmodelle, Workflows und Tests, nicht nur einen Plan. Dokumentiere verbleibende Lücken. Beginne mit Inventar und einer funktionierenden vertikalen Integration von Import, Daten, Wortnetz, Bild und Seite.

## Produkt und Design
FOUR ist ein kostenloses kindgerechtes Sprachlexikon, kein digitales Arbeitsheft. Digital nachschlagen, analog im Heft arbeiten. Vier Hauptbereiche: Wörter finden, Sätze bauen, Texte schreiben, Richtig schreiben; zusätzlich Mein Lernen und Frag Four. Warmes Soft-3D-Discovery-Design, Creme #FFF8EA, Navy #10243D, Gold #D9A638, neutrale helle Karten, hochwertige kleine Illustrationen. Originales Logo und Maskottchen unverändert verwenden, sofern vorhanden; fehlende Assets melden. Druckschrift Süd nur mit gültiger Webfont-Lizenz, sonst dokumentierter Ersatz. Vier Lernwerkstätten Rot #D52530, Gelb #F8C322, Grün #589C36, Blau #0877BE. Keine überladene Oberfläche. Einfache Sprache, Vorlesen, große Touchflächen, responsive iPhone/iPad/Desktop/Tafel, Hoch-/Querformat, Tastatur, Fokus, Kontrast, reduzierte Bewegung. Kein Musik-Autoplay.

## Architektur und Automatisierung
Eine zentrale modulare Wissensdatenbank mit stabilen Bedeutungs-IDs, Schemas, Quellen-, Lizenz- und Freigabestatus. FOUR Database, Import Engine, Network Engine, Vocabulary Engine, Image Engine, Page Engine, Search Engine, Design System und Validation Engine arbeiten zusammen. GitHub Pages mit statischem HTML/CSS/JS; Python oder geeignete Skripte und GitHub Actions für Build und Datenverarbeitung. Keine individuellen HTML-Seiten von Hand. Datenbasierte Vorlagen für alle Seitentypen. Import neuer Wörter erzeugt nach Prüfung automatisch Kategorien, Navigation, Suchindex, Artikel und belegte Querverbindungen. Mehrfachzuordnung, Breadcrumbs, Zurück, Home, stabile Links/QR. Beispiel: Wörter finden → Bildwörterbuch → Tiere → Waldtiere → Fuchs → Wortartikel → Wortnetz → sprachliche Anwendung. Wissenschaftliche Taxonomie im Hintergrund, kindgerechte Namen im Vordergrund. Alle sieben Welten, 40 Domänen und Merkmalsfacetten aus dem Masterplan erhalten.

Importiere geeignete offene Daten aus Wikidata, Wiktionary, lizenzierten Wortschatzdatenbanken, Grundwortschätzen und Korpora erst nach Quellen- und Lizenzprüfung. Normalisierung, Deduplikation, Wortformen, Kategorisierung, Relations- und Übersetzungskandidaten automatisieren. Kandidaten von freigegebenen Daten trennen. Keine erfundenen Fakten. Kein autonomes ChatGPT ohne gesonderte Schnittstelle; ChatGPT Plus ist keine API. Keine Schlüssel im Frontend. Keine privaten Quellen oder ungeprüften Daten im öffentlichen Repository oder Build. Atomare Updates, Backups, Fehlerprotokolle, begrenzte Requests, Retry/Backoff und manuelle Freigabe. Geplante Workflows für Import, Validierung, Bildsuche, Build, Tests und kontrolliertes Deployment.

## Wortnetze, Wortartikel und dynamischer Schreibwortschatz
Alle 16 Dimensionen aus Abschnitt 7 implementieren: Bedeutung, Gegensatz, Begriff, Teil-Ganzes, Merkmal, Ereignis, Abstufung, Wortbildung, Grammatik, Verbindung, Situation, Laut, Schrift, Sprachgebrauch, Text/Anwendung, Mehrsprachigkeit. Synonyme/Teilsynonyme, Antonyme, Polysemie, Hyper-/Hyponyme, Bestandteile, Eigenschaften, Handlungen, Ursachen/Folgen, Gradierungen, Wortfamilien, Kollokationen, Chunks, Frames, Rollen, Situationen, Reime, Minimalpaare, Rechtschreibmuster, Register und Übersetzungen. Typisierte Beziehungen zwischen Bedeutungs-IDs; inverse Beziehungen nur semantisch zulässig. Thematische Nähe ist keine Synonymie. Interaktive anklickbare Wortnetze mit Bildknoten, Filter, Zoom und Listenalternative. Wortleitern für Temperatur, Lautstärke, Geschwindigkeit, Intensität, Größe, Gefühle, Kraft, Helligkeit nur bei sinnvoller Abstufung; keine künstliche Rangfolge von Synonymen; Komparation separat.

Wortartikel modular: Wort, Bild, Artikel/Plural bei Nomen, Silben, Audio, Bedeutung, Wortart, Flexion, passende Netzdimensionen, Chunks, Satzmuster, Textbezüge, Übersetzungen, Quellen/Bildnachweise. Fehlende Module nicht vortäuschen. Dynamischer Schreibwortschatz kombiniert Thema, Unterthema, mehrere Themen, Ausgangswörter, Textsorte, Schreibhandlung, Niveau und Hilfebedarf. Beispiel Fuchs + Winter + Wald + Fantasiegeschichte: passende Nomen, Verben, Adjektive, Adverbien, Kollokationen, Chunks, Satzmuster, Formulierungsfamilien und Textbausteine aus geprüften Daten gewichten. Alle Wörter unabhängig vom Niveau zugänglich. Keine bloße Vereinigung unpassender Themenlisten.

## Verpflichtende Image Engine
Bilder sind zentral, nicht optional. Ermittle Bildbedarf automatisch, generiere bedeutungsspezifische Suchbegriffe, suche Kandidaten in Wikimedia Commons, Openverse, Pixabay nur nach individueller Lizenzprüfung sowie eigenen freigegebenen Illustrationen. Bevorzuge CC0/Public Domain, erlaube CC BY/CC BY-SA nur unter Einhaltung aller Bedingungen; keine ungeklärten, NC/ND oder inkompatiblen Lizenzen. Prüfe Dubletten, MIME, Größe, Qualität, kindgerechte Eignung und semantische Passung. Download und Veröffentlichung erst nach zulässiger Freigabe; lokale optimierte Dateien, responsive Größen, Thumbnails, Lazy Loading, keine unkontrollierten Hotlinks. Speichere Bild-ID, Bedeutungs-IDs, Themen-IDs, Originalquelle/URL, Urheber, Lizenz/URL, Abrufdatum, Bearbeitungen, Alttext, Format, Maße, Prüfsumme, Prüf- und Freigabestatus. Bank (Sitzbank) und Bank (Geldinstitut) unterscheiden. Ein freigegebenes Bild in Themenkacheln, Unterkategorien, Wortartikeln, Wortnetzen, Wortleitern, Textsorten, Satzmustern, Hilfekarten und Suche wiederverwenden. Bei fehlendem Bild schöner Platzhalter plus automatischer Suchauftrag. Keine externen Bildanfragen durch Kinder. Bildnachweise erreichbar halten.

## Sätze, Texte, Grammatik und Hilfen
Sätze bauen: Satzbausteine, Satzanfänge, Satzverbindungen, Sprachexperten, Satzforscher, Sprachvergleich. Sprachexperten nach Funktion (Benennen, Beschreiben, Besitz, Ort, Richtung, Handlung, Gefühl, Zeit, Vergleich, Begründung, Vermutung, Erklärung, Meinung, Verbindung). Visuelle austauschbare Satzbausteine, Chunks, Formulierungsfamilien, funktionale Grammatik. Satzforscher nur flüchtige lokale Eingabe; begrenzte regelbasierte Analyse ehrlich kennzeichnen. Beispiel „Der Hund hat Fell braun“ → „Der Hund hat braunes Fell“ / „Das Fell des Hundes ist braun“ mit verständlicher Erklärung, keine falschen Pauschalregeln.

Alle zwölf Textformatbereiche: Erzählen, Beschreiben, Berichten, Informieren, Erklären, Anleiten, Argumentieren, Appellieren, kommunikative Textformen, poetisch/kreativ, Analysieren/Interpretieren, Dokumentieren/Reflektieren. Konkrete Textsorten und Zwischenebenen, vollständige Artikel nach Masterplan mit vier Abschnitten Was ist das? / Wie geht das? / Wie schreibe ich das? / Worauf achte ich? Definition, Funktion, Adressat, Merkmale, Bauplan, konkrete Schritte, Wörter, Chunks, Formulierungsfamilien, Textprozeduren, Grammatik, Modelltext, Schwierigkeiten, Planung, Revision, Kriterien, Differenzierung, Quellen. Feste Reihenfolge, empfohlener Bauplan und freie Gestaltung unterscheiden.

Richtig schreiben: Laute, Buchstaben, Silben, Rechtschreibung, Grammatik; Laut-Buchstaben-Beziehungen, Anlauttabellen, Rechtschreibstrategien, Wortfamilien, Verlängern/Ableiten, Großschreibung, Wortarten/-formen/-bildung, Wortgruppen, Satzglieder, Satzbau, Satzarten, Zeitformen, Textgrammatik und Sprachwirkung. Alles mit Wort- und Textartikeln verknüpfen.

Vier unabhängige Dimensionen: vier Inhaltsbereiche, vier Niveaus Sonne/Wolke/Mond/Stern (kumulativ, keine Klassenstufen), vier Lernwerkstätten Action/Fantasie/Üben/Knobeln (gemeinsame Ziele, keine Lerntypen), vier Hilfewege Zeig es mir!/Gib mir Ideen!/Hilf mir dabei!/Schau mit mir! Kontextbezogene Hilfekarten, Four optional, keine Popups. Mein Lernen als Nachschlagebereich für Ziele, Planung, Strategien, Selbstprüfung. Alle 43 Zielsprachen gemäß Masterplan, zentrale und kartenbezogene Auswahl, Deutsch verfügbar, RTL und Schriftunterstützung, fehlende Übersetzungen kennzeichnen. Audio mit Wiederholung, Pause, Geschwindigkeit; geprüfte Lautaufnahmen statt Buchstaben-TTS. Suche fehlertolerant, Wortformen, Synonyme, Übersetzungen, Themen, Bilder, Buchstaben und geeignete Lautzugänge. Sprachsuche nur nach Datenschutzprüfung.

## Abnahme und Lieferumfang
Kompetenznetz und wissenschaftliche Quellenregister erhalten; belegte Aussagen, didaktische Ableitungen, eigene Beispiele und Entwürfe unterscheiden. Keine erfundenen Quellen/Seitenzahlen. Keine Konten, Tracking, Werbung, persönliche Sammlungen, Speicherung von Kindereingaben oder externe Verarbeitung. Hosting-Datenschutz gesondert prüfen. Teste 100/1.000/10.000/50.000 synthetische Datensätze, nie als echte Wörter veröffentlichen. Prüfe Schema, IDs, Links, Relationstypen, Bildrechte, Freigaben, Suche, Niveaus, Sprachen, Audio, responsive Darstellung, Barrierefreiheit, Ladezeit und Regressionen. Tatsächliche Browser- und visuelle Tests soweit möglich; nicht durchgeführte Tests offen nennen. Liefere Code, Daten, Vorlagen, Import-/Bildskripte, Workflows, Tests, Anforderungsmatrix, Dokumentation und Vorschau. Reihenfolge: Inventar → Schema → Import/Netz/Bild → Seiten/Navigation → Design → Sprach-/Textfunktionen → Hilfen/Sprachen/Audio → Inhaltsprüfung → Tests → Freigabe. Keine bloße Demo als Endprodukt.

## Eingebettete Projektspezifikation
Der nachfolgende Masterplan V6.0 ist die detaillierte Grundlage. Historische Angaben zum technischen Stand sind anhand des aktuellen Repositorys zu prüfen. Der Auftrag oben ergänzt ihn insbesondere um die verpflichtende Bild- und Import-Engine.

# Mein Schreibwortschatz – FOUR for Learning
## Masterplan V6.0 · Zentrale Projektspezifikation

Stand: 1. Dezember 2026 | Zielplattform: GitHub Pages | Status: Konzept, nicht veröffentlicht

## 0. Verbindlichkeit und Leseschlüssel

**Aktueller Stand:** Abschnitt 22 enthält die jüngsten Design- und Sprachentscheidungen und hat Vorrang vor widersprechenden älteren Abschnitten. Ältere Forschungsstände bleiben als Arbeitsstand erhalten.

Diese Datei konsolidiert den bisherigen Projektverlauf. Neuere Entscheidungen ersetzen widersprechende ältere Entwürfe. Insbesondere ist der persönliche digitale Schreibtisch vollständig gestrichen. Die Datei ist eine Arbeitsgrundlage, keine wissenschaftlich oder rechtlich freigegebene Publikation.

- **B**: ausdrücklich beschlossen oder im Gespräch bestätigt.
- **E**: eigener Entwurf zur Umsetzung; keine etablierte wissenschaftliche Klassifikation.
- **Q**: konkrete eingesehene Quellenstelle stützt die Aussage.
- **O**: offen, insbesondere Originalquellen, Lizenz, technische Machbarkeit oder Freigabe.
- **A**: didaktische Ableitung, nicht identisch mit der Quelle.

Bei Konflikten gilt: Datenschutz und Nachschlagecharakter vor Funktionsumfang; fachliche Richtigkeit vor Vereinfachung; aktuelle Beschlüsse vor älteren Entwürfen. Änderungen an Grundsatzentscheidungen werden dokumentiert. Technische Detailentscheidungen darf die Entwicklung selbstständig vorbereiten.

## 1. Produktauftrag [B]

Ein frei zugängliches digitales Sprach- und Schreibhilfewerk für Grundschulkinder, einschließlich Kindern mit Deutsch als Zweitsprache und Kindern am Anfang des Schriftspracherwerbs. Kein Lehrbuch, kein Lernmanagementsystem, kein Schreibprogramm, keine Pflichtaufgaben, kein Ersatz für Unterricht. Vergleichbar mit einem kindgerechten, vernetzten Lexikon. Zugang unmittelbar über Link oder QR-Code auf dem Schul-iPad. Lehrkräfte brauchen keine Materialien auszudrucken oder vorzubereiten. Unterrichtsmaterialien bleiben unabhängig. Weiterführende Schulstufen sind nicht Teil der ersten Version.

**Digital nachschlagen. Analog arbeiten.** Kinder suchen, sehen, hören, verstehen, entdecken und wählen Hilfen; sie sammeln Wörter, planen, schreiben und überarbeiten im Heft. Kein persönlicher Schreibtisch, keine Merkliste, keine Notizen, keine digitalen Schreibpläne, keine eigenen Texte, keine Aufnahmen, keine Portfolios. Auch Mein Lernen ist nur ein Nachschlagebereich. Temporäre Navigation und Anzeigeauswahl sind zulässig, nicht das Sammeln eigener Inhalte. Suchtexte dienen ausschließlich der unmittelbaren Suche.

Erfolg: Ein Kind findet ohne Lesekompetenz möglichst selbstständig eine passende Hilfe, versteht sie und kann damit im Heft weiterarbeiten. Keine individuelle Erfolgsmessung durch die Website.

## 2. FOUR for Learning [B/E]

Das selbst entwickelte FOUR-Konzept bildet das pädagogische Dach: Freedom (selbst entscheiden), Organization (Hilfen finden), Understanding (verstehen), Reinforcement (üben und festigen). Die kindgerechten Erklärungen sind eigene Adaptationen. Das ursprüngliche englischdidaktische Konzept wird nicht als empirisch validiertes Deutschmodell ausgegeben. Farben sind flexible Zugänge, keine Persönlichkeitstypen, keine Leistungsgruppen.

### 2.1 Vier unabhängige Dimensionen (4 × 4 × 4 × 4)

| Dimension | Vier Ausprägungen |
|---|---|
| Inhaltsbereiche | Wörter finden; Sätze bauen; Texte schreiben; Richtig schreiben |
| Lernzugänge | Rot Actionwerkstatt – erleben und etwas bewirken; Gelb Fantasiewerkstatt – erfinden und gestalten; Grün Übungswerkstatt – üben und festigen; Blau Knobelwerkstatt – knobeln und verstehen |
| Anforderungsniveaus | Sonne; Wolke; Mond; Stern |
| Hilfewege | Zeig es mir!; Gib mir Ideen!; Hilf mir dabei!; Schau mit mir! |

Alle Dimensionen frei kombinierbar, keine Pflichtreihenfolge, keine festen Klassenstufen. Gemeinsame Inhalte werden referenziert statt 256-fach dupliziert. FOUR als Dach ist keine zusätzliche Auswahlachse. Werkstätten bieten Anregungen für analoge Tätigkeiten, keine digitalen Schülerprodukte. Rot: authentische Sprachhandlungen, Missionen, Bewegung, Überzeugen, Entdecken, Ausprobieren, Entscheiden, Reporteraufträge. Gelb: Figuren, Geschichtenwürfel, kreative und szenische Impulse. Grün: Hör-, Lese- und Schreibübungen im Heft, bekannte Muster. Blau: Sortieren, Vergleichen, Sprachrätsel, Regeln entdecken. Keine Zuordnung von Genres ausschließlich zu Farben. Wettbewerbscharakter nicht verpflichtend.

### 2.2 Differenzierung

Sonne: grundlegender Wortschatz, kurze Erklärungen und Sätze. Wolke: erweiterter Wortschatz und einfache Verbindungen. Mond: präzisere Wörter, differenzierte Merkmale und erweiterte Sätze. Stern: anspruchsvollere Wörter und vielfältigere Satzstrukturen, weiterhin Einfache Sprache. Alle Kompetenzen grundsätzlich auf allen Niveaus; Komplexität statt Ausschluss. Bilder, Audio, Übersetzungen, Hilfen und alle Wörter bleiben frei erreichbar. Kein automatisches Einstufen. Ob Niveau global oder je Bereich gewählt wird, ist offen; Empfehlung: jederzeit änderbar, ohne Speicherung. Niveaus sind eigene didaktische Konzeption, nicht normierte Entwicklungsstufen.

### 2.3 Hilfewege

- Zeig es mir!: Bildwörterbuch, Bedeutung, Übersetzung, Aussprache, Beispiele, Regeln, Modelltexte.
- Gib mir Ideen!: Bilder, Geschichtenwürfel, Gedankenschwarm, Wortnetze, Figuren, Orte, Fragen, Geschichtenanfänge.
- Hilf mir dabei!: Laut-/Silbentabellen, Wort- und Satzbaukasten, Satzanfänge, Verbindungen, Textbaupläne, roter Faden, Planungskarten als Vorbilder fürs Heft.
- Schau mit mir!: Textlupe, Rechtschreibstrategien, Wiederholungen, Satzverbesserung, Checklisten zum Nachlesen, Textvergleich, Schreibkonferenz.

Hilfekarten: standardmäßig eine Karte, wahlweise 1/2/3/alle, blättern und direkt auswählen, keine Pflichtfolge. Variable Kartenzahl. Typen: Impuls, Bild, Wortliste, Formulierung, Gerüst, Beispiel, Anleitung, Prüffrage. Vorlesen, vergrößern, anders erklären/übersetzen. Frühere Funktion „Das brauche ich“ zum Sammeln entfällt.

## 3. Informationsarchitektur und Gestaltung [B/E]

Startseite: Titel Mein Schreibwortschatz; vorgeschlagener Leitsatz „Deine Wörter. Deine Texte. Dein Lernweg.“; zentrale Suche; Mein Lernen als gebündelter Zugang; vier Niveaus; vier Schreibhilfebereiche in neutralen Farben; darunter vier farbige Werkstätten mit weißem FOUR-Kreis im Mittelpunkt. Kombination aus gruppierter Startseite und zentralem FOUR-Motiv bestätigt. Logo öffnet kindgerechte Erklärung mit Audio und separaten Fachinformationen für Lehrkräfte. Konkrete Farbwerte, Layout und Logo noch zu gestalten.

| Hauptbereich | Unterbereiche |
|---|---|
| Wörter finden | Bildwörterbuch, Themen, Geschichtenwelten, andere Wörter, Wortleitern, Merkmale, Wortnetze |
| Sätze bauen | Satzbausteine, Satzanfänge, Satzverbindungen, Wortgruppen, Satzmuster |
| Texte schreiben | Textsorten, Textbaupläne, Ideen, Planung, Formulierung, Schreibtipps, Analyse, Deutung, Überarbeitung |
| Richtig schreiben | Laute und Buchstaben, Silben, Rechtschreibung, Grammatik |
| Mein Lernen | Lernziele, Lernplanung, Lernstrategien, Selbstkontrolle, Selbsteinschätzung, Weiterlernen – ausschließlich als Nachschlagehilfen |

Navigation: Startseite, zurück, vorwärts, Suche, Sprache, Hilfen, Niveaus; kontextuelle Querverweise und direkte Links/QR-Codes. Keine persistenten Verlaufsspeicher der Anwendung. Symbole einheitlich für iPad, Heft, allein, gemeinsam, Bewegung, Sprechen. Aufgaben finden außerhalb der Website statt. Druckschrift Süd für Kinderoberfläche beschlossen; Webfont-Lizenz und technische Eignung offen, keine unlizenzierte Einbettung. Große Touchflächen, skalierbare Schrift, Kontrast, klare Hierarchie, keine Information allein durch Farbe, Alternativtexte, Tastaturbedienung. WCAG 2.2 als Prüfgrundlage, keine Konformitätsbehauptung vor Test.

## 4. Einfache Sprache und Mehrsprachigkeit [B]

Alle Kindertexte einschließlich Navigation, Definitionen, Regeln, Anleitungen, Aufgaben, Hilfekarten und Audio in verständlicher Einfacher Sprache. Kurze Sätze, möglichst ein Gedanke pro Satz, aktive Verben, direkte Du-Ansprache, konkrete Beispiele, Fachbegriffe erklären statt pauschal vermeiden. Nicht verniedlichen. Fachlich korrekt bleiben. Auch Stern bleibt verständlich. Wissenschaftlicher Lehrkräftebereich darf Fachsprache verwenden. Keine Behauptung normgerechter Leichter Sprache. DIN ISO 24495-1, DIN 8581-1, DIN SPEC 33429 und Bredel/Maaß sind Rechercheaufträge.

Zentrale Erklärungssprache und lokaler Wechsel je Inhalt; Deutsch bleibt verfügbar. Keine dauerhafte Speicherung der Sprachwahl. Übersetzungen redaktionell vorab erstellen, nicht durch externe Live-Dienste. Kandidaten: Englisch, Türkisch, Arabisch, Ukrainisch, Russisch, Polnisch, Französisch, Rumänisch, Italienisch, Spanisch, Persisch; Auswahl und Reihenfolge offen. RTL-Layout prüfen. Übersetzung nach Wortbedeutung und Kontext, nicht nur Zeichenfolge; fachliche und muttersprachliche Prüfung. Audio für Überschriften, Wörter, Definitionen, Beispiele, Regeln und Modelltexte; keine Schüleraufnahmen. Vorproduzierte lizenzierte Audios bevorzugen; Browser-TTS nur nach Datenschutzprüfung. Lautaufnahmen fachlich prüfen, keine Buchstabennamen statt Phonemen und keine künstlichen Zusatzvokale.

## 5. Wissenschaftliche Grundlagen und Kompetenznetz

### 5.1 Konkret eingesehene Grundlagen [Q]

- Borst, Julia; Brandt, Katja; Wolf, Florian (2026): Handreichung: Basale Kompetenzen im Deutschunterricht der Grundschule diagnostizieren und fördern, S. 37: zwölf basale Teilkompetenzen der Textproduktion; S. 44: authentische Schreibsituation, Schreibfunktion, Wirkung und Textmuster; S. 45: ineinandergreifende Prozesse, Methodenvielfalt, Textprozeduren und Revision. S. 59: Sprechen und Zuhören als integrative Grundlage. Projektdatei `Handreichung Basale Kompetenzen Deutsch - Finale Fassung April 2026.pdf`.
- Hochstadt, Krafft & Olsen: Deutschdidaktik, S. 110: entlastende Funktion des Textmusterwissens als Handlungswissen; Kriterien aus dem kommunikativen Kontext. Projektdatei `Hochstadt_Deutschdidaktik_9783838559414.pdf`. Ausgabejahr und vollständige Bibliografie vor Veröffentlichung abgleichen.
- Handreichung zum Grundwortschatz Hessen: Abschnitt „Individuelle Grundwortschätze“ und „Themenbezogene Grundwortschätze“: thematische Wortlisten allein eignen sich kaum für orthografische Musterbildung; sprachsystematische Auswahl und individuelle Interessen unterscheiden. Fundstellenseite noch zu ergänzen. Projektdatei `grundwortschatz.pdf`.

### 5.2 Kompetenznetz [Q/A]

Die folgenden zwölf Kategorien beruhen auf Borst et al., S. 37; IDs und Hilfen sind eigene Ableitungen.

| ID | Teilkompetenz | Nachschlagehilfe |
|---|---|---|
| TP-P01 | Ideen generieren | Bildimpuls, Gedankenschwarm |
| TP-P02 | Adressaten- und Situationsbewusstsein | Für wen und warum schreibe ich? |
| TP-P03 | Strukturieren | Textbauplan, roter Faden |
| TP-P04 | Schreibziele setzen | Zielbeispiele |
| TP-V01 | Formulierungsfähigkeit | Wortgruppen, Satzbau |
| TP-V02 | Kohärenz herstellen | Konnektoren, Wiederaufnahmen |
| TP-V03 | Textsortenkenntnis | Merkmale, Modelltexte |
| TP-V04 | Sprachliche Gestaltung | genaue Wörter, Satzanfänge |
| TP-U01 | Selbstüberprüfung | Textlupe |
| TP-U02 | Revisionsstrategien | Inhalt, Struktur, Sprache, Form |
| TP-U03 | Fehlerkorrektur | Rechtschreib- und Satzzeichenhilfen |
| TP-U04 | Feedback nutzen | Schreibkonferenz, Rückmeldefragen |

Keine lineare Kompetenzpyramide: Auch Anfänger können analysieren, deuten und überarbeiten, etwa mündlich oder bildgestützt. Kompetenz, Indikator, Ziel, Methode, Hilfe und Anforderungsniveau getrennt modellieren. Kein Erfassen individueller Lernstände.

### 5.3 Forschungsregister [O, frühere Arbeitsstände, erneut am Original prüfen]

- KMK (2022), Bildungsstandards Deutsch Primarbereich, insbesondere S. 14–16; Funktionen Ausdrücken, Darstellen, Appellieren. https://www.kmk.org/ ; aktuelles hessisches Kerncurriculum ergänzen.
- Bereiter (1980), Bereiter/Scardamalia (1987): assoziativ-expressives, performativ-normorientiertes, kommunikatives, kritisches, epistemisches Schreiben; Hochstadt S. 62–64 als frühere Fundstellen. Keine starre Stufenfolge.
- Flower/Hayes (1980/1981), Baurmann (1990), Fix, Philipp: rekursive Schreibprozesse, Monitoring, Aufgabenfeld, Langzeitgedächtnis, Motivation und motorische Anforderungen. Projektdatei `Grundlagen Fl.  Hayes - Bauermann.pdf`; Originalbibliografien prüfen.
- Kühn (2000), Ulrich, Steinhoff: Semantisierung, Vernetzung, Reaktivierung; frühere Fundstellen Hochstadt S. 318–327. Nicht als vierstufiges Modell ausgeben.
- Augst, Disselhoff, Henrich, Pohl & Völzing (2007): Text – Sorten – Kompetenz; Längsschnittstudie Klassen 2–4, Erzählung, Bericht, Instruktion, Beschreibung, Argumentation. Volltext auswerten.
- Feilke & Pohl (Hrsg., 2014): Schriftlicher Sprachgebrauch – Texte verfassen; Ohlhus (Erzählen), Feilke (Berichten), Ossner (Beschreiben), Bachmann (Instruieren), Pohl (Argumentieren), Steinhoff (Referieren). Einzelkapitel prüfen.
- Feilke & Rezat (2020): Textprozeduren. Werkzeuge für Schreiben und Lesen, Praxis Deutsch 281, S. 4–13; (2021) Erklärtexte lesen und schreiben, Praxis Deutsch 285, S. 4–13. Bibliografie und Volltexte prüfen.
- Fornol & Wildemann (2023): Der bildungssprachliche Texthandlungstyp Beschreiben im Sachunterricht der Grundschule, Zeitschrift für Grundschulforschung 16, 61–74. https://doi.org/10.1007/s42278-022-00158-7 ; konkrete Befunde erneut prüfen.
- Bachmann & Becker-Mrotzek (2010): Schreibaufgaben situieren und profilieren, S. 191–209; Anskeit (2019): Schreibarrangements in der Primarstufe; Rüßmann (2018), Fornol (2020): genaue Fundstellen ergänzen.
- Scheerer-Neumann, Brügelmann, Röber, Valtin, Bredel, Menzel, May, Leßmann: Schriftspracherwerb und Orthografie; unterschiedliche Ansätze vergleichen.
- Spinner, Haas, Schilcher/Pissarek, Kohl: Literaturdidaktik; Gibbons, Grießhaber, Dirim, Siebert-Ott, Belke: DaZ; Zimmerman, Boekaerts, Graham/Harris, Philipp: Selbstregulation; Mayer, Sweller, Paas: Multimedia; Prengel, Wagner: Diversität. Konkrete Werke und Belege nachtragen.

Die Forschungsregister sind keine freigegebenen Zitate. Frühere Gesprächsangaben werden nicht als neue Originalprüfung ausgegeben.

## 6. Wortschatz-Mastertaxonomie V3.0 [B/E]

Bestätigte erweiterbare Architektur: sieben Welten, 40 Domänen. Bedeutungsbereich → Themenbereich → Unterthema → Merkmalskategorie → Wortbedeutung; beliebig vertiefbar, Mehrfachzuordnung möglich. Keine starre Baumstruktur im Datenmodell.

| Welt | Domänen |
|---|---|
| Lebendige Welt | 01 Menschen; 02 Tiere; 03 Pflanzen; 04 Pilze; 05 Mikroorganismen und mikroskopische Welt; 06 Körper, Gesundheit, Versorgung |
| Naturwissenschaftliche Welt | 07 Natur und Landschaften; 08 Wetter, Klima, Jahreszeiten; 09 Erde und Weltraum; 10 Stoffe und Materialien; 11 Physikalische Erscheinungen und Energie; 12 Ökologie und Nachhaltigkeit |
| Materielle Welt und Alltag | 13 Gegenstände und Werkzeuge; 14 Orte, Räume, Gebäude; 15 Essen und Trinken; 16 Verkehr, Mobilität, Reisen; 17 Technik und Konstruktion; 18 Medien und digitale Welt |
| Wahrnehmen, Denken, Handeln | 19 Eigenschaften und Beschaffenheit; 20 Sinne und Wahrnehmung; 21 Handlungen und Vorgänge; 22 Gefühle, Bedürfnisse, Persönlichkeit; 23 Denken, Wissen, Erkenntnis; 24 Sprache und Kommunikation; 25 Schule, Bildung, Lernen |
| Gesellschaft, Geschichte, Zusammenleben | 26 Gemeinschaft und Beziehungen; 27 Identität, Vielfalt, Teilhabe; 28 Politik, Demokratie, Recht; 29 Wirtschaft, Geld, Konsum; 30 Arbeit und Berufe; 31 Geographie und Lebensräume; 32 Geschichte und gesellschaftlicher Wandel; 33 Religionen, Weltanschauungen, Ethik |
| Kulturelle und erfundene Welten | 34 Kunst, Musik, darstellende Künste; 35 Literatur und Geschichtenwelten; 36 Sport, Spiel, Freizeit; 37 Fantasie und Fiktion |
| Abstrakte und relationale Welt | 38 Raum, Lage, Richtung; 39 Zeit und Verlauf; 40 Zahlen, Mengen, Maße und abstrakte Beziehungen |

### 6.1 Vertiefungsraster

Menschen: Körperbau, Körperhaltung, Haut (Hautton, Sommersprossen, Falten, Narben, Muttermale), Gesicht (Form, Augen, Brauen, Nase, Mund, Lippen, Ohren), Haare (Farbe, Länge, Struktur, Dichte, Zustand, Frisur, Tätigkeiten), Kleidung (Kopfbedeckung, Ober-/Unterbekleidung, Schuhe, Accessoires, Materialien, Muster), Handlungen, Gefühle, Körpersprache, Charakter nur anhand belegter Handlungen. Haarstruktur und Frisur getrennt; glatt, wellig, lockig, eng gelockt; Afrohaar nicht mit einer einzelnen Struktur gleichsetzen.

Tiere: Arten, Körperbedeckung (Fell, Federn, Schuppen, Haut, Panzer/Schale), Körperteile, Fortbewegung, Laute, Lebensräume, Behausungen, Ernährung, Verhalten. Pflanzen: Teile, Wuchs, Blatt, Blüte, Frucht, Standort, Entwicklung. Pilze separat; keine Essbarkeitsbestimmung. Viren nicht unbesehen als Lebewesen klassifizieren. Menschen biologisch Tiere, didaktisch eigener Zugang.

Weitere Domänen erhalten nach demselben Verfahren eigene Unterbäume. Die vollständigen früheren Detailbäume aller 40 Domänen sind in der vorliegenden Gesprächszusammenfassung nicht vollständig rekonstruierbar; sie werden nicht als fertig ausgegeben.

Unabhängige Facetten: Farbe, Form, Größe, Struktur, Oberfläche, Material, Konsistenz, Temperatur, Bewegung, Geräusch, Geruch, Geschmack, Zustand, Bestandteile, Funktion, Verhalten, Entwicklung, Wirkung. Zusätzlich Art, Menge, Ort, Zeit, subjektive Bewertung. Geschwindigkeit nicht mit Zeit gleichsetzen. Objektive Merkmale und subjektive Wirkungen trennen.

Wortschatztypen: Alltag, Grundwortschatz, Aufbauwortschatz, Bildungssprache, Fachwortschatz, literarischer Wortschatz, Funktionswortschatz, formelhafte Sprache, Metasprache, emotional-sozialer Wortschatz. Thematische und orthografisch systematische Wortauswahl getrennt.

Acht Einstiege: Themen, Wortarten, Schreibabsichten, Merkmale, Wortbeziehungen, Geschichtenwelten, Laute/Buchstaben, Formulierungen. Wortartenfilter: Nomen, Verben, Adjektive, weitere Wortarten, Wortgruppen, Sätze. Adverbial gebrauchte Adjektive bleiben Adjektive.

## 7. Wortnetze, Frames und Situationen [E/O]

Wortnetz-Masterarchitektur V2.0 als Entwurf, noch nicht vollständig bestätigt:

| Netz | Relationen |
|---|---|
| Bedeutung | Synonymie, Teilsynonymie, Ähnlichkeit, Polysemie, Homonymie |
| Gegensatz | graduell, komplementär, konvers, reversiv, inkompatibel |
| Begriff | Hyperonymie, Hyponymie, Kohyponymie, Instanz |
| Teil-Ganzes | Bestandteil, Mitglied, Material, Mengenteil, Abschnitt |
| Merkmal | Farbe, Form, Größe, Struktur, Zustand, Funktion |
| Ereignis | Ursache, Implikation, Ergebnis, Zeit, Art und Weise, Ziel |
| Abstufung | Intensität, Geschwindigkeit, Temperatur, Helligkeit, Häufigkeit, Gewissheit |
| Wortbildung | Komposition, Derivation, Konversion, Kurzwort, Wortfamilie, Pertonymie, Partizip |
| Grammatik | Flexion, Konjugation, Deklination, Komparation, Valenz, Rektion, Kongruenz |
| Verbindung | Kollokation, Phraseologismus, Funktionsverbgefüge, Routineformel, Satzbaustein |
| Situation | Frames, Rollen, Gegenstände, Orte, Abläufe |
| Laut | Homophonie, Reim, Minimalpaar, Lautposition, Silbe, Betonung |
| Schrift | Homographie, Graphem, Muster, Wortbaustein, Strategie |
| Sprachgebrauch | Register, Konnotation, Region, historische Variante, Höflichkeit, Absicht |
| Text/Anwendung | Kohäsion, Konnektor, Wiederaufnahme, Textprozedur, Genre, Textsorte |
| Mehrsprachigkeit | Äquivalenz, Teiläquivalenz, falsche Freunde, lexikalische Lücken |

Wortleitern nur für begründbare graduelle Skalen; keine falsche Austauschbarkeit von Synonymen. Wortnetze zeigen Bedeutung, nicht nur Assoziation. Relation mit Quell-/Zielbedeutungs-ID, Richtung, Bedingung, Typikalität, Register, Beleg und Freigabe.

Frame-Architektur: Begriffe → Situationen → semantische Rollen → Handlungsabläufe → sprachliche Realisierung. Thema, Frame, konkrete Situation und Script unterscheiden. Semantische Rollen nicht mit Satzgliedern verwechseln. Offenes Rollenregister: Agens, Patiens, Thema, Experiencer, Stimulus, Rezipient, Benefaktiv, Instrument, Quelle, Ziel, Pfad, Lokation, Ursache, Zeit, Art und Weise, Zweck. Kernrollen nicht zwingend syntaktisch realisiert.

Situationsfamilien (12): Alltag/Selbstständigkeit; Schule/Lernen; Soziales; Bewegung/Reisen; Natur/Umwelt; Wahrnehmung/Gefühle; Herstellen/Verändern; Abenteuer/Spannung; Fantasie/Magie; Gesellschaft/Mitbestimmung; Information/Erkenntnis; Veränderung/Entwicklung.

Frame-Familien (30, eigene didaktische Gruppierung): Existenz/Identität; Eigenschaften/Zustände; Teil/Ganzes; Raum/Lage; Bewegung; verursachte Bewegung; körperliche Handlungen; Veränderung; Herstellung/Gestaltung; Lebensvorgänge; Wahrnehmung; Emotion/Empfindung; Denken/Wissen; Wünschen/Beabsichtigen; Planen/Entscheiden; Versuchen/Gelingen; Suchen/Entdecken; Kommunikation; Bewertung/Meinung; Beeinflussung/Aufforderung; soziale Begegnung; Hilfe/Fürsorge; Konflikt/Verständigung; Besitz/Übertragung; Handel/Austausch; Regeln/Möglichkeiten; Ursache/Wirkung/Zweck; Zeit/Ereignisverlauf; Menge/Grad/Vergleich; Text/sprachliche Darstellung. Nicht als offizielles FrameNet-Inventar ausgeben. Offizielle IDs, Frame-Elemente, Vererbung und Perspektivwechsel am Original prüfen. Scripts als typische, nicht notwendige Abläufe. Situations- und Ideenwerkstatt als Querverweis, kein zusätzlicher Hauptbereich.

## 8. Sätze bauen und Schreibfunktionen [B/E]

Vier Ebenen: Wort → Wortgruppe → Satz → Text; alle frei zugänglich. Beispiel: der Drache → ein furchterregender Drache → Plötzlich entdeckte ich einen Drachen → zeitlich und inhaltlich verbundene Sätze. Satzbaukästen zeigen vorgefertigte grammatisch korrekte Beispiele; keine eigenen Texteingaben. Kasus, Kongruenz, Verbformen und Adjektivendungen explizit prüfen, keine naive Zeichenkettenverkettung.

Chunks nach Sprachhandlung: Besitz (Ich habe …), Benennen (Das ist …), Vorhandensein (Es gibt …), Beschreiben (Sie trägt …), Wahrnehmen (Ich sehe …), Gefühle (Ich fühle mich …), Wünsche (Ich möchte …), Fähigkeiten (Ich kann …), Absichten (Ich will …), Vermuten (Vielleicht …), Begründen (… weil …), Vergleichen (… wie …), Meinung (Ich finde …), Erlebnisse (Mir ist … passiert). Satzanfänge nach Funktion: beginnen, zeitlich fortsetzen, beschreiben, räumlich orientieren, Spannung, Gefühle, begründen, vergleichen, Gegensatz, Ergänzung, Vermutung, Erklärung, Anleitung, Beleg, Analyse, Deutung, Einschränkung, Schlussfolgerung, Abschluss. Textprozeduren verbinden Handlung und sprachliche Form, nicht bloß Listen von Satzanfängen.

Schreibtipps: Wiederholungen vermeiden, präzisieren, Spannung gestalten, Gefühle und Sinne darstellen, Vergleiche/Metaphern, direkte Rede und Redeverben, Konnektoren, Satzanfänge variieren, Geräusche und Atmosphäre, Sätze erweitern. Eigene Vorher-nachher-Beispiele; keine automatische Korrektur von Schülertexten.

## 9. Textsorten- und Textmuster-Mastertaxonomie [E/O]

Schreibfunktion, Schreibhandlung/Textmuster, Textsorte, Genre, schulisches Schreibarrangement, Textbaustein, Textprozedur und sprachliches Mittel getrennt erfassen. Mehrfachzuordnung: Ein Brief kann erzählen, informieren, appellieren oder argumentieren. Keine universelle Einleitung-Hauptteil-Schluss-Schablone. Die folgende Arbeitsliste ist nicht als wissenschaftlich abschließend validiert auszugeben.

| Bereich | Formen und Recherchegegenstände |
|---|---|
| Erzählen | Erlebnis-, Fantasie-, Abenteuer-, Tier-, Grusel-, Detektivgeschichte; Märchen, Fabel, Sage; Bilder-, Reizwort-, Fortsetzungs-, Perspektiv- und Bilderbuchgeschichte als teilweise schulische Arrangements |
| Beschreiben | Personen, Tiere, Gegenstände, Pflanzen, Räume, Orte, Landschaften, Bilder, Vorgänge, Wege, Schaubilder, Diagramme, Zustände, Sinneseindrücke, Wetter, Selbstbeschreibung |
| Berichten | Ereignis, Unfall, Ausflug, Sport, Schule, Projekt, Beobachtung, Zeitung |
| Informieren | Sachtext, Lexikoneintrag, Steckbrief, Plakat, Zusammenfassung, Interview, Referat |
| Erklären | Begriff, Sachverhalt, Zusammenhang, Ursache, Lösungsweg, Naturphänomen |
| Anleiten | Rezept, Bastel-/Bau-/Spiel-/Weganleitung, Gebrauchsanweisung, Experiment, Pflege |
| Argumentieren | Meinung, Begründung, Stellungnahme, Buch-/Spiel-/Filmempfehlung, überzeugender Brief |
| Appellieren | Bitte, Wunsch, Aufforderung, Aufruf, Werbung, Hinweis, Regel, Beschwerde |
| Kommunikative Formen | persönlicher/sachlicher Brief, Postkarte, Einladung, Dank, Glückwunsch, E-Mail, Nachricht, Anfrage, Bestellung |
| Poetisch/kreativ | Gedicht, Elfchen, Akrostichon, Rondell, Haiku, Parallelgedicht, Reim, freies Gedicht, Bildgedicht, Dialog, Theaterszene |
| Analysieren/Interpretieren | Figuren, Handlung, Gedichte, sprachliche Mittel, Wirkung, Textstellen, Vergleich, begründete Deutung |
| Dokumentieren/Reflektieren | Tagebuch, Lesetagebuch, Lernreflexion, Beobachtungsnotiz, Versuchsprotokoll, Stichpunkte, Merkzettel, Checkliste, Schreibplan (teils Arbeitsformen) |

Geschichtenwelten als eigene Genre-Facette: Fantasy, Märchen, Abenteuer, Grusel, Detektiv, Science-Fiction, Tiergeschichte, Fabel, Alltag, Humor, Piraten, historisch. Je Welt Figuren, Wesen, Orte, Zeit, Gegenstände, Fähigkeiten, Eigenschaften, Handlungen, Konflikte, Emotionen, Atmosphäre, Sinne, Formulierungen.

### 9.1 Verbindlicher Artikelstandard [B]

Vier sichtbare Fragen: Was ist das? Wie geht das? Wie schreibe ich das? Worauf achte ich? Hilfekarten einzeln oder zusammen anzeigen. Fachlicher Hintergrund mit 20 Feldern: Definition, Schreibfunktion, Situation, Adressat, Merkmale, Aufbau/Reihenfolge, Inhaltsbausteine, Wortschatz, Wortgruppen, Satzanfänge, Satzbausteine, Grammatik, Textverknüpfungen, Gestaltungsmittel, Planung, Modelltexte, Schwierigkeiten, Differenzierung, Überarbeitung, Quellen.

Konkrete nummerierte Schritte mit Handlungsanweisung, Inhalt, Wortschatz, Formulierung und Beispiel pro Abschnitt; vollständiger eigener Modelltext und Textlupe. Drei Strukturtypen: feste Reihenfolge (wenn sachlich notwendig), empfohlener Bauplan (wenn entlastend), freie Gestaltung (wenn mehrere Lösungen möglich). Notwendig, typisch, optional und austauschbar kennzeichnen. Einfache Sprache bedeutet nicht Verzicht auf klare Struktur. Alle Niveaus behalten notwendige Bestandteile. Strukturprinzipien: chronologisch, räumlich, hierarchisch, thematisch, kausal, prozedural, argumentativ, konventionell, formal-poetisch.

### 9.2 Forschungspaket 01 – Beschreiben (Entwurfsstand)

Die konkreten Reihenfolgen sind eigene Arbeitsgerüste, keine wissenschaftlich nachgewiesenen Pflichtschemata. Fornol/Wildemann, Ossner, Augst, Anskeit und Rüßmann sind gezielt auszuwerten. Beschreibung nach Schreibziel und Adressat; Präsens häufig passend, nicht immer zwingend; Beobachtung und Vermutung trennen.

| ID | Form | Vorgeschlagene Reihenfolge |
|---|---|---|
| BES-01 | Person | bekannte relevante Angaben → Gesamteindruck/Körper → Haare → Gesicht → Kleidung/Schuhe → besondere Merkmale |
| BES-02 | Tier | Benennen → Größe/Körper → Kopf → Körperbedeckung → Gliedmaßen → Besonderheiten |
| BES-03 | Gegenstand | Benennen → Größe/Form → Farbe/Material → Teile → Besonderheiten → ggf. Funktion |
| BES-04 | Pflanze | Benennen → Wuchs → Stängel/Stamm → Blätter → Blüten/Früchte → weitere sichtbare Teile |
| BES-05 | Raum/Ort | Benennen → Perspektive → Überblick → räumlich geordnete Einzelheiten → Besonderheiten |
| BES-06 | Landschaft | Überblick → Vordergrund → mittlerer Bereich → Hintergrund, sofern passend |
| BES-07 | Bild | Benennen → Überblick → Bildbereiche → Figuren/Handlungen → Einzelheiten |
| BES-08 | Vorgang | Benennen → Beginn → Schritte → Veränderung → Ergebnis/Fortsetzung |
| BES-09 | Weg | Start → Abschnitte → Orientierungspunkte → Ziel |
| BES-10 | Schaubild | Thema → Teile → Anordnung → Zusammenhänge |
| BES-11 | Diagramm | Thema → Größen/Einheiten → Werte → Auffälligkeiten |
| BES-12 | Zustand | Gegenstand → Zeitpunkt → Zustand → Merkmale |
| BES-13 | Sinne | Gegenstand → relevante Wahrnehmungsbereiche → präzise Eindrücke |
| BES-14 | Wetter | Ort/Zeit → Bewölkung → Temperatur → Wind → Niederschlag |
| BES-15 | Selbstbeschreibung | Schreibziel → relevante selbst gewählte Merkmale |

BES-01 Beispiel: „Schreibe zuerst, wen du beschreibst. Nenne nur Angaben, die du kennst und brauchst. Beschreibe dann den Körper. Beschreibe Haare und Gesicht. Beschreibe die Kleidung von oben nach unten. Nenne weitere Merkmale, an denen man die Person erkennt.“ Satzhilfen: Die Person hat …; Ihre Haare reichen bis …; Die Person trägt …; Besonders auffällig ist … . Keine Alters-, Herkunfts- oder Charaktervermutung. Textlupe: Kann jemand die Person erkennen? Sind die Merkmale genau und geordnet?

BES-02 Tierbeschreibung äußerer Merkmale von umfassendem Tiersachtext unterscheiden. BES-03 Wortschatz Form, Material, Oberfläche, Teile, Zustand. BES-04 botanische Terminologie prüfen. BES-05 Perspektive explizit: Vom Eingang aus …; links, gegenüber, zwischen. BES-06 räumliche Ordnung nur soweit passend. BES-07 Beschreibung, Analyse und Deutung unterscheiden. BES-08 Vorgang (was geschieht), Erklärung (warum), Anleitung (was tun), Bericht (was geschah) unterscheiden; Übergänge zulassen. BES-09–15 sind bislang Rechercheeinträge, nicht vollständig ausgearbeitete Artikel.

Textprozeduren-Inventar (eigene Systematisierung): identifizieren, kategorisieren, definieren, qualifizieren, quantifizieren, strukturieren, lokalisieren, perspektivieren, vergleichen, temporalisieren, funktionalisieren, verallgemeinern, erklären, hervorheben. Beispiele und Belege pro Textsorte prüfen.

## 10. Schreibprozess, Lernstrategien und Literatur [B/E]

Acht freie Zugänge: Schreibziel finden, Ideen finden, Text planen, Text aufbauen, Text formulieren, Text lesen, Text verbessern, Text präsentieren. Rekursiv, kein Pflichtworkflow. Planungsbeispiele: Bildfolge, Mindmap, Cluster, Gedankenschwarm, Stichpunkte, Karteikarten, Zeitstrahl, Figurenkonstellation, Vergleichstabelle, Concept-Map, Ursache-Wirkung, Spannungsbogen, Argumentationsplan (Aussage–Begründung–Beispiel), Deutungsplan (Beobachtung–Beleg–Deutung), W-Fragen. Roter Faden als Beispiel: Ausgangssituation → auslösendes Ereignis → Herausforderung → Lösungsversuch → Auflösung, nicht für alle Geschichten zwingend. Alle Planungen im Heft oder mit analogen Materialien.

Individuelle Schreibwege als optionale Strategien, keine fünfte FOUR-Dimension: erst planen, erst schreiben, erst sprechen, in Teilen, mit Bildern, Karten, Zeichen, kleinen Etappen. Akademische Strategien aus den drei DOCX-Dateien nicht unkritisch auf Kinder übertragen; keine festen Schreibtypen oder 25-Minuten-Vorgaben.

Mein Lernen: SMART-Zielbeispiele (Was genau? Woran erkenne ich es? Warum? Kann ich es schaffen? Bis wann?), Planung, Strategien, Selbstkontrolle, Selbsteinschätzung (Pflanzensymbole als Beispiele), Weiterlernen. Keine Eingabe, Speicherung oder Protokollierung. Regelbasierter Schreibbegleiter darf durch Auswahl vorgegebener Themen/Probleme zu Hilfen führen; keine KI-API, keine individuelle Diagnose. Werkstattaufgaben können analog durchgeführt werden.

Literarisches Lernen: explizite/implizite Bedeutung, semantische Ordnung, sprachliche Gestaltung, Figuren, Zeit, Handlung, Vermittlung, fiktionale Welten, Kultur als Recherchefelder (Schilcher/Pissarek; Original prüfen). Handlungs- und produktionsorientierte Zugänge: szenisches Spiel, Perspektivwechsel, Weitererzählen, Standbild, Gegentext, Hörspiel als analoge Anregungen. Keine Veröffentlichung geschützter literarischer Texte ohne Rechte. Literaturverstehen bereits im Grundschulalter, altersangemessene Deutung statt Gymnasialaufsatz.

## 11. Richtig schreiben [B/E]

Laute/Buchstaben: Anlauttabelle, Lauttabelle, Groß-/Kleinbuchstaben, Silbentabelle, Lautverbindungen sch/ch/ei/au/eu, ähnliche Laute, An-/In-/Auslaut, Betonung, Schreibrichtung. Phonem, Graphem, Buchstabenname und Laut unterscheiden. Silbenmodelle und Silbenhäuser anhand Literatur vergleichen, keine ungeprüfte Methode verpflichtend machen. Audioqualität und Aussprache fachlich prüfen.

Rechtschreibung: Groß-/Kleinschreibung, Verlängern, Ableiten, Wortfamilien, Vokallänge, Doppelkonsonanten, ck/tz, langes i, h, s/ss/ß, v/x/q, Zusammensetzungen, Getrennt-/Zusammenschreibung, Zeichensetzung, direkte Rede, Worttrennung. Mitsprechen, Verlängern, Ableiten, Merken als Strategieinventar mit Anwendungsgrenzen. Amtliches Regelwerk als normative Referenz, didaktische Regeln nicht mit amtlichen Regeln verwechseln. Jede Karte: Phänomen, wann hilfreich, Schritte, Beispiele, Gegenbeispiele, Prüffrage, Quellen.

Grammatik: Nomen, Verben, Adjektive, Artikel, Pronomen, Präpositionen, Konjunktionen, Adverbien und weitere Wortarten; Satzglieder, Satzarten, Satzbau, Kasus, Numerus, Genus, Kongruenz, Präsens/Perfekt/Präteritum/Futur, Wortbildung, Flexion. Fachwortglossar mit Beispielen, Audio und Querverweisen. Schulische Farben nur nach Konsistenzprüfung. Kein falscher Merksatz wie „alle Nomen kann man anfassen“.

## 12. Suche, Medien und Diversität [B/E/O]

Bildnavigation zuerst; Textsuche fehlertolerant (Fuks/Fux → Fuchs als Beispiel), alphabetisch, Anlaut, Merkmale, Wortart, Bedeutung, Genre, Schreibabsicht. Suche lokal im Browser über statischen Index, keine Übermittlung. Sprachsuche nur bei nachweislich lokaler datenschutzgerechter Verarbeitung und Freigabe; sonst weglassen. Keine Mikrofonfunktion im MVP. Suchanfragen nicht in URLs, Logs oder Analytics speichern. Keine externen eingebetteten Medien.

Wortkarte je Bedeutung: Lemma, Artikel, Plural, Wortart, Bild, Definition, Aussprache, Silben, Formen, Beispiel, Wortverbindungen, Relationen, Themen, Schreibfunktion, Niveauvarianten, Übersetzungen, Rechtschreibhinweise, Quelle, Lizenz. Mehrdeutigkeit getrennt (Bank als Sitzmöbel vs. Geldinstitut). Nicht jedes abstrakte Wort braucht ein irreführendes Bild. Illustrationen konsistent, eigene oder freigegebene Assets, Alternativtexte.

Diversität: kein Standard-Hautton „hautfarben“, keine Hierarchie von Haarstrukturen, keine Körperabwertung, keine Geschlechts-/Berufsstereotype, vielfältige Familien, Behinderung nicht pauschal Krankheit, Religion und Fiktion unterscheiden, Gebärdensprachen als natürliche Sprachen, Mehrsprachigkeit als Ressource. Aus Gesichtsausdruck nicht sicher auf Emotion schließen; Aussehen nicht mit Gut/Böse verknüpfen. Register und Konnotation kennzeichnen: sachlich, wertschätzend, umgangssprachlich, möglicherweise verletzend, veraltet. Selbstbezeichnungen und Fachquellen prüfen. Keine echten Schülerbilder oder Namen.

## 13. Quellen- und Lizenzmanagement [B]

Jede überprüfbare fachliche Aussage erhält Beleg-ID und konkrete Fundstelle. Quellenregister: Autor/Institution, Jahr, Titel, Ausgabe, Verlag/Zeitschrift, Seiten, DOI/URL, Abrufdatum, Quellentyp, tatsächlich eingesehener Umfang, gestützte Aussage, Lizenz, Rechteprüfung. APA-7-orientierte Ausgabe, zusätzlich Fundstellen auch bei Paraphrasen. Wissenschaftlicher Quellenbereich pro Artikel aufklappbar, zentrale Bibliografie. Keine erfundenen Quellen, keine ungeprüften KI-Zitate. Bibliografischer Nachweis ist keine Volltextprüfung.

Recherchepriorität: amtliche Normen und Curricula; wissenschaftliche Originalstudien; Fachmonografien; wissenschaftliche Synthesen; offizielle Handreichungen. Blogs nur als Praxisanregung, nicht alleinige wissenschaftliche Begründung. Korpora belegen Gebrauch, nicht automatisch didaktische Eignung. childLex (Schroeder et al., DOI 10.3758/s13428-014-0528-1), Litkey, DWDS, GermaNet, Leipzig, DeReKo, E-VALBU, grammis, German FrameNet-Konstruktikon, OpenThesaurus, Wiktionary/Kaikki, Wikidata, Wikimedia Commons sind Recherchekandidaten; Zugang, Lizenz, Datenbankrechte und Importbedingungen einzeln prüfen. Keine Schülertexte aus Korpora veröffentlichen ohne Berechtigung. Grundwortschatz Hessen als sprachsystematische Quelle; Zielgrößen 1–2k, 5–10k, 20k+ nur langfristige Planung, keine Mindestzahl zum Start.

Offizielle Prüfstellen: https://www.kmk.org/ ; https://www.rechtschreibrat.com/ ; https://grammis.ids-mannheim.de/ ; https://www.german-framenet.de/ ; https://www.pedocs.de/ ; https://www.fachportal-paedagogik.de/ ; https://www.w3.org/TR/WCAG22/ . Links sind Rechercheeinstiege, nicht in diesem Konsolidierungsschritt neu verifiziert.

Urheberrecht: eigene Erklärungen und Beispiele, keine bloß umformulierten geschützten Materialien; Zitat nur mit Zitatzweck und angemessenem Umfang (§ 51 UrhG), Quellenangabe (§ 63), Unterrichtsausnahme (§ 60a) nicht als pauschale öffentliche Veröffentlichungserlaubnis. Datenbankrechte beachten. https://www.gesetze-im-internet.de/urhg/ . CC0 bevorzugen; CC BY mit Attribution; CC BY-SA mit Bedingungen für Bearbeitungen; NC und ND gesondert prüfen; unbekannte Rechte blockieren. Lizenznachweis pro Text, Bild, Audio, Schrift, Software und Datenquelle. Keine hochgeladenen Fachbücher oder Scans ins öffentliche Repository. Rechtliche Prüfung vor Veröffentlichung, keine Rechtsgarantie.

## 14. Datenschutz und technische Architektur [B/E]

Keine Anmeldung, Schülerprofile, Nutzerdatenbank, persönlichen Sammlungen, Schülertexte, Aufnahmen, Lernverläufe, Analytics, Werbung, Cookies der Anwendung, LocalStorage, SessionStorage, IndexedDB, externe Verarbeitung von Schülereingaben. Nur flüchtige UI-Zustände (Suchfeld, Kartenansicht, Sprache, Niveau); keine persönliche Arbeitsfläche. Keine externen Fonts, CDNs, Tracking-Pixel oder Live-Übersetzung. Statische Dateien und lokale Suche. Hosting kann trotzdem IP-Adressen und technische Zugriffsdaten verarbeiten; GitHub Pages, Datenschutzinformation, Verantwortlichkeit, Impressum, schulische Freigabe und mögliche Alternativen prüfen. Kein Versprechen vollständiger Datenfreiheit des Hostings. Browser-Verlauf/Cache nicht vollständig kontrollierbar; keine Suchbegriffe in URL.

Nur ChatGPT und GitHub als notwendige Arbeitswerkzeuge. Kein Canva/Claude erforderlich. ChatGPT erstellt Entwürfe, Daten, Code, Illustrationen und Prüfungen; GitHub versioniert und veröffentlicht freigegebene statische Dateien. GitHub Actions für Schema-, Link-, Lizenz- und Freigabechecks; keine autonome KI ohne gesonderte API, Kosten und Rechteprüfung. Keine API-Schlüssel im Frontend. Redaktionelle Arbeitsdaten und öffentliche Website trennen; private Arbeitsablage und öffentliches Veröffentlichungsrepository als empfohlene Option, noch zu entscheiden. GitHub ist nicht eingerichtet.

```text
MASTERPLAN.md
PROJEKTREGELN.md
wissenschaft/QUELLEN.md
wissenschaft/quellen.json
wissenschaft/belege.json
wissenschaft/kompetenzen.json
wissenschaft/offene-fragen.json
taxonomien/themen.json
taxonomien/wortnetze.json
taxonomien/frame-families.json
taxonomien/frames.json
taxonomien/frame-elements.json
taxonomien/frame-relations.json
taxonomien/lexical-units.json
taxonomien/situations.json
taxonomien/scripts.json
inhalte/woerter.json
inhalte/satzmuster.json
inhalte/textprozeduren.json
inhalte/textsorten.json
inhalte/hilfekarten.json
inhalte/grammatik.json
inhalte/rechtschreibung.json
inhalte/laute-silben.json
inhalte/lernstrategien.json
rechte/lizenzen.json
rechte/assets.json
qualitaet/freigaben.json
schemas/
prompts/
website/index.html
website/style.css
website/app.js
website/assets/
.github/workflows/
```

### 14.1 Datenmodell (Entwurf)

Stabile IDs, Schema-Version, Sprache und Bedeutung getrennt; keine personenbezogenen Daten. 14 Ebenen: Bedeutung, Grammatik, Lautstruktur, Rechtschreibung, Semantik, Wortbildung, Formulierungen, Textgestaltung, Differenzierung, Kompetenzen, Mehrsprachigkeit, Multimedia, Sprachgebrauch, Qualität. Quellen, Belege und Rechte eigene Entitäten. Beispiel (nicht freigegeben):

```json
{
  "id": "sense-fuchs-tier-01",
  "lemma": "Fuchs",
  "pos": "Nomen",
  "article": "der",
  "plural": "Füchse",
  "definition_de": "Ein Fuchs ist ein Tier aus der Familie der Hunde.",
  "topics": ["tiere"],
  "relations": [],
  "examples": ["Der Fuchs schleicht durch den Wald."],
  "variants": {},
  "translations": {},
  "asset_ids": [],
  "evidence_ids": [],
  "rights_status": "pending",
  "review_status": "draft"
}
```

Leere Beleglisten blockieren Veröffentlichung fachlicher Inhalte. Textbauplan-Datensatz enthält Schritte mit Reihenfolge, Notwendigkeit, Erklärung, Beispiel, Wortschatz-IDs, Satzmuster-IDs, Belegen und Varianten. Hilfekarten referenzieren Inhalte statt sie zu kopieren. Suche erzeugt statischen Index nur aus freigegebenen Daten.

## 15. Qualität und Freigabe [B/E]

Status: Entwurf → recherchiert → fachlich geprüft → didaktisch geprüft → Rechte geprüft → freigegeben. Einzelstatus für Sprache, Übersetzung, Audio, Bild und Datenschutz. Automatische Checks: Schema, IDs, Referenzen, Dubletten, inverse Relationen soweit definiert, fehlende Belege/Lizenzen, verbotene externe URLs/Tracking, Build, Links. Menschliche Prüfung: Bedeutung, Grammatik, fachliche Genauigkeit, didaktische Passung, Einfache Sprache, Diversität, Übersetzung, Aussprache, Rechte. Automatische Tests sind keine wissenschaftliche oder juristische Freigabe. Nur freigegebene Datensätze in öffentliche Builds. Version und Änderungsprotokoll pro Inhalt.

Praxistest ohne Datenerhebung durch die Website: Lehrkraft beobachtet im Unterricht freiwillig, ob Kinder Hilfen finden, verstehen und im Heft anwenden; keine personenbezogenen Protokolle im Projekt. Testfälle: nicht lesendes Kind findet Bild; DaZ-Kind wechselt Erklärungssprache; Kind findet Fuchs trotz Schreibfehler; Kind findet Textbauplan; Navigation zurück; keine Netzwerkübermittlung der Suche; keine persönlichen Daten nach Schließen. Schulische und rechtliche Freigabe separat.

## 16. Forschungs- und Umsetzungsfahrplan

18 Forschungspakete: 01 Beschreiben (begonnen, Vertiefung nötig); 02 Erzählen; 03 Berichten; 04 Informieren; 05 Erklären; 06 Anleiten; 07 Argumentieren; 08 Appellieren; 09 kommunikative Formen; 10 poetisch/kreativ; 11 analysieren/interpretieren; 12 dokumentieren/reflektieren; 13 Wortschatz/Wortnetze; 14 Satzbau/Formulierungen; 15 Grammatik; 16 Rechtschreibung; 17 Laute/Buchstaben/Silben; 18 Lern-/Schreibstrategien. Querschnitt: Curricula, DaZ, Differenzierung, Diversität, Multimedia, Rechte, Datenschutz.

20 Entwicklungsphasen: Grundkonzept; Hauptbereiche; Gestaltungsprinzipien; Wortschatztaxonomie; Genretaxonomie; Textsortentaxonomie; Chunks; Satzanfänge; Schreibtipps; Grammatik; Rechtschreibung; Laute/Silben; Suche; Datenmodell; Wortschatzsammlung; Designsystem; Audio; Prototyp; Praxiserprobung; Veröffentlichung. Datenmodell und kleiner Prototyp dürfen parallel zur Forschung entstehen. Keine Vollständigkeit aller Wörter als Startvoraussetzung.

Nächster konkreter Schritt: Forschungspaket 01 vertiefen, Originalquellen für alle 15 Formen suchen, Belege pro Schritt dokumentieren. Parallel Schema und kleine statische Testseite für Personenbeschreibung, wenige Wortkarten und Satzhilfen erstellen; zunächst nicht öffentlich. Danach weitere Pakete in priorisierten Teilmengen. Lehrkraft entscheidet pädagogische Grundsatzfragen und prüft ausgewählte Beispiele; ChatGPT bereitet Recherche, Entwürfe und Code vor, keine unbeaufsichtigte Hintergrundarbeit.

## 17. Masterprompts (eigene Arbeitsvorlagen)

**Recherche:** „Untersuche [Thema] für die Grundschule. Nutze zuerst relevante Projektliteratur und wissenschaftliche Originalquellen. Gib Autor, Jahr, Titel, genaue Seite/Abschnitt, DOI/URL und tatsächlich eingesehenen Umfang an. Trenne Q, A, E, O. Prüfe widersprechende Befunde. Erfinde keine Fundstellen. Dokumentiere Rechte getrennt.“

**Textsorten:** „Erstelle [Textsorte] nach dem 20-Felder-Standard. Unterscheide Funktion, Muster, Form, Genre und Aufgabe. Begründe jeden Schritt, markiere notwendig/typisch/optional und feste/empfohlene/freie Reihenfolge. Erstelle eigene Modelltexte, Satzhilfen und Textlupe in Einfacher Sprache für vier Niveaus. Alles wird im Heft umgesetzt. Fehlende Belege blockieren Freigabe.“

**Wortschatz:** „Erstelle bedeutungsspezifische Datensätze für [Thema]. Nutze lizenzgeprüfte Quellen, verknüpfe Themen, Wortarten, Merkmale, Relationen, Frames, Chunks, Textfunktionen und Orthografie. Prüfe Flexion, Polysemie, Register, Diversität und Übersetzung. Keine unbelegten Importrechte.“

**Sprachprüfung:** „Prüfe alle Kindertexte auf kurze klare Sätze, konkrete Beispiele, erklärte Fachbegriffe, fachliche Genauigkeit und verständliche Handlungsanweisungen. Auch Stern bleibt verständlich. Keine Verniedlichung. Kennzeichne Unsicherheiten.“

**Code:** „Erstelle statische HTML/CSS/JS-Komponenten aus freigegebenen Daten. Keine Konten, Speicherung, Sammlungen, eigenen Texte, Aufnahmen, Analytics, externen Dienste oder Suchübermittlung. Lokale Suche, barrierearme Navigation, Kartenansichten, Querverweise. Teste Datenschutz und Referenzen. Keine Veröffentlichung ohne Freigabe.“

**Review:** „Prüfe Datensatz gegen Masterplan, Quellenbelege, Rechte, Fachlichkeit, Didaktik, Sprache, Diversität, Audio, Übersetzung und Datenschutz. Gib konkrete Mängel und Korrekturen aus. Markiere offen statt zu raten. Freigabe bleibt redaktionelle Entscheidung.“

## 18. Offene Punkte und Quelleninventar

Priorität hoch: vollständige Originalauswertung Beschreiben; aktuelles hessisches Curriculum; amtliches Rechtschreibregelwerk (Ausgabe prüfen); Hosting/Impressum/Datenschutz; Druckschrift-Süd-Lizenz; Daten- und Medienlizenzen; JSON-Schema und Veröffentlichungssperren. Danach: vollständige Untertaxonomien, Frame-Mapping, Niveaukriterien, Übersetzungssprachen, Audioverfahren, Design, barrierearme Tests. Sprachsuche bleibt optional und gesperrt bis Prüfung. Keine Normkonformität, wissenschaftliche Validierung oder Rechtsfreigabe behaupten.

Projektquellen zur weiteren Sichtung (Dateinamen, keine vollständigen bibliografischen Nachweise):

- Handlungs-und produktionsorientierter Literaturunterricht.pdf
- Muster_Unterrichtsentwurf_Deutsch_10122025 - Kopie (1).pdf
- Modell der individuellen Schreibentwicklung Bereiter.pdf
- leitfaden_deutsch1.pdf; Stolpersteine.pdf; Rechtschreibung.zip (Inhalt noch zu prüfen)
- Grundlagen Fl.  Hayes - Bauermann.pdf
- scheerer-neumann-2022-schreiben-lernen-nach-geh-C3-B6r.pdf
- Hochstadt_Deutschdidaktik_9783838559414.pdf; grundwortschatz.pdf
- Handreichung Basale Kompetenzen Deutsch - Finale Fassung April 2026.pdf
- 9783825386962.pdf; 6008180w.pdf (bibliografische Identität prüfen)
- Gedankenschwarm.pdf; Der rote Faden.pdf; kohl-ins_erzaehlen_kommen.pdf
- 765921_klp_gs_deutsch_material_Fachdidaktische_HinweiseSprechenZuhoeren (1).pdf
- Strukturieren mit Karteikarten.docx; SCHREIBVERHALTEN.docx; ROHTEXTEN_Strategien.docx
- FOUR-for-Learning-Konzept aus früherer Projektarbeit: Original erneut bereitstellen/prüfen, bevor daraus wörtlich zitiert wird.

## 19. Änderungsprotokoll V4.0

Konsolidierung der bisherigen Beschlüsse; persönliche digitale Arbeitsbereiche vollständig entfernt; Einfache Sprache und konkrete Schreibstrukturen verbindlich; Quellen- und Lizenzmanagement verbindlich; Taxonomien und Forschungsstände zusammengeführt; technische Vorschläge als Entwurf markiert. Nicht alle früheren Detailbäume und Originalfundstellen lagen vollständig vor. Diese Datei ersetzt keine Originalquellenprüfung. Kein Repository angelegt, keine Website veröffentlicht. Nächste Revision nach Quellenprüfung und Schemaentwurf.


## 20. Ergänzung Phase 2 (V4.1, Arbeitsstand)

Chunks werden als Querschnitt verankert. Lexikalische Wortverbindungen, variable Satzmuster und Textprozeduren getrennt speichern und nach kommunikativer Funktion verknüpfen. Ein generiertes Satzmuster ist nicht automatisch ein nachgewiesener mentaler Chunk. Vorbild, Variation und Transfer als optionale Hilfen, Umsetzung im Heft. Scaffolding: sprachliche und grafische Hilfen freiwillig anbieten, keine automatische Diagnose. DaZ: Artikel, Kasus, Flexion und Bedeutung in Kontext zeigen; Übersetzungen fachlich prüfen. Quellen: Q006–Q009, B006–B012. Keine Übertragung englischer Häufigkeitsangaben auf Deutsch. Alle konkreten Baupläne bleiben E bis textspezifische Prüfung.

Datenmodell: öffentliche redaktionelle Inhalte mit stabilen IDs, separaten Beleg- und Rechtefeldern; neue Entität chunks.json, Verknüpfungen zu Artikeln und Belegen. Keine Kinderdatensätze. Alle neuen Einträge Entwurf.

Offen: Belke-Original, DaZ-Originalstudien, vollständige Texte Anskeit/Ossner/Augst/Rüßmann, alle weiteren Projektquellen, kindliche Erprobung, Lizenzprüfung und vollständige Schemas.

## 21. Aktualisierung V5.0 – Vorrang vor früheren Entwürfen

[B] Sprachexperten nach dem Gestaltungsprinzip der englischen Expert Cards: sprachliche Handlung, Leitfrage, kumulative Beispiele, Satzbauformel, austauschbare Bausteine, Wirkung, Grammatikverweise, Bild und Audio. Keine Übernahme fremder Bilder. Niveau und Hilfebedarf unabhängig. Sonne: ein präzises Merkmal; Wolke: zwei Eigenschaften; Mond: bisherige Struktur plus Relativsatz; Stern: bisherige Struktur plus gezielte Hervorhebung und Textverknüpfung. Diese konkrete Folge gilt für die Musterkarte Beschreiben, nicht als universelle Grammatikpflicht. Alle Niveaus frei zugänglich. Keine Bewertung oder Speicherung.

[B] Grammatiklexikon: Definition, Erkennung, Form, Funktion, Flexion, Verwendung, Lese- und Schreibwirkung, typische Schwierigkeiten, Beispiele, Verweise, optional Sprachvergleich. Nomen mit Genus, Plural (oder Hinweis auf fehlende/seltene Formen), Bedeutung und Verwendung. Wortgruppen als zentrale Einheit: Kasus, Numerus, Genus, Artikeltyp, Adjektivflexion und Kongruenz. Einfache Erklärung bei anspruchsvollem Inhalt. Fachbegriffe bleiben verfügbar. Keine feste Wortartenfarbe ohne Entscheidung.

[E] Datenmodell des Prototyps: Artikel, Wortdatensätze, Grammatikartikel, Expertenfamilien und vier kumulative Stufen, Textbauplan, Hilfen und Quellen. Stabile IDs, Referenzen statt Duplikate. Prototyp als einzelne HTML-Datei mit eingebetteten Daten, offline lesbar; separate JSON-Datei als redaktionelle Basis. Keine Nutzerkonten, Speicherung oder externen Bibliotheken. Audio erst nach Datenschutzprüfung; Übersetzungen erst nach sprachlicher Prüfung. Standard-Systemschrift bis Schriftlizenz geklärt. Noch keine Veröffentlichung.

[O] Vollständige Quellenprüfung, empirische Erprobung der Progression, sämtliche Themen, Barrierefreiheitstest mit Kindern, Audio, Übersetzungen, Hosting und Rechteprüfung bleiben offen. Frühere Entwürfe und Quellenangaben sind nicht automatisch freigegeben. Keine privaten Unterrichtsentwürfe im öffentlichen Repository.

## Ergänzung 03.1 – Design
Marineblau #10243D, Gold #B58A37, Creme #FAF7F0; vier Werkstattfarben. Originalbilder des Nutzers als eingebettete lokale Bilddaten. Rechte und Markenzeichen vor Veröffentlichung prüfen. Navigation, Wortsuche, Hilfewege und Werkstatt-Einstiege; keine Speicherung. Systemschrift vorläufig.


## 22. V6.0 – Verbindliches Design und technische Entwicklungsgrundlage

### 22.1 Acht bestätigte Designentscheidungen [B]
1. Neutrale Inhaltskacheln; vier Werkstattfarben ausschließlich als semantische Kennzeichnung der Lernzugänge, nicht der Inhaltsbereiche oder Niveaus.
2. FOUR – Soft 3D Discovery: warme, matte, weiche 3D-Illustrationen; kleine Entdeckungswelten auf Übersichtsseiten, ruhige Nachschlageseiten. Creme #FFF8EA, Marineblau #10243D, Gold #D9A638. Action #D52530, Fantasie #F8C322, Übung #589C36, Knobeln #0877BE. Keine Musik, keine dekorativen Soundeffekte, keine automatische Ablenkung.
3. Durchgängig Druckschrift Süd für lateinische Schrift, einschließlich Navigation und Beispielen. Andere Schriftsysteme benötigen passende Ergänzungsschriften. Webfont-Lizenz und Glyphenabdeckung offen; Ersatzschrift im Prototyp ausdrücklich kennzeichnen.
4. Startseite: kleines Markenlogo ohne ®, Suche, vier neutrale Kacheln Wörter finden / Sätze bauen / Texte schreiben / Richtig schreiben; separat Mein Lernen, kompakte Lernzugänge. Navigation, Sprache und Audio jederzeit erreichbar. Große Touchflächen, klare Hierarchie, großzügige Abstände.
5. Originalmaskottchen Four unverändert: kleiner fester Hilfezugang unten rechts, ausgewählte kontextuelle Einsätze, keine automatischen Popups. Vier Hilfewege: Zeig es mir! / Gib mir Ideen! / Hilf mir dabei! / Schau mit mir! Freiwillig, unabhängig vom Niveau; keine gespeicherten Hilfen oder Diagnose.
6. Nachschlageseiten: Was ist das? / Wie geht das? / Wie schreibe ich das? / Worauf achte ich? Aufklappbare Details, fachliche Tiefe bleibt erhalten. Inhalte und Kriterien werden im Heft angewendet, nicht digital gesammelt.
7. Sonne, Wolke, Mond, Stern: gleich große, gleichwertig gestaltete Symbole mit Beschriftung. Kumulative sprachliche Komplexität, jederzeit frei wechselbar, keine Klassenstufen, Sperren, Bewertung oder Speicherung. Alle Hilfen auf allen Niveaus.
8. Vorlesen und Mehrsprachigkeit als Kernfunktionen, nicht Zusatzangebote. Globale Oberflächensprache und einzelne zweisprachige Inhalte; Deutsch jederzeit verfügbar. Wörter, Sätze, Erklärungen, Hilfekarten und ganze Seiten vorlesen; Pause, Wiederholung, Tempo. Keine automatische Wiedergabe. Einzelne Laute und Silben benötigen geprüfte Aussprache. Keine Aufnahme von Kindern.

### 22.2 Vier Lernzugänge [B]
Viele Wege. Gemeinsame Ziele. Rot Actionwerkstatt – Erleben und etwas bewirken; Gelb Fantasiewerkstatt – Erfinden und gestalten; Grün Übungswerkstatt – Üben und festigen; Blau Knobelwerkstatt – Knobeln und verstehen. Gleiche Zielkompetenz und gemeinsame Erfolgskriterien bei unterschiedlichen Zugängen. Methoden sind nicht fest einer Farbe zugeordnet; Theater oder Lapbook können je nach Lernhandlung unterschiedlich eingesetzt werden. Freie Wahl und Kombination; keine Lerntypendiagnose. Methodenrecherche und Erprobung stehen aus.

### 22.3 Spracharchitektur [B/E/O]
43 Zielsprachen bzw. Varianten, orientiert an Migration in Deutschland und Südkorea sowie weltweiter Verbreitung. Auswahl ist ein Planungsziel, keine geprüfte Rangliste oder fertige Übersetzung. Herkunft ist kein Nachweis der Familiensprache. Statistische Originalbelege und schulbezogene Bedarfsdaten erneut prüfen.

Deutsch, Englisch, Koreanisch; Türkisch, Russisch, Polnisch, Ukrainisch, Rumänisch, Albanisch, Italienisch, Französisch, Spanisch, Portugiesisch, Griechisch, Bulgarisch, Bosnisch, Kroatisch, Serbisch; Mandarin, Vietnamesisch, Thai, Japanisch, Usbekisch, Nepalesisch, Filipino, Indonesisch, Khmer, Birmanisch, Mongolisch, Hindi, Bengalisch, Urdu; Arabisch, Persisch, Kurmandschi, Sorani; Swahili, Somali, Amharisch, Tigrinya, Hausa, Tamazight, Yoruba.

[E] Sprachregister mit stabilen Sprach-IDs, Eigennamen, Schreibrichtung, Schrift, Übersetzungsstatus und Audiostatus. Statische Übersetzungsdateien pro Sprache; nur gewählte Sprache laden. Suchbare Liste nach Eigenname und deutschem Namen, keine alleinige Flaggenzuordnung. Fehlende Übersetzungen transparent kennzeichnen und Deutsch anbieten; keine vorgetäuschte Vollständigkeit. Sprachvarianten und Schriftwahl (z.B. Mandarin, Tamazight, Serbisch) fachlich klären. Übersetzungen und Stimmen je Sprache prüfen; lokal verfügbare Stimmen bevorzugen, keine ungeprüfte Übertragung von Kindereingaben an externe Dienste.

### 22.4 Technischer Bauauftrag [E]
Statisches HTML/CSS/JavaScript, GitHub Pages, gemeinsame redaktionelle JSON-Datenbasis mit stabilen IDs, separaten Übersetzungen und Quellen-/Rechte-/Freigabestatus. Wiederverwendbare Komponenten für Header, Suche, Sprachwahl, Audio, Niveau, Artikel, Hilfewege und Werkstätten. Keine Konten, Nutzerprofile, Speicherung, Tracking, externen Laufzeit-Übersetzungsdienste oder persönlichen Arbeitsbereiche. Sprachsuche erst nach gesonderter Prüfung. Suchtexte nur flüchtig verarbeiten. Keine Veröffentlichung privater Unterrichtsentwürfe.

Reihenfolge: (1) Design-Tokens und Sprachregister; (2) bedienbare Startseite und Navigation; (3) Musterseiten Bildwörterbuch, Wortnetze, Sprachexperten, Grammatiklexikon, Textbaupläne, Mein Lernen; (4) Suche, Sprache, Audio, Niveaus und Hilfen integrieren; (5) Illustrationen und Original-Four nach Rechteprüfung; (6) Browser- und reale iPad-Tests, Tastaturbedienung, Kontrast, Schreibrichtung, Audio, Datenschutz; (7) wissenschaftliche Inhaltsvertiefung und Methodenrecherche; (8) Veröffentlichung erst nach Freigabe.

### 22.5 Abnahmekriterien und offene Punkte [O]
Alle Navigationselemente führen zu passenden Inhalten; keine Schein-Schaltflächen. Nicht verfügbare Funktionen eindeutig kennzeichnen. Touchflächen als Entwurfsziel mindestens 48 CSS-Pixel, responsive Darstellung, keine horizontale Überbreite, sichtbarer Tastaturfokus. Keine Farbe als einziges Unterscheidungsmerkmal. Sprachwechsel und Niveauwechsel ohne Speicherung. Vorlesen muss stoppbar sein. Fachliche Inhalte, Übersetzungen, Audio, Rechte und Hosting getrennt prüfen. Noch keine wissenschaftliche, rechtliche oder technische Gesamtfreigabe. Diese Revision dokumentiert Entscheidungen; sie implementiert noch keine Website. Ältere Prototypen bleiben unverändert.
