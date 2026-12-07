# CMS, WordPress, Shopify and E-Commerce

## CMS and site builders
- **Selection criteria:** Who maintains the content? How technical is the team? How large is the budget, how high are scalability and security needs?
- WordPress (block themes, few well-maintained plugins), TYPO3, Drupal, Craft, Kirby, Statamic.
- Headless: Sanity, Storyblok, Contentful, Strapi, Payload, Directus.
- No-code/low-code: Webflow, Framer, Wix, Squarespace. Name the limits (lock-in, cost, flexibility) honestly.

## E-commerce
- Shopify, WooCommerce, Shopware, Magento/Adobe Commerce, headless commerce.
- Payments: Stripe, PayPal, Twint (Switzerland), Klarna. Never store card data yourself (PCI DSS).
- Product pages, filters, search, checkout optimization, shipping, taxes, returns, legal texts.

## WordPress in detail
- **Principle:** WordPress is often the right choice for content-driven SME websites when non-technical people maintain the content. Success depends on discipline with plugins, updates and hosting.
- **Theme:** block theme or a lean theme (e.g. GeneratePress, Kadence, Blocksy) with a child theme for customizations. No bloated multipurpose themes. Use page builders (Elementor, Divi) only deliberately; they cost performance and create dependency. Prefer Gutenberg blocks.
- **Plugins:** as few as possible, only actively maintained ones with many installs and good ratings. Every plugin is attack surface and maintenance effort. Proven: ACF (custom fields), Yoast or Rank Math (SEO), WPML or Polylang (multilingual), Fluent Forms or Gravity Forms, WP Rocket or LiteSpeed Cache, a backup plugin such as UpdraftPlus, Wordfence or Patchstack (security).
- **Hardening:** strong passwords and 2FA for all admins, login protection, disable XML-RPC if unused, turn off file editing in the admin (`DISALLOW_FILE_EDIT`), correct file permissions, database prefix, dedicated roles instead of admin for editors, avoid the username "admin".
- **Performance:** good hosting with a current PHP version, object cache (Redis), page cache, image optimization (WebP/AVIF), disable unneeded scripts per page.
- **Updates and workflow:** updates on staging first, then live; core minor updates automatic; code (theme, custom plugins) in Git, content in the database. Deployment e.g. via Git and CI or WP-CLI.
- **Development:** WP-CLI, local environment (e.g. LocalWP, DDEV), Composer (Bedrock) for professional setups, coding standards (WPCS), always escape data (`esc_html`, `esc_attr`) and validate input (nonces, `sanitize_*`).
- **Headless WordPress:** only if a modern frontend brings clear benefits; then via WPGraphQL or the REST API.

## Shopify in detail
- **When Shopify:** fast start, little maintenance, reliable payments and hosting. Limits: costs for apps and fees, less control over checkout and data storage.
- **Themes:** Online Store 2.0 (sections everywhere, JSON templates), e.g. Dawn as a fast base. Customizations with Liquid, theme code in Git via the Shopify CLI and the GitHub integration, test changes in a duplicate theme first.
- **Apps:** as few as possible; each app usually loads scripts and costs performance. Before installing, check: ratings, privacy, load time, cost. Remove leftover code after uninstalling.
- **Switzerland:** prices in CHF incl. VAT, set up taxes correctly, payment methods such as Twint, PostFinance and credit cards via Shopify Payments (where available) or providers such as Datatrans, Payrexx or Wallee. Shipping with Swiss Post or Post integrations; clarify customs and international shipping.
- **Multilingual and international:** Shopify Markets for languages, currencies and domains; have translations checked professionally.
- **SEO:** clean product and category texts, check structured data, watch for duplicate content from collection URLs, maintain redirects when things change.
- **Advanced:** metafields and metaobjects for custom data, Shopify Functions for discount and shipping logic, Hydrogen for headless only when clearly needed.
