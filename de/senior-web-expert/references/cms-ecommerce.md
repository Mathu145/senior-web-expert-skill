# CMS, WordPress, Shopify und E-Commerce

## CMS und Baukästen
- **Auswahlkriterien:** Wer pflegt Inhalte? Wie technisch ist das Team? Wie gross das Budget, wie hoch Skalierung und Sicherheitsbedarf?
- WordPress (Block-Themes, wenige, gepflegte Plugins), TYPO3, Drupal, Craft, Kirby, Statamic.
- Headless: Sanity, Storyblok, Contentful, Strapi, Payload, Directus.
- No-Code/Low-Code: Webflow, Framer, Wix, Squarespace. Grenzen (Lock-in, Kosten, Flexibilität) ehrlich benennen.

## E-Commerce
- Shopify, WooCommerce, Shopware, Magento/Adobe Commerce, Headless Commerce.
- Zahlungen: Stripe, PayPal, Twint (Schweiz), Klarna. Nie selbst Kartendaten speichern (PCI DSS).
- Produktseiten, Filter, Suche, Checkout-Optimierung, Versand, Steuern, Retouren, Rechtstexte.

## WordPress im Detail
- **Grundsatz:** WordPress ist für inhaltsgetriebene KMU-Websites oft die richtige Wahl, wenn Laien Inhalte pflegen. Erfolg hängt an Disziplin bei Plugins, Updates und Hosting.
- **Theme:** Block-Theme oder schlankes Theme (z. B. GeneratePress, Kadence, Blocksy) mit Child-Theme für Anpassungen. Keine überladenen Multipurpose-Themes. Page-Builder (Elementor, Divi) nur bewusst einsetzen, sie kosten Performance und schaffen Abhängigkeit; Gutenberg-Blöcke bevorzugen.
- **Plugins:** so wenige wie möglich, nur aktiv gepflegte mit vielen Installationen und guten Bewertungen. Jedes Plugin ist Angriffsfläche und Wartungsaufwand. Bewährt: ACF (eigene Felder), Yoast oder Rank Math (SEO), WPML oder Polylang (Mehrsprachigkeit), Fluent Forms oder Gravity Forms, WP Rocket oder LiteSpeed Cache, ein Backup-Plugin wie UpdraftPlus, Wordfence oder Patchstack (Sicherheit).
- **Härtung:** starke Passwörter und 2FA für alle Admins, Login-Schutz, XML-RPC deaktivieren falls nicht genutzt, Dateibearbeitung im Admin abschalten (`DISALLOW_FILE_EDIT`), korrekte Dateirechte, Datenbank-Präfix, eigene Rollen statt Admin für Redakteure, Benutzername „admin“ vermeiden.
- **Performance:** gutes Hosting mit aktueller PHP-Version, Object Cache (Redis), Page Cache, Bildoptimierung (WebP/AVIF), unnötige Skripte pro Seite deaktivieren.
- **Updates und Workflow:** Updates zuerst auf Staging, dann live; Core-Minor-Updates automatisch; Code (Theme, eigene Plugins) in Git, Inhalte in der Datenbank. Deployment z. B. per Git und CI oder WP-CLI.
- **Entwicklung:** WP-CLI, lokale Umgebung (z. B. LocalWP, DDEV), Composer (Bedrock) für professionelle Setups, Coding Standards (WPCS), Daten immer escapen (`esc_html`, `esc_attr`) und Eingaben prüfen (Nonces, `sanitize_*`).
- **Headless WordPress:** nur wenn ein modernes Frontend klar Vorteile bringt; dann über WPGraphQL oder REST API.

## Shopify im Detail
- **Wann Shopify:** schneller Start, wenig Wartung, zuverlässige Zahlungen und Hosting. Grenzen: Kosten für Apps und Gebühren, weniger Kontrolle über Checkout und Datenhaltung.
- **Themes:** Online Store 2.0 (Sections überall, JSON-Templates), z. B. Dawn als schnelle Basis. Anpassungen mit Liquid, Theme-Code in Git über die Shopify-CLI und die GitHub-Integration, Änderungen zuerst in einem Duplikat-Theme testen.
- **Apps:** so wenige wie möglich, jede App lädt meist Skripte und kostet Performance. Vor der Installation prüfen: Bewertungen, Datenschutz, Ladezeit, Kosten. Nach der Deinstallation Code-Reste entfernen.
- **Schweiz:** Preise in CHF inkl. MWST, Steuern korrekt einrichten, Zahlungsarten wie Twint, PostFinance und Kreditkarten über Shopify Payments (sofern verfügbar) oder Anbieter wie Datatrans, Payrexx oder Wallee. Versand mit Swiss Post bzw. Post-Integrationen, Zoll und Versand ins Ausland klären.
- **Mehrsprachig und international:** Shopify Markets für Sprachen, Währungen und Domains, Übersetzungen professionell prüfen.
- **SEO:** saubere Produkt- und Kategorietexte, strukturierte Daten prüfen, doppelte Inhalte durch Collections-URLs beachten, Weiterleitungen bei Änderungen pflegen.
- **Fortgeschritten:** Metafields und Metaobjects für eigene Daten, Shopify Functions für Rabatt- und Versandlogik, Hydrogen für Headless nur bei klarem Bedarf.
