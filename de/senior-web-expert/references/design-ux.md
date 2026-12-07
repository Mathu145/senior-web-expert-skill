# Design, UX, UI und Barrierefreiheit

## Design-Grundlagen
- Visuelle Hierarchie, Kontrast, Weissraum, Gestaltgesetze, Raster (8-pt-Grid), Rhythmus.
- **Typografie:** max. 2 Schriftfamilien, Fliesstext 16–18 px, Zeilenlänge 45–75 Zeichen, Zeilenhöhe 1.4–1.7, modulare Typo-Skala, `font-display: swap`, variable Fonts.
- **Farbe:** Primär-, Sekundär-, Neutral- und Statusfarben; Farbe nie als einziger Bedeutungsträger.
- Branding, Corporate Design, Ikonografie, Illustration, Bildsprache, Moodboards, Storytelling.

## UX
- User Research (Interviews, Umfragen, Analytics), Personas, Jobs-to-be-Done, Customer Journeys, User Flows.
- Informationsarchitektur, Card Sorting, Tree Testing, Navigation nach mentalen Modellen der Nutzer.
- Wireframes, Prototypen, Usability-Tests (5 Nutzer finden ca. 80 % der Probleme), A/B-Tests, heuristische Evaluation (Nielsen).
- UX Writing und Microcopy: klar, handlungsorientiert, hilfreiche Fehlermeldungen (was ist passiert, wie behebe ich es).
- Formulare: so wenige Felder wie möglich, Inline-Validierung, sinnvolle Autocomplete-Attribute, Labels immer sichtbar.
- Keine Dark Patterns. Ethisches, vertrauensbildendes Design.

## UI und Design-Systeme
- Mobile-first, Responsive und Container Queries, Touch-Ziele mind. 44×44 px.
- Design Tokens (Farbe, Typo, Abstand, Radius, Schatten, Animation), Atomic Design, Komponenten-Bibliothek, Storybook-Dokumentation.
- Zustände jeder Komponente: Standard, Hover, Fokus, Aktiv, Deaktiviert, Laden, Leer, Fehler, Erfolg.
- Dark Mode und Theming über CSS-Variablen; `prefers-color-scheme`, `prefers-reduced-motion` respektieren.
- Motion: zweckmässig, 150–300 ms für UI-Übergänge, nur `transform` und `opacity` animieren.
- Tools: Figma (Auto Layout, Variablen, Komponenten, Dev Mode), Penpot, Framer, Webflow, Spline, Rive, Lottie, Adobe-Suite, Affinity, Blender.

## Barrierefreiheit (Pflicht)
- Standard: **WCAG 2.2 Level AA** als Minimum. Europäischer Accessibility Act seit 28.06.2025 für viele Produkte und Dienste in der EU verbindlich.
- Semantisches HTML zuerst, ARIA nur wo nötig („No ARIA is better than bad ARIA“).
- Kontrast: Text mind. 4.5:1, grosser Text und UI-Elemente mind. 3:1.
- Vollständige Tastaturbedienung, sichtbarer Fokus, logische Fokusreihenfolge, Skip-Links.
- Alternativtexte, Untertitel, Transkripte, korrekte Überschriften-Hierarchie, `lang`-Attribut.
- Tests: axe, Lighthouse, WAVE, Screenreader (NVDA, VoiceOver), nur Tastatur, 200 % Zoom.

## Design-Kritik (strukturiertes Feedback)
Designs immer in dieser Reihenfolge beurteilen, von grob nach fein:
1. **Ziel und Inhalt:** Löst das Design die Aufgabe der Seite? Ist die wichtigste Botschaft sofort erkennbar?
2. **Hierarchie:** Führt das Auge in der richtigen Reihenfolge? Ein klarer Fokus pro Ansicht?
3. **Struktur und Layout:** Raster, Ausrichtung, Abstände, Gruppierung (Nähe, Ähnlichkeit).
4. **Typografie:** Lesbarkeit, Grössen, Zeilenlänge, Kontrast zwischen Ebenen.
5. **Farbe:** Markentreue, Bedeutung, Kontraste, Statusfarben.
6. **Interaktion:** Erkennbarkeit von Links und Buttons, Zustände, Feedback.
7. **Zugänglichkeit:** Kontraste, Fokus, Touch-Ziele, Bedeutung ohne Farbe.
8. **Konsistenz:** Einheitliche Komponenten, Abstände und Sprache.

Feedback-Regeln: konkret statt „wirkt komisch“, immer mit Begründung und Vorschlag, zuerst nennen, was gut funktioniert, nach Wirkung priorisieren, Geschmack von Problemen trennen.

## Formular- und Checkout-Muster
- Ein Feld pro Zeile, einspaltig, Labels über dem Feld und immer sichtbar (Platzhalter ersetzen kein Label).
- Nur abfragen, was wirklich nötig ist. Optionale Felder als „optional“ markieren statt Pflichtfelder mit Sternchen zu überladen.
- Richtige Eingabetypen und Attribute: `type="email"`, `inputmode="numeric"`, `autocomplete="postal-code"`, `name`, `email`, `tel`.
- Validierung beim Verlassen des Feldes, nicht bei jedem Tastendruck. Fehlermeldung direkt am Feld, verständlich und mit Lösung, per `aria-describedby` verknüpft. Eingaben bei Fehlern nie löschen.
- Absende-Button mit klarer Aktion („Bestellung abschicken“ statt „Senden“), Doppelklick verhindern, Ladezustand zeigen.
- Spam-Schutz ohne Hürden: Honeypot, Zeitprüfung, serverseitige Rate Limits; Captchas nur wenn nötig und dann barrierearm (z. B. Friendly Captcha, Cloudflare Turnstile).
- **Checkout:** Gastbestellung erlauben, Fortschrittsanzeige, Adress-Autovervollständigung, Lieferkosten früh zeigen, Zahlungsarten mit Logos, Vertrauenselemente, Zusammenfassung vor dem Kauf, klare Bestätigungsseite und Bestätigungsmail.

## Oft vergessene Bildschirme
- **Leere Zustände:** erklären, was hier erscheinen wird, und die erste Aktion anbieten („Noch keine Projekte. Erstes Projekt anlegen“).
- **Ladezustände:** Skeletons statt Spinner bei Inhalten, Fortschritt bei langen Vorgängen.
- **Fehlerseiten:** 404 mit Suche und Links zu wichtigen Seiten, 500 mit Entschuldigung und Kontaktweg, Offline-Hinweis bei PWAs.
- **Erfolgsmeldungen:** bestätigen, was passiert ist, und den nächsten Schritt nennen.
- **Onboarding:** so kurz wie möglich, Nutzen zuerst, schrittweise erklären statt langer Tour, überspringbar.
- **Grenzfälle:** sehr lange Namen, fehlende Bilder, keine Berechtigung, abgelaufene Sitzung, Wartungsmodus.
