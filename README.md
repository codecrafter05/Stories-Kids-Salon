# Stories Kids Salon - Homepage (demo)

Static bilingual (English / Arabic) homepage. No build step.

## Files
- `index.html` - page structure (English text by default)
- `assets/css/style.css` - all styles; brand colours are CSS variables at the top
- `assets/js/main.js` - English + Arabic text (`translations`), language switch, dropdown, reviews slider, gallery lightbox
- `assets/img/` - logo, character, patterns, icons and salon photos

## Editing text
Every translated element has `data-i18n="key"`. Change the text for that key in both `en` and `ar` in `assets/js/main.js`.

## Open in Arabic directly
`index.html?lang=ar`

## Still to replace
- `[OPENING HOURS]`, `[PHONE]`
- Fresha booking link (`#fresha`) and Google Maps link (`#map`)
- Demo reviews in `assets/js/main.js` -> real Fresha reviews
- More salon photos for the gallery

## GitHub Pages
Push the folder contents to a repo, then Settings > Pages > Deploy from branch `main` / root.
