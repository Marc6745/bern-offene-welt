# TikTok-Video bauen (ca. 60 Sekunden, Englisch, 1080x1920)

1. Einmal pro Arbeitsumgebung: `werkzeug/setup.sh` (Stimme, Spracherkennung, Instrumente, Canvas).
2. Neuen Ordner ausserhalb des Repos anlegen und die Dateien aus `beispiel-okene` oder `beispiel-juliane` als Vorlage kopieren:
   - `script.py`: Text in Zeilen `(Szene, Text, Pause)`. `#tag` markiert das naechste Wort, `Anzeige|gesprochen` trennt Untertitel und Aussprache. Es braucht genau eine Szene `quiet` mit dem Tag `nothing`: dort ist Stille, direkt danach (GO) kommt der Schock- oder Wendemoment.
   - `events.json`: Tags mit Klick (`click`), Glocke (`ding`), Schlag (`hit`). Name = Szene + Tag.
   - `plan.py`: Musik je Abschnitt (Zeit, Akkorde, Ebenen), `ANSTIEG` vor Schockmomenten, `LEISE` fuer Stellen mit viel Laerm.
   - `sfx.py`: Geraeusche (donner(), Wind, Wasser usw.), immer leise genug fuer die Stimme.
   - `mitte.js`: Einstellungen `S(start, uebergang, kulisse, jahr, objekte, overlay)`. Bausteine in `lib.js` und `bausteine.js`. Boden y=0, oben negativ, x von -470 bis 470.
3. `make.sh ton`, dann `make.sh pruefen` (versteht die Spracherkennung jeden Satz?).
4. `make.sh bild a.png ZEITEN...` und das Bild wirklich anschauen: Ueberlappungen, abgeschnittener Text, leere Szenen.
5. `make.sh film NAME`.

Stil: Maennerstimme (Nummer 16, Tempo 1.12), Thriller-Musik, bei jedem neuen Ding ein Klick, starker Einstieg in den ersten 3 Sekunden, am Schluss eine Frage mit zwei Knoepfen.
Regeln: nur wahre Geschichten, Fakten vorher im Web pruefen, keine erfundenen Zahlen oder Zitate. Echte Menschen nur von hinten oder ohne Gesicht. Keine Logos, kein Blut, kein Suizid, nichts Politisches, nichts zu Russland.
Themen: spannende Ueberlebens- und Rettungsgeschichten, einfach erzaehlt. Jedes Thema nur einmal, siehe `../THEMEN.md`.
