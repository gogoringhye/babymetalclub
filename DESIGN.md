# Design — Independent Demo

The previous Photo Campaign art direction and local user-supplied image library are retained. Main, product, account, collection, bag, checkout, confirmation and navigation preserve their editorial landing-page layouts. This revision focuses on independent navigation and complete demo commerce rather than introducing unrelated graphics or generated photos.

Every product has a unique HTML entry, and category, collection and editorial pages have dedicated entry files. The shared stylesheet and app logic preserve consistency across documents. On the standalone preview, same-document View Transitions remain available; separate pages opt into same-origin cross-document View Transitions where supported. Reduced-motion settings are respected.

The pricing and size choices, availability, shipping thresholds and order information are illustrative. No official brand links or production services are required. All supplied photos remain local.

## Gyaru art direction revision
- 2000s Japanese fashion magazine-inspired treatment using the supplied photographs without recoloring or adding generated images.
- `gyaru.css` is the last stylesheet in all 60 pages. Palette: milk pink #FFF5F8, bubble pink #FFD3E6, hot pink #EE388F, cherry #B4004D, black cherry #25121D. Original crest preserved.
- Home: a magazine masthead outside the photography, heavy italic display type and Rose room editorial link, so no headline obstructs model faces.
- Type stack uses Bookman Old Style / URW Bookman / Georgia for display and Trebuchet MS / Arial for UI, with bold sans-serif pricing. No font files or external dependencies. Glyph appearance depends on the viewer's installed fonts.
- Shop, collection, account, checkout, confirmation, wishlist, film, navigation, footer and overlays use shared tokens with distinct tonal blocks. Original photos, product data and existing demo workflow retained.
