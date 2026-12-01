# FOUR – Mein Schreibwortschatz | Entwicklungsstand 04.10
Privates Entwicklungsrepository, keine Veröffentlichung. Fünf Wortentwürfe, keine freigegebenen Wortschatzbilder. GitHub Pages noch nicht aktivieren.

## Einrichtung am iPhone
1. In Safari github.com/new öffnen, anmelden, Repository `four-schreibwortschatz` erstellen, Private wählen. Kein zusätzliches README initialisieren.
2. ZIP in der Dateien-App entpacken. Die enthaltenen Dateien und Ordner gehören direkt in die Repository-Wurzel, nicht in einen zusätzlichen Unterordner. Über Add file / Upload files gesammelt übertragen, soweit Safari die Ordnerstruktur unterstützt. ZIP allein genügt nicht.
3. Unbedingt prüfen: `.github/workflows/check.yml` und `.github/workflows/image-pilot.yml` müssen in GitHub vorhanden sein. Die Dateien-App kann versteckte Ordner ausblenden; falls nötig, Workflows separat über Add file / Create new file mit dem vollständigen Pfad anlegen. Wenn Ordnerupload nicht klappt, nicht flach hochladen; Einrichtung gemeinsam fortsetzen.
4. Actions öffnen, Daten prüfen kontrollieren. Danach Bild-Pilot (nur Entwürfe) auswählen, Run workflow starten. Bei Bedarf Actions für das private Repository aktivieren.
5. Artefakt `four-image-pilot` herunterladen und hier zur Auswertung hochladen. report.json entscheidet über Erfolg; grüner Lauf allein reicht nicht. Keine automatische Bildfreigabe.

## Grenzen
Keine API-Schlüssel für den Pilot nötig. Echte Anbieterzugriffe noch nicht erfolgreich getestet. Keine Kindertexte oder Aufnahmen speichern. Keine öffentliche Freigabe. Druckschrift-Lizenz, lokale Spracheingabe, Bildrechte und Geräte-Praxistests offen.

## Entwicklungsziele
Eine responsive Website für iPhone, Android, iPad, Computer und digitale Tafeln, Hoch- und Querformat, Touch/Maus/Tastatur, optionaler Tafelmodus mit großer Schrift und großen Bedienelementen. Satzforscher und DaZ erst nach Bildpilot: fachlich geprüfte Syntax und Grammatik, eigene Erklärungen für 6–7-Jährige, keine pauschalen Regeln. Diese Ziele sind nicht vollständig implementiert.
