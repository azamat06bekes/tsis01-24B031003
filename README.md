# TSIS #01 personal website

## Student
Azamat Bekesov (Бекесов Азамат), Student ID 24B031003, group: Thursday 16:00–17:00. KBTU, Computer Engineering and Software.

## Links
- Website: https://24b031003.freedev.app (confirm in submission.json)
- Repository: https://github.com/azamat06bekes/tsis01-24B031003
- Release tag: v1.0

## Scope
A static, three-language (Kazakh, Russian, English), responsive personal website built for the Software Engineering course (TSIS #01) with an AI-assisted workflow. Sections: intro, education, subjects, activities, projects, plans, contact, privacy. No login, no forms, no cookies, no analytics.

## How to run
- Open `src/index.html` in a browser, or serve it: `cd src && python3 -m http.server 8000` and open http://localhost:8000
- Deploy: upload the contents of `src/` to InfinityFree `htdocs` (File Manager or FTP) so that `index.html` is directly inside `htdocs`.
- Checks (need Python and `pip install playwright` + `playwright install chromium`): `python3 docs/evidence/run_checks.py`
- Accessibility audit: `npm install axe-core` then `python3 docs/evidence/axe_check.py node_modules/axe-core/axe.min.js`

## Repository map
- `src/` website files (as uploaded to htdocs): `index.html`, `css/style.css`, `js/i18n.js`, `js/app.js`, `assets/`
- `docs/` requirements, privacy, design, testing, AI review, deployment, reflection, checkpoints, `requirements.csv`, `tests.csv`, `diagrams/`, `evidence/`
- `ai/` the AI exchanges (exchange-01 … exchange-07)
- `submission/` the five submission files
- `AGENTS.md`, `LICENSES.md`, `submission.json`

## Vibe-coding tool
Claude (Anthropic, claude.ai chat). No vibe-coding platform project was used for this repository.

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
