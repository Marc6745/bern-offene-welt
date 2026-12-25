# So kommt «Bern Offene Welt» in den App Store

Das iPhone-Projekt liegt fertig in `ios/`. Es wurde auf einem Linux-Rechner erstellt und **noch nie auf einem Mac kompiliert oder auf einem iPhone getestet**. Rechne damit, dass beim ersten Mal etwas angepasst werden muss.

## Das brauchst du
- **Apple Developer Program**: 99 US-Dollar pro Jahr. Du musst volljährig sein. Bist du jünger, meldet sich ein Elternteil an.
- **Einen Mac mit Xcode 26 oder neuer.** Ohne Mac: siehe unten «Ohne eigenen Mac».
- **Ein iPhone oder iPad** ab iOS 16.4 zum Testen.

## Schritt für Schritt mit Mac
1. Node.js 22 installieren, im Terminal in diesen Ordner gehen und nacheinander ausführen:
   ```bash
   npm install
   ```
   ```bash
   npm run ios
   ```
   ```bash
   npx cap open ios
   ```
2. In Xcode links «App» wählen → **Signing & Capabilities** → dein Team auswählen. Meldet Xcode, die Bundle-ID `ch.bernoffenewelt.game` sei vergeben, nimm eine eigene. Ändere sie auch in `capacitor.config.json`.
3. iPhone anschliessen und auf ▶ drücken. **Spiele mindestens 20 Minuten.** Achte auf Ruckeln, Hitze und Abstürze.
4. Auf [App Store Connect](https://appstoreconnect.apple.com) eine neue App mit derselben Bundle-ID anlegen.
5. In Xcode: **Product → Archive → Distribute App → App Store Connect**.
6. Die App zuerst über **TestFlight** mit Freunden testen, erst danach zur Prüfung einreichen.

## Ohne eigenen Mac
Lege den Ordner in ein GitHub-Repository. Unter **Actions → iOS-App bauen** baut GitHub die App auf einem gemieteten Mac. Zum Hochladen zu TestFlight brauchst du diese vier Secrets im Repository: `ASC_KEY_P8`, `ASC_KEY_ID`, `ASC_ISSUER_ID` (App Store Connect → Benutzer und Zugriff → Integrationen) und `APPLE_TEAM_ID`. Auch dieser Ablauf ist noch nicht ausprobiert.

## Angaben im App Store
| Feld | Vorschlag |
|---|---|
| Name | Bern Offene Welt |
| Untertitel | Die Schweiz frei erkunden |
| Kategorie | Spiele → Action, Abenteuer |
| Suchwörter | bern,schweiz,open world,auto,flugzeug,helikopter,alpen,matterhorn,simulator |
| Datenschutz | «Keine Daten erfasst». Das Spiel sendet nichts, der Spielstand bleibt auf dem Gerät. |
| Preis | Kostenlos |

**Beschreibung:**
> Bern und die ganze Schweiz als offene Welt. Lauf durch die Lauben zum Zytglogge, fahr der Aare entlang, starte in Belp mit dem Flugzeug und flieg am Matterhorn vorbei. Gelände, Strassen und Häuser beruhen auf echten offenen Daten. Zehn Städte und Orte sind im Detail gebaut. Acht Aufträge, freies Fahren und Fliegen, Tag und Nacht, Regen und Schnee. Spielbar ohne Internet.
>
> Kartendaten © OpenStreetMap-Mitwirkende, Overture Maps. Luftbild © swisstopo. Enthält veränderte Copernicus-Sentinel-Daten.

**Altersfreigabe:** Fülle den Fragebogen ehrlich aus: Waffen häufig, realistische Gewalt vorhanden, kein Blut. Das ergibt voraussichtlich 16+ oder höher.

**Du brauchst zusätzlich** eine öffentliche Seite mit Datenschutzerklärung und eine Support-Adresse. Bilder für das iPhone (6,9 Zoll) liegen in `appstore/bilder/`. Für das iPad brauchst du eigene Bilder. Nimm sie auf dem Gerät auf, oder stelle in Xcode auf «nur iPhone».

## Darauf achtet Apple
- **Name:** «GTA» darf nirgends vorkommen, auch nicht in den Suchwörtern. Der Name ist geschützt.
- **Quellenangabe:** Die Angaben unter «Info» und auf der Karte müssen drinbleiben. Das verlangt die Lizenz der Kartendaten.
- **Leistung:** Eine App, die ruckelt oder abstürzt, wird abgelehnt.
- **Wappen und Hoheitszeichen:** Schweizerkreuz und Polizei-Aufschriften sind rechtlich heikel. Kläre das vor einem Verkauf ab.

## Selber weiterbauen
`npm run dist` baut die Web-Fassung nach `dist/`. `src/` ist das Spiel, `tools/` holt und verarbeitet die Kartendaten.
