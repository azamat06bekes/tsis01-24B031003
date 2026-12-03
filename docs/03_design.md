# Software design

## Sitemap and wireframes
- Sitemap: docs/diagrams/sitemap.mmd
- Desktop wireframe: docs/diagrams/wireframe-desktop.svg
- Mobile wireframe: docs/diagrams/wireframe-mobile.svg

## Diagrams (editable Mermaid sources)
- Sequence diagram (language switching): docs/diagrams/sequence-language-switch.mmd
- Component / class diagram: docs/diagrams/component.mmd

## Architecture
A static single-page site served from InfinityFree `htdocs`. Files:
- `index.html` — semantic HTML with eight `<section data-section=...>` blocks. English text is written directly in the HTML as a fallback.
- `js/i18n.js` — the translation dictionary `window.I18N` with kk, ru and en (content kept separate from presentation).
- `js/app.js` — language selection, DOM update, mobile menu.
- `css/style.css` — layout, theme variables (light and dark), responsive rules, reduced-motion handling.
- `assets/` — own photo and own favicon.

**Navigation:** sticky header with anchor links to the eight sections. Below 700 px the links collapse behind a menu button (`data-testid="menu"`); the language buttons stay always visible.

**Language switching:** buttons `data-testid="lang-kk|ru|en"` call `setLang()`, which sets `<html lang>`, replaces every `[data-i18n]` text, alt attributes and aria-labels, updates the title and meta description, and marks the active button with `aria-pressed`. The first language is taken from `?lang=`, then from storage, then from the browser language, then English.

**Storage:** only `localStorage` key `lang` holds the chosen language, wrapped in try/catch so the site still works if storage is blocked (test T-19). No cookies and no server storage.

## Design decisions and trade-offs
| ID | Decision | Alternatives | Trade-off |
| --- | --- | --- | --- |
| D-01 | One single page with anchor navigation | Separate HTML page per section | Simpler to deploy and to switch language without losing position; but one longer page and no separate URLs for sections |
| D-02 | Plain HTML, CSS and vanilla JavaScript | Bootstrap or Tailwind, or a JS framework | No dependencies, no build step, small size and nothing to license or secure; but more hand-written CSS |
| D-03 | Client-side translation dictionary | One static HTML file per language | One source of truth and instant switching; but with JavaScript disabled only the English fallback is visible, and search engines see mostly English |
| D-04 | Content-Security-Policy via meta tag | No CSP | Blocks injected or third-party scripts; but a meta tag cannot set every directive and an overly strict first draft broke the site (see R-04) |

## Reuse and licenses
No third-party code, icons or fonts are bundled. Development-only tools (Playwright, axe-core) are listed in LICENSES.md and are not part of the deployed site.
