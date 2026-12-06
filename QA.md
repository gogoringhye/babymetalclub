# QA — Independent Demo

## This revision
- 60 HTML documents generated: 15 base entries, 31 products, 6 categories, 5 collection details, 3 editorial stories. All referenced photo files exist.
- 31 products with positive prices and valid selectable sizes. Demo data, not official specifications.
- Chromium standalone preview, 1440×900, 900×1024 and 390×844: price sorting, required size, quantity changes, subtotal/shipping/total, free-shipping threshold, simulated order, receipt, gallery and horizontal overflow checks PASS.
- Example: ₩49,000 × 1 + ₩3,000 = ₩52,000; × 2 + ₩3,000 = ₩101,000; × 3 + free shipping = ₩147,000. Receipt and cart clearing verified.
- Demo signup/account order history and wishlist PASS. No external HTTP(S) requests observed in the standalone flow. No runtime errors in tested flows.
- Separate entry templates for home, shop, product, category, lookbook, editorial, wishlist: rendered in Chromium with actual shared application code, and generated anchor paths checked against existing local files. Direct top-level navigation was blocked by the browser environment; real cross-document localStorage persistence and transition timing were not end-to-end tested.
- JavaScript syntax checked with node --check. Local image paths checked. No official brand-site links or CDN loaders in live app code.
- Safari/Edge, performance/FPS profiling and actual authentication/payment/shipping are not verified. No real payment functionality is implemented.

Reproduce standalone and document-link checks: `python tests/independent-demo-test.py /path/to/BABYMETALCLUB-Independent-Demo.html` (requires Python Playwright and Chromium). Use local server for complete multi-document manual verification.

## Gyaru revision verification
- Chromium standalone: 14 main route types rendered at 1440 x 900, 900 x 1024 and 390 x 844. No horizontal document overflow, JS runtime errors or external HTTP(S) requests observed. Representative screenshots visually reviewed in reduced-motion mode.
- Following the price typography correction, the existing regression test was rerun: desktop, tablet, mobile price sort, size validation, cart totals, shipping thresholds, checkout receipt, image gallery, account, wishlist and separate entry/link resolution PASS.
- All 60 documents include local gyaru.css; 31 demo product records and asset mappings retained. Actual cross-document storage persistence, Safari/Edge, live payment/authentication and motion frame rate not newly verified. Font substitution varies by platform.
