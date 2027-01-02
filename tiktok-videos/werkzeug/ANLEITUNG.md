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

Wunsch von Marc (2.1.2027): Jedes Video bekommt NEUE Musik, immer spannend, aber klar anders als beim letzten Video (andere Tonart, anderes Tempo, andere Instrumente und Melodie). Nicht nur den alten Plan kopieren. Jedes Video soll auch sonst etwas Neues haben. Welche Musik schon benutzt wurde, steht in `../THEMEN.md`.

Neue Musik: im `plan.py` BEAT, AKK, ARP, ARPART, BASSR, MOTIV, DRUM, SOLO, SOLO2, FLAE, ZUPF, ENDE selber setzen und die Ebenen xarp xarp1 xbass xorg xmot xmot2 xflae xzupf xdr1-3 xbraam benutzen (Beispiel: `beispiel-mine/plan.py`).

## Echtes 3D (Beispiel: beispiel-apollo-3d, Wunsch von Marc am 2.1.2027: realistischer, mehr 3D)
Ablauf: `pip install bpy opencv-python-headless` (Blender, rechnet ohne Grafikkarte). Modelle: github.com/nasa/NASA-3D-Resources (frei), Mondfaehre vorher mit `d.mjs` umwandeln. Planetenbilder: three.js, examples/textures/planets. `szene.py` = Licht, Material, Erde, Mond, Raumschiff; `shots.py film NAME,...` rechnet wenige Bilder pro Sekunde (SPP=8 PCT=75, etwa 3 bis 8 s pro Bild); `flow.py` macht daraus fluessige 30 Bilder; `NM=v node film3d.js stills|teil` legt Rauch, Feuer, Titel und Untertitel darueber; danach mit ffmpeg zusammenfuegen und mix.wav dazu. Rechenzeit total etwa 20 Minuten. Pfade /home/claude/v3d anpassen. Menschen sind schwierig, darum Themen mit Maschinen, Meer, Bergen, Weltall waehlen.

Beste Grafik bisher: `beispiel-hudson-3d` (Flugzeug, Stadt, Fluss, Bruecke, Boote, Menschen; `hudson.py film NAME`, neues `flow.py` ohne Geisterkanten, Farbkorrektur, Gischt und Rauch in `film3d.js`). Rechenzeit etwa 45 Minuten. Marc wuenscht seit 2.1.2027 11:55 diese bessere Grafik.

WICHTIG (Marc, 2.1.2027, 12:52): Wieder die normalen, einfach gezeichneten Videos machen, KEIN 3D, ausser er verlangt es. Gilt fuer die Zusatzvideos vom 2.1.2027, NICHT mehr fuer das taegliche Video (siehe naechster Abschnitt).

## Kloetzchen-Stadt «In this town, everybody ...» (Wunsch von Marc, 2.1.2027, 13:18)
Vorlage `beispiel-town`: eigene 3D-Maschine mit eigenen Kloetzchen-Figuren (figur, haus, baum, strasse, akku), schnell gerechnet. Stimme STIMME=14 TEMPO=1.1 (junger Erzaehler, Ich-Form). Aufbau: verrueckte Regel, Ich bin anders, Geheimnis, Wendung, offene Frage. Immer eigene Geschichten und eigene Figuren, keine Roblox-Figuren oder -Logos und keine Folgen anderer Kanaele nachmachen.

## Das taegliche Video ab 3.1.2027 (Wunsch von Marc, 2.1.2027, 14:40)
Nur EIN Video pro Tag, dafuer besonders gut: realistisch und schoen, etwas groessere Geschichte, bessere Stimme. Frueh vorbereiten, um 12:00 Uhr (Zuerich) im Chat schicken.
- Bild: echtes 3D wie `beispiel-hudson-3d` (beste Grafik bisher), jeden Tag nach Moeglichkeit etwas besser: Licht, Material, Nebel, Wasser, Kamerafahrten. `setup.sh` und `pip install bpy opencv-python-headless` zuerst starten, die alten Pfade /home/claude/v3d anpassen. Rechenzeit rund 45 Minuten einplanen, Testbilder vorher klein rechnen und anschauen. Themen mit Maschinen, Meer, Bergen, Flugzeugen, Weltall waehlen (Menschen in 3D sind schwierig, eher klein oder von hinten).
- Geschichte: 75 bis 90 Sekunden statt 50. Mehr Aufbau: starker Einstieg, wer und wo, Problem, es wird schlimmer, Stille, Wendung, Ausgang, eine ueberraschende wahre Tatsache, Frage.
- Stimme: so menschlich wie moeglich, maennlich, etwas schnell. Vor dem Bauen zwei oder drei Stimmen mit dem ersten Satz vergleichen (STIMME, TEMPO, auch neuere Stimmen aus den Releases von sherpa-onnx, falls besser), kurze Saetze und natuerliche Pausen schreiben, pruefen ob alles verstaendlich ist. Keine Stimme einer echten Person nachmachen.
- Musik: wie immer ganz neu und spannend.
- Reicht die Zeit nicht: lieber weniger 3D-Einstellungen mit langsamen Kamerafahrten als schlechte Bilder. Um 12 Uhr muss etwas Fertiges da sein. Klappt 3D gar nicht, das gezeichnete Video schoen machen und ehrlich sagen warum.

Wunsch von Marc (2.1.2027, 14:51): Videos spannender und etwas gefaehrlicher machen. Vorlage `beispiel-lake`: dunkle Stimmung, Kamerawackeln (beben), rotes Alarmlicht (alarm), flackernde Lampen, kurze Saetze, eine Person in Gefahr, schnelle harte Musik. Immer bei der Wahrheit bleiben.

TikTok-Grenze (2.1.2027, 15:01): Nach etwa 15 Posts in 24 Stunden lehnt TikTok weitere Posts ueber Windsor.ai ab (code 40000, «too many posts via OpenAPI in the last 24 hours»). Dann nicht wiederholt versuchen, sondern Marc das Video zum Selber-Hochladen geben oder spaeter posten, wenn er das will.
