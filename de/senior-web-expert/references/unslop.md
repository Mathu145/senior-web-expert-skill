# Unslop: Designs, die sich nicht nach Vibecoding anfühlen

> **Quelle und Lizenz:** angepasst nach **unslop** von Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), https://github.com/heydamir/unslop, lizenziert unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de). **Änderungen:** gekürzt, neu formuliert und in den Senior-Web-Expert-Skill eingearbeitet; für die deutsche Fassung übersetzt; das Story-Video-Werkzeug, die Bildreferenzen, der Code für Glyphen-Effekte sowie die vollständigen Anleitungen für Rechts-nach-links-Schriften und CJK wurden weggelassen. Ist der originale unslop-Skill installiert, für einen vollständigen Redesign-Durchlauf diesen bevorzugen. Diese Quellenangabe in jeder Kopie und Bearbeitung beibehalten.

Diese Datei bei jedem UI-Design und jeder UI-Prüfung nutzen, und immer dann, wenn ein Bildschirm nach KI aussieht: violette Verläufe, Leuchteffekte, Verlaufstext, Emoji-Labels, „Neu ✨“-Badges, glänzende Blobs, Grossbuchstaben-Labels mit weiter Laufweite, pulsierende Elemente oder ungleichmässige Abstände.

## Die Grundidee

Vibecodete Oberflächen verteilen Farbe und Effekte über das ganze Gerüst (Hintergründe, Buttons, Rahmen, Labels). Gestaltete Oberflächen halten das Gerüst ruhig und legen den Reichtum in **ein oder zwei Momente mit echtem Inhalt**, an die man sich erinnert: ein sorgfältig gezeichnetes Diagramm, ein gerendertes Objekt aus der Welt des Produkts, eine echte Produktvorschau.

Unslopping behält das Produkt (Funktionen, Inhalte, Reihenfolge der Abschnitte) und macht jede Grösse, Farbe, jedes Wort und jedes Bild bewusst. Ein Bildschirm, der sauber ist, aber zu jedem Produkt gehören könnte, ist noch nicht fertig.

**So sieht gut aus:** ein leuchtendes Element pro Bildschirm; ruhiges Gerüst mit getönten Neutraltönen und einer Akzentfarbe; ein Visual, das sich in einem Satz erklären lässt; Überschriften auf ruhiger, freier Fläche mit einer Haupt- und höchstens einer Nebenaktion; Vorschauen mit plausiblen Daten und Objekte mit echtem Gewicht, Licht und Schatten.

## Ablauf

1. **Den echten Bildschirm ansehen.** Rendern und einen Screenshot machen, um zu beurteilen, was Menschen sehen, nicht nur den Code. Gibt es nur eine Live-URL, die Seite speichern und an einer Kopie arbeiten; gibt es nur einen Screenshot, ihn zuerst als statische HTML-Datei nachbauen.
2. **Audit.** Die Anzeichen unten durchgehen und jedes gefundene in einer Zeile mit Fundort notieren.
3. **Entscheiden, wie viel sich ändert.**
   - *Viel Slop* (viele Anzeichen bei Farbe, Typo, Icons, Texten): alle neun Durchgänge.
   - *Wenig Slop:* nur das Gefundene polieren, bestehende Marke, Palette, Typo und Layout behalten. Grössere Ideen kommen als Vorschläge in den Bericht.
   - *Kein Slop:* das klar sagen, zwei bis drei kleine Verfeinerungen mit genauen Werten vorschlagen und nur umsetzen, wenn der Nutzer zustimmt. Einen guten Bildschirm nie ändern, nur damit er anders ist.
4. **Richtung festlegen und anhalten.** Die fünf Zeilen unten schreiben, Audit und Richtung zeigen und vor dem Bearbeiten auf die Antwort warten, ausser der Nutzer hat schon gesagt, einfach loszulegen.
5. **In neun Durchgängen korrigieren, in dieser Reihenfolge**, jeweils über den ganzen Bildschirm, bevor der nächste beginnt. Abstände zuerst (mit dem richtigen Rhythmus wirkt alles anders), Texte vor Typo und Layout (die Länge der Überschrift bestimmt Grösse und Position), Visuals und Bewegung zuletzt.
6. **Prüfen** mit der Checkliste am Ende, neu rendern, mit der Audit-Liste vergleichen.
7. **Bericht:** die Richtung, ein paar Zeilen pro Durchgang und allfällige Bild-Prompts.

Einen Durchlauf schnell halten: höchstens dreimal zum Prüfen rendern.

## Richtung (fünf Zeilen, aus dem Produkt, nie aus Trends)

- **Produkt:** was es tut und für wen, in einem einfachen Satz.
- **Charakter:** zwei oder drei konkrete Wörter, z. B. „ruhig, genau, ein wenig warm“. Nicht erlaubt: clean, modern, sleek, minimalistisch, premium (sie beschreiben jede Vorlage).
- **Welt:** der Ort oder das Material, zu dem das Produkt gehört (eine Notiz-App zu Papier und Tinte, ein Monitoring-Tool zu Messinstrumenten und Nachtschichten). Sie bestimmt die Tönung der Neutraltöne, den Akzent und das Visual.
- **Momente:** ein oder zwei Stellen, an denen der Bildschirm reiche Farbe und Details bekommt, abgeleitet aus dem, was das Produkt zeigt.
- **Signatur:** ein kleines Detail, das nur dieses Produkt hätte, konsequent eingesetzt (z. B. ein Live-Statuspunkt, Tastenkappen, eine Routenlinie). Eines, nicht fünf.

Eine echte Marke (Logo, Farbe, Schrift, die kein Slop ist) bleibt, und die Richtung wird um sie herum gebaut. Ein Verlauf von Violett zu Blau, Funkeln und Leuchten sind keine Marke, auch nicht im Logo, ausser der Nutzer sagt es.

## Die neun Durchgänge

### 1. Abstände
- Alles auf einem **4-px-Raster** (2 px nur zum Feinjustieren in kleinen Bedienelementen).
- Gleiches gleich gross: eine Zeilenhöhe und ein Abstand pro Liste, ein Innenabstand pro Kartenreihe.
- Abstand zeigt Gruppierung: kleiner innerhalb einer Gruppe, grösser zwischen Gruppen.
- Icons in einer Spalte, Labels auf einer Linie, Zahlen rechtsbündig in einer Spalte.
- Innenabstand nach Dichte: kompakte Panels und Seitenleisten ca. 16, Karten 20–24, Seitenränder 24–32.
- Navigationszeilen 32–36 hoch mit 2–4 Abstand; ein Abschnittslabel sitzt näher an seinen Einträgen (z. B. 24 darüber, 8 darunter).
- Einzelwerte wie `mt-[13px]` durch Stufen der Skala ersetzen.

### 2. Farbe
- **Eine neutrale Farbskala**, leicht in Richtung der Welt getönt; Hintergrund, Flächen, Rahmen und Text kommen alle daraus.
- In Apps und Dashboards bleiben Flächen neutral (man schaut stundenlang darauf); die Welt zeigt sich im Akzent, in Diagrammen und Momenten. Landingpages dürfen Flächen stärker tönen.
- **Drei Textrollen:** primär, sekundär, gedämpft.
- **Eine Akzentfarbe**, sparsam eingesetzt: Hauptaktion, Auswahl oder die eine wichtige Zahl. Eine echte Markenfarbe wird zum Akzent und verlässt die Flächen.
- Text auf dem Akzent erreicht **4,5:1**; sonst den Akzent abdunkeln oder dunklen Text nutzen.
- Semantische Farben tragen nur Bedeutung (Grün gut, Rot Fehler) und sind auf die Palette abgestimmt.
- Entfernen: Verläufe von Farbton zu Farbton, Verlaufstext, farbige Leuchteffekte und Schatten, Farbflecken, Neonrahmen. Rahmen sind Haarlinien mit 6–10 % der Textfarbe. Im Dark Mode entsteht Tiefe durch Flächenstufen und Haarlinien, nicht durch Schatten.

### 3. Icons
- Emojis als Icons oder Dekoration werden zu Linien-Icons aus **einem Set** (dem des Projekts, sonst z. B. Lucide).
- Überall eine Grösse und Strichstärke (16 oder 18 px, Strich 1,5), in der Farbe ihrer Textrolle, nie in eigenen Farben.
- In jeder Zeile gleich breite Icon-Box, fester Abstand von 8–10 zum Label. Icons ohne Mehrwert weglassen; Kategorien, die Farbe brauchen, bekommen einen kleinen Statuspunkt.

### 4. Texte
- Überschriften sagen, was das Produkt für wen tut, sodass sie zu keinem anderen Produkt passen. Nur Fakten nutzen, die schon auf der Seite stehen, nichts erfinden.
- Keine Ausrufezeichen in Oberflächentexten, keine Begrüssungs-Überschriften wie „Willkommen zurück! 👋“; der Titel nennt den Kontext (Seite oder Zeitraum).
- Kurze Labels („Suchen“, nicht „Suche alles Mögliche...“). Veränderungen nennen ihren Vergleich („+12 % ggü. Vormonat“).
- Kein Punkt am Ende von Überschriften, Labels, Buttons und Bildunterschriften; nur Absätze aus mehreren Sätzen behalten ihn.
- Keine Hype-Wörter (revolutionär, nahtlos, magisch, Game-Changer, „supercharge“, „unlock“), kein „KI-gestützt“ überall.
- Unprüfbare Aussagen („Über 10'000 Teams lieben uns“) mit dem Nutzer klären und ruhig und konkret formulieren oder entfernen.
- Beispieldaten sehen echt aus; Badges wie „PRO“, „Neu ✨“ verschwinden, ausser sie sind wirklich nötig, dann als ruhiger Text.

### 5. Typografie
- Schrift nach dem Charakter der Richtung wählen; eine echte Markenschrift behalten. Eine Familie für die Oberfläche plus höchstens eine Partnerschrift (eine Mono für Zahlen und Metadaten oder eine Display-Schrift für grosse Überschriften).
- Wenige Grössen, Gewichte **400 und 500**, höchstens 600 für seltene Betonung. Keine Überschriften mit 700–900, kein Verlaufstext, keine Kursive zur Betonung.
- Hierarchie über Grösse und Farbe, nicht über Gewicht. **Satzschreibung** überall (keine Grossbuchstaben-Labels mit weiter Laufweite).
- Keine negative Laufweite bei kleinem Text; enge Laufweite nur für grosse Display-Schrift.
- Zahlen mit `tabular-nums` und **einem Format** auf dem ganzen Bildschirm.

### 6. Layout
- Abschnitte und ihre Reihenfolge bleiben; Proportionen und Ausrichtung innerhalb dürfen sich ändern.
- Apps behalten echte App-Proportionen: Gerüst über das ganze Fenster, Seitenleiste 240–280, flexibler Inhalt bis ca. 1440–1600. Eine App nie in eine schmale, zentrierte Spalte quetschen.
- Stärkster Landingpage-Hero: ein breites Szenenbild von Rand zu Rand, Motiv auf einer Seite, Überschrift auf dem ruhigen, freien Teil, Produktansicht steigt vom unteren Rand auf. Ohne Szene: asymmetrisch geteilt (Visual mindestens halb so breit) oder Text über einer grossen Produktansicht. Alles gestapelt und zentriert ist der Vorlagen-Standard.
- Lange Überschriften linksbündig. Eine Haupt- und höchstens eine Nebenaktion. Ruhige Navigation: Logo, Links, ein Button; „Anmelden“ als Textlink.
- Den ersten Bildschirm als Ganzes komponieren, ohne leeres Band. Auf Mobilgeräten in Lesereihenfolge stapeln und dichte Vorschauen vereinfachen statt verkleinern (kein Text unter 11 px).

### 7. Details
- **Verschachtelte Radien:** innen = aussen minus Innenabstand, nie unter 4. Bedienelemente 8–10, Karten 12–16, Panels 14–20. Nicht alles ist eine Pille.
- Zähler und Metadaten als ruhiger (oft Mono, gedämpfter) Text; Tastenkürzel als kleine Tastenkappen.
- Diagramme: gedämpftes Raster und Beschriftungen, ein Akzent pro Diagramm auf dem Wichtigen, der Rest in neutralen Stufen. Ein Hauptdiagramm klar am grössten; weitere Daten kleiner und anders in der Art (Liste mit dünnen Balken, kurze Tabelle). Diagrammtyp nach Daten wählen (Verlauf = Linie, Vergleich = Balken, Anteil = ein gestapelter Balken, Ziel = Fortschrittsbalken).
- Kennzahlen-Karten sind Zahlen: Label, grosse Zahl, Veränderung mit Vergleich. Keine Sparklines oder Mini-Balken als Füllung. Kartenbreiten variieren statt identischer Karten in einer Reihe.
- Aktiver Zustand: eine kleine Flächenstufe mit Haarlinien-Highlight, kein Verlauf mit Leuchten. Hover- und Fokus-Zustände innerhalb der Palette, sichtbarer Fokusring.
- Logo: der Produktname in der Hauptschrift plus ein einfaches, flaches Zeichen; keine Verlaufs-Wortmarke, keine Funkel-Kachel.

### 8. Visuals
- Dekorative Füllung entfernen: glänzende Blobs, Kugeln, Nebel, schwebende Würfel, leuchtende Raster, holografische Gehirne, Roboter.
- Ein Landingpage-Hero bekommt ein Visual, das etwas Wahres zeigt: eine Szene aus der Welt des Produkts (mit einem Bildgenerator, nach Rückfrage, da es Geld kosten kann) und/oder eine **im Code gebaute Produktvorschau** mit plausiblen Daten.
- Dashboards und App-Bildschirme brauchen selten generierte Bilder; ihre Momente kommen aus dem Produkt (sorgfältiges Diagramm, echte Inhalte, ein physisches Objekt wie eine Zahlungskarte im Code gebaut).
- Das Motiv zuerst in einem Satz formulieren. Prompt-Rezept: Motiv, Umgebung, Licht und Palette (Hintergrundfarbe der Seite nennen), ein Stil, Komposition mit Platz für Text, Ausschlüsse (kein Text, keine Logos, keine UI, kein Wasserzeichen), Format in doppelter Anzeigegrösse. Keine Prompts für Körnung oder Papierstruktur.
- Ohne Bildgenerator: bauen, was im Code geht, den Prompt in den Bericht schreiben und einen leeren Platzhalter in richtiger Grösse lassen (schlichte Fläche, ohne Text).
- Bilder gehen in die Seite über (passender Hintergrund oder weiche Maske), werden als WebP/AVIF mit echtem Alt-Text und festen Massen exportiert.

### 9. Bewegung
- Entfernen: Endlos-Animationen ohne Grund (`animate-pulse`/`animate-ping` auf Dingen, die nicht live sind, Schimmer, atmendes Leuchten, schwebende Elemente, Parallax).
- Entfernen: `transition-all`, federnde Animationen, `hover:scale` auf Karten.
- Behalten, was erklärt: Hover = schneller Farb- oder Flächenwechsel, Klick = minimales Verkleinern (0,97–0,98), Menüs blenden ein und steigen wenige Pixel auf, geänderte Zahlen zählen hoch.
- Nur Farbe, Hintergrund, Rahmen, Deckkraft und Transform animieren; nie Breite, Höhe, top, left oder grosse Unschärfen.
- **Eine Easing-Kurve** (z. B. `cubic-bezier(0.22, 1, 0.36, 1)`), Dauern: 120–180 ms Feedback, 160–220 ms Menüs, 300–500 ms Einblendungen; höchstens eine kurze Einblendung beim Laden (Einblenden und 6–12 px Aufsteigen, leicht versetzt). `prefers-reduced-motion` respektieren.

## Anzeichen von Slop (Audit-Liste)

| Gruppe | Anzeichen | Korrektur |
|---|---|---|
| Flächen und Farbe | Verläufe Violett zu Blau oder Violett zu Pink, Verlaufstext, farbige Leuchteffekte, Farbflecken, Neonrahmen, Glas-Karten mit farbigem Schatten, fünf fast gleiche Texttöne, alles hervorgehoben | Neutrale Skala, drei Textrollen, ein Akzent, Haarlinien, Tiefe durch Flächenstufen |
| Typografie | Überschriften mit 800–900, Grossbuchstaben-Labels mit Laufweite, zu viele Grössen, gemischte Zahlenformate, negative Laufweite bei kleinem Text, Kursive zur Betonung | Wenige Grössen, 400/500, Satzschreibung, tabellarische Ziffern, ein Format |
| Icons | Emojis als Icons oder Status, Emojis in Pillen, Icons in vielen Grössen und Farben, ✨ für alles mit KI | Ein Linien-Icon-Set, eine Grösse, Farbe der Textrolle, oder gar keins |
| Abstände | Willkürliche Werte, ungleiche Zeilen oder Karten-Innenabstände, Gruppen näher an Nachbarn als an eigenen Einträgen, unausgewogene Abschnittsabstände | 4-px-Skala, eine Höhe und ein Abstand, Gruppierung durch Abstand |
| Texte | Begrüssungs-Überschriften, Ausrufezeichen, Veränderungen ohne Vergleich, wortreiche Platzhalter, Hype-Wörter, Punkte bei Labels, unecht wirkende Daten | Schlicht, konkret, mit Vergleich, plausibel |
| Komponenten | Leuchtende Pillen, Badges überall, alles als Pille, Regenbogen- oder Leucht-Diagramme, Sparklines in jeder Kennzahl, identische Karten nebeneinander, Logo als Verlaufs-Kachel oder glänzende Kugel | Ruhiger Text und Tastenkappen, Radius nach Grösse, ein Akzent pro Diagramm, unterschiedliche Breiten, flaches Logo |
| Landingpages | Pille „✨ Neu: X“, beliebige Überschrift („Beschleunige deinen Workflow mit KI“), schimmernde Überschrift, Blobs hinter dem Hero, alles zentriert, drei oder mehr Buttons, Social Proof ohne Quelle, Parallax, Feature-Karten mit Emoji | Konkrete Überschrift, ein echtes Visual, geteiltes Layout, ein bis zwei Aktionen, geprüfter, ruhiger Nachweis |
| Visuals | Glänzende 3D-Blobs, Nebel, Roboter, leuchtende Gehirne, Text im Bild, Bilder mit harten Kanten in anderem Schwarz, ein Visual in jedem Abschnitt | Das Produkt selbst oder eine konkrete Metapher, weiche Übergänge, ein Visual dort, wo es hilft |
| Bewegung | Pulsierende Elemente, die nicht live sind, `transition-all`, `hover:scale`, federnde Animationen, alles fliegt herein, animierte Layout-Eigenschaften | Zweckmässige Bewegung, eine Kurve, nur Transform und Deckkraft |

**Vorlagen-Look (nach dem Aufräumen):** eine rein graue Seite, Inter, weisser Text und die alte Markenfarbe auf einem Button bei einem Produkt mit warmer Welt; eine Überschrift, die mit anderem Produktnamen auch passen würde; ein leeres oder beliebiges Hero-Visual; jedes Produkt mit gleichem Layout, gleicher Schrift und Palette. Stattdessen entscheidet die Richtung.

## Startwerte (an die Richtung anpassen)

- **Abstandsskala:** 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128. In Bedienelementen 4–12, verwandte Einträge 2–8, zwischen Gruppen 12–24, Abschnitte 32–64 (Landingpage 80–128). Zeilen 32 kompakt, 36 Standard, 40–44 für Touch.
- **Neutrale Skala, dunkel (Graphit):** tiefste Fläche #0f0f10, Seite #141415, Karte #19191b, erhöht #232325, Text #ededed / #a1a1a6 / #85858b, Haarlinie = Text mit 8 %.
- **Neutrale Skala, hell (Graphit):** Seite #fafafa, Karte #ffffff, erhöht #f4f4f5, Text #171717 / #525252 / #737373. Warme Skalen passen zu Papier, Holz, Essen und Handwerk; tintenblaue zu Nacht, Wasser und technischen Produkten. Sättigung sehr niedrig halten.
- **Akzent:** eine echte Markenfarbe, sonst aus der Welt (warm: Bernstein, Koralle; kühl: Kobalt, Petrol; natürlich: Moos, Salbei). Violett-Blau vermeiden, ausser die Marke ist wirklich violett. Wenige Prozent des Bildschirms.
- **Schriftgrössen:** Meta 12, Bildunterschriften 13–14, Fliesstext 14–15, Kennzahlen 28–32 tabellarisch, Seitentitel 28–36, Hero-Überschrift 56–72 Desktop / 36–44 Mobil mit Gewicht 400–500. Laufweite 0 unter 16 px; Display-Schrift ab 40 px bis −0,02 em, ab 56 px bis −0,03 em.
- **Schriftpaare nach Charakter:** präzise/technisch (Geist, Inter, IBM Plex Sans + eine Mono), warm/menschlich (Instrument Sans, DM Sans, Figtree + optional eine Serifenschrift für den Hero), redaktionell (Sans für die Oberfläche + Newsreader, Instrument Serif oder Fraunces für Überschriften), verspielt (Space Grotesk, Bricolage Grotesque + eine Mono für Labels).
- **Radien:** Tastenkappe/Tag 4–6, Zeile/Eingabe/Button 8–10, Karte 12–16, Panel 14–20.
- **Buttons:** Hero 44–48 hoch, Navigation 32–36, seitlicher Innenabstand 16–20.

## Nicht tun

- Das Produkt umbenennen oder verändern, was es ist (Funktionen, Inhalte, Reihenfolge der Abschnitte), ausser es wird verlangt.
- Entfernte Dekoration durch neue ersetzen oder einen Trend gegen einen anderen tauschen (Glas, Körnung, Rauschen, Neon, Bento-Raster).
- Funktionen, Aussagen oder Daten erfinden.
- Für jedes Produkt auf denselben Look zurückfallen: Die Richtung bestimmt Tönung, Schrift und Visual.

## Checkliste

- [ ] Richtung geschrieben, jeder Durchgang folgt ihr
- [ ] Alle Abstände auf der 4-px-Skala; Gleiches gleich gross; Icons, Labels und Zahlen ausgerichtet
- [ ] Eine getönte neutrale Skala, drei Textrollen, ein Akzent mit genug Kontrast
- [ ] Keine Farbtonverläufe, kein Verlaufstext, keine Leuchteffekte, farbigen Schatten oder Farbflecken
- [ ] Keine Emojis in der Oberfläche; ein Icon-Set, eine Grösse und Strichstärke
- [ ] Schrift nach Charakter gewählt, Gewichte 400–600, Satzschreibung, keine Kursive zur Betonung, keine negative Laufweite bei kleinem Text
- [ ] Keine Ausrufezeichen, keine Punkte bei kurzen Texten, keine Begrüssungs-Überschrift, keine ungeprüften Aussagen
- [ ] Zahlen in einem Format mit tabellarischen Ziffern
- [ ] Verschachtelte Radien stimmen; Buttons teilen den Radius der Bedienelemente
- [ ] Hero mit echtem Visual oder Produktvorschau mit mindestens einem Moment, nie Füllung oder beschrifteter Platzhalter
- [ ] Erster Bildschirm als Ganzes komponiert, ohne leeres Band
- [ ] Keine Endlos- oder Feder-Animationen, eine Easing-Kurve, keine animierten Layout-Eigenschaften
- [ ] **Vorlagen-Test:** Würde der Bildschirm mit dem Namen eines anderen Produkts auch passen? Wenn ja, die Richtung in Texten, Visual und Signatur stärker ausarbeiten

---

Angepasst nach unslop von Damir Sokolovsky (@heydamir), https://github.com/heydamir/unslop, CC BY 4.0. Diese Quellenangabe in Kopien und Bearbeitungen beibehalten.
