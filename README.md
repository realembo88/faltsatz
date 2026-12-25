# Faltsatz (Prototyp)

Partyspiel nach dem Faltpapier-Prinzip (Cadavre exquis): Reihum schreibt jeder einen Baustein, ohne den ganzen Text zu sehen. Am Ende wird der Faltsatz aufgedeckt.

- **Ein Handy:** Alle spielen an einem Gerät und reichen es weiter.
- **Online-Raum:** Jeder spielt am eigenen Gerät. Einer erstellt einen Raum, die anderen treten mit dem 4-stelligen Code bei. Kein Konto nötig. Mit „Für jeden einer“ schreiben alle gleichzeitig, und am Ende gibt es so viele Sätze wie Spieler.

## Variante Bluff

Nur im Online-Raum, ab 3 Spielern, Fragen bisher nur auf Deutsch. Alle erfinden eine Antwort auf ein seltenes Wort oder eine kuriose Begebenheit, danach suchen alle die echte Antwort. 3 Punkte für die echte Antwort, 1 Punkt für jeden, der auf den eigenen Bluff hereinfällt.

Die 150 Fragen stehen in `index.html` in der Konstante `BLUFF`: `w` sind Fremdwörter, `g` Geschichten, jeweils `[Frage, echte Antwort, Hintergrund, [andere richtige Formulierungen]]`; `j` sind Ja/Nein-Fragen `[Frage, Ja oder Nein, Erklärung]`, `s` Schätzfragen `[Frage, Zahl, Einheit, Hintergrund]`.

Ja/Nein: 2 Punkte für die richtige Antwort. Schätzen: 2 Punkte für den nächsten Tipp, 4 für einen Volltreffer. Beide Kategorien allein gehen schon zu zweit. Eine Runde hat 3 bis 20 Durchgänge. „Gemischt“ (Standard) nimmt die vier Kategorien reihum. Die Reihenfolge der Antworten ist zufällig. Eigene Antworten lassen sich ändern, bis alle abgegeben haben. Die Auswahl bei der Abstimmung wird extra bestätigt. Wer die echte Antwort sinngemäß selbst schreibt, bekommt 3 Punkte und stimmt nicht mit ab. Was die App nicht erkennt, kann der Gastgeber bei der Auflösung als richtig werten. Auf Wunsch gibt es eine Antwortzeit von 30, 60 oder 90 Sekunden je Phase; danach geht es automatisch weiter.

## Als App installieren

Android (Chrome): Menü, dann „App installieren“ oder „Zum Startbildschirm hinzufügen“. iPhone: Teilen, dann „Zum Home-Bildschirm“. Der lokale Modus startet auch ohne Internet.

## Einrichtung des Online-Raums

1. Bei [Supabase](https://supabase.com) ein kostenloses Projekt anlegen.
2. Im Dashboard den **SQL Editor** öffnen, den Inhalt von `supabase-setup.sql` einfügen und **Run** drücken.
3. Unter **Project Settings → API Keys** die Projekt-URL und den **Publishable Key** (`sb_publishable_…`) kopieren und oben in `index.html` bei `SB_URL` und `SB_KEY` eintragen. Den Secret Key niemals eintragen.
4. Im GitHub-Repository unter **Settings → Pages** als Quelle den Branch `main` und den Ordner `/ (root)` wählen. Nach ein bis zwei Minuten ist das Spiel unter `https://<benutzername>.github.io/faltsatz/` erreichbar.

## Hinweise zum Testbetrieb

- Die Zugriffsregeln erlauben im Test allen mit dem Publishable Key Lesen und Schreiben. Für die echte App werden sie verschärft.
- Kostenlose Supabase-Projekte werden nach einer Woche ohne Aktivität pausiert und lassen sich im Dashboard mit „Resume project“ wieder starten.
