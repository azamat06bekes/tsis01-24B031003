# Agent instructions

## Scope
Maintain a static three-language (kk, ru, en) personal website for Azamat Bekesov, KBTU student. Only facts the student has stated may appear. Do not invent achievements, projects or experience.

## Commands
- Serve locally: `cd src && python3 -m http.server 8000`
- Automated checks: `python3 docs/evidence/run_checks.py`
- Accessibility audit: `python3 docs/evidence/axe_check.py <path to axe.min.js>`
- Release: `git tag v1.0 && git push origin v1.0`; SHA via `git rev-parse v1.0`

## Conventions
- Plain HTML, CSS and vanilla JavaScript; no frameworks or third-party assets.
- All visible text lives in `src/js/i18n.js` with identical keys for kk, ru and en; HTML only carries `data-i18n` keys and an English fallback.
- Required markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section` for intro, education, subjects, activities, projects, plans, contact, privacy.
- Switching language must also set `<html lang>`, the title and the meta description.
- Every image needs alt text in all three languages; no horizontal scroll at 375 px.
- UTF-8 everywhere; no inline styles or inline scripts (the CSP forbids them).
- Meaningful commit messages; keep docs and tests in sync with code.

## Acceptance criteria
- AC-01 … AC-14 in `docs/requirements.csv`; every AC has at least one test in `docs/tests.csv`.
- All checks in `docs/evidence/run_checks.py` pass; axe-core reports no violations.
- Public repository: no secrets or private data (no phone, address, grades, documents).
- All hosting platforms, URLs and assets use HTTPS.
