# UNCOMMEN LAMPS.lk

A complete responsive luxury lighting catalogue preview with 100 unique original MakerWorld models and original listing photography. The storefront uses design-led language, rather than advertising the manufacturing method.

## Open the website

Open `dist/index.html` in Safari or Chrome. The full catalogue is embedded so it also works offline without a server. Original photographs are included in `dist/assets/`. Google Fonts is optional; system fonts work when offline.

The storefront includes category browsing (10 exclusive style categories, 10 designs in each), full text search, alphabetical sorting, product details, original designer attribution, MakerWorld source links, saved favourites, a selection drawer and a downloadable inquiry shortlist. Favourites and selections persist only in the visitor's browser. No request is sent, no order is accepted and no payment is taken.

## Expand the catalogue

1. Add a product object to `dist/catalogue.json`. Copy an existing entry's structure. Use a unique real MakerWorld model ID, original source URL, creator name, and a photograph you have permission to publish.
2. Put the image in `dist/assets/` and update the `image` path.
3. Set the `category` field to one of the 10 style categories in `dist/app.js`. The `tags` field retains searchable product-form terms. Keep categories at 10 designs each if you want to preserve the current curated structure.
4. From this directory run `node build.mjs` to refresh the embedded offline data.
5. Update the collection copy if the count changes (currently 100).
6. Review the changes and redeploy the `dist/` folder.

`model-research.json` records source candidates, image provenance and production review notes outside the deployed storefront. All 100 records are candidates, not a manufacturing-approved inventory. Display names are shortened editorial labels; original titles and creators remain in the provenance sections.

## Production checks — Creality Ender 3 V3 SE

Creality lists a 220 × 220 × 250 mm modelling volume. Source: https://wiki.creality.com/products/diy/ender系列/ender-3v3se/多语种说明书/ender-3_v3_se-sm-002_user_manual%EF%BC%88en%EF%BC%89.pdf

No STL geometry was downloaded, measured, sliced or test printed in this build. The collection therefore does NOT certify all 100 models as printable or easy on this machine. For each model:

- Download the original STL/geometry from its linked listing, respecting the designer's license. Do not run Bambu-specific G-code on the Ender.
- Measure each component including brim/support footprint; use the Ender 3 V3 SE printer profile in Cura, Creality Print or OrcaSlicer. An A1 mini profile is a promising size lead, not an Ender certification.
- Confirm wall thickness, unsupported overhangs, supports, colour changes, assembly tolerances and separate base/shade parts. Oversize pendant shades may need a designer-approved smaller version or segmented design. Never scale socket interfaces blindly.
- Prefer compact single-colour low-support lamps with separately assembled parts. Bonsai is a decorative multi-part candidate and may be more involved than a simple ribbed shade.
- Match the precise LED kit/socket to the model. Validate heat, clearance, stability, wiring, strain relief and electrical components on a real assembled prototype. Plastic shades are not heatproof. No incandescent/halogen substitutions. Have mains and pendant assemblies checked/installed by a qualified professional.

Lava Drop and Bonsai were inspected on their original pages; both displayed a Standard Digital File License, not a confirmed commercial authorization. Lava Drop specifies LED Lamp Kit 001 and the original base from https://makerworld.com/en/models/13717. Its page included an A1 mini-compatible profile; Ender verification still remains.

## Before a customer launch

- Confirm commercial permission for each physical product and separate permission to republish each photograph. Do not assume a free download permits sales. Preserve any required attribution.
- Replace preview photos with approved original production photography where appropriate. Do not present a creator's image as a photograph of your own finished stock.
- Prototype, inspect and approve each actual assembly. Fill in accurate dimensions, materials, electrical ratings, finishes and lead times.
- Enter real LKR prices and costs. Add your verified phone/WhatsApp/email, business identity, delivery and returns terms.
- Connect a real order/contact backend and payment provider if wanted. The included selection download is not an operational checkout or an online enquiry form.
- Register and connect your `.lk` domain separately; using the brand name in the site does not register `uncommenlamps.lk`.
- Remove the `noindex,nofollow` tag once the real storefront is ready and public. Add the verified public origin, canonical and sharing image metadata then.

The site is an independent selection and claims no affiliation with IKEA, MakerWorld, Creality or any creator. Original images are preserved with visible marks and without generated substitutes.

## Deployment status

The site project was registered as `appgprj_6afb1818dbcc81919fe405d2ceb85132`. Source synchronization could not reach the hosting Git endpoint because DNS/network access is restricted in this session. No live deployment is claimed. The existing project identity is retained in `.openai/hosting.json` for resuming publication.

## Brand identity and style catalogue

The website header and footer use the new UNCOMMEN lamp/U monogram logo in `dist/assets/uncommen-logo.png`. The original full-resolution logo is included. `CATALOGUE-CATEGORIES.csv` lists every lamp under its exclusive style category.

The 100 previously sourced MakerWorld designs have been editorially reorganized into 10 categories of 10 different models each. No duplicate model is counted in more than one category. Style names are curatorial classifications, not claims made by the original designers. Sci-fi & Futuristic focuses on futuristic sculptural forms rather than licensed film-character merchandise. No new STL compatibility claims or commercial licenses are implied by this change.

## Lamp-type browsing

The storefront now offers a second filter for Table Lamps, Desk Lamps, Floor Lamps, Pendants, Wall Lights, Bedside & Ambient and Lamp Shades. The ten style collections still contain exactly ten distinct models each; a lamp may appear in several relevant type filters. Product details explicitly distinguish standalone assembly concepts from shades requiring a base, cord or fitting.

A new MakerWorld floor-standing candidate, Floor lamp with shelf by Félix (model 909978), replaces Cozy Tripod in the Scandinavian style group. Original source: https://makerworld.com/en/models/909978-floor-lamp-with-shelf . Its photograph is hosted directly by MakerWorld and requires internet. The portable preview contains all other catalogue images and the new logo; offline, this one entry displays a labelled photo fallback. The floor-standing assembly requires separate wood and hardware, and no Ender-fit claim has been made.
