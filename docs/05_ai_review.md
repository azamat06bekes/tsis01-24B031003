# AI workflow and agentic review

## Context given to the agent
The review was done by the same AI assistant (Claude, Anthropic; model Claude Sonnet 5.5) that built the first version. Context available to it: the assignment slides, the submission guide, docs/requirements.csv (requirements and acceptance criteria), the repository map, the constraints (static hosting, HTTPS only, public repository, three languages) and the full source of `src/`. The agent was asked to check the code against requirements, security, accessibility and maintainability. The student must verify and be able to explain every finding.

## Review findings
| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Add a `<noscript>` notice because language buttons need JavaScript | accepted | Visitors without JavaScript would otherwise see dead buttons and not know why | src/index.html, src/css/style.css, test T-23 |
| R-02 | Add `<meta name="color-scheme" content="light dark">` | accepted | Prevents a white flash before CSS loads in dark mode and matches the theme variables | src/index.html |
| R-03 | Run an automated axe-core audit in both themes, two widths and three languages before launch | accepted | Cheap way to find contrast or labelling issues; result was 0 violations | docs/evidence/axe_check.py, docs/evidence/axe_results.json |
| R-04 | Add a Content-Security-Policy meta tag with `default-src 'none'` | corrected | The suggested policy blocked the site's own scripts, CSS and images (12 of 24 checks failed). Corrected to `default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'` | docs/evidence/csp_experiment.txt, src/index.html, test T-24 |
| R-05 | Add canonical link and Open Graph tags | rejected | The final URL is not fixed yet and the site is a course project; unverified placeholder metadata would add risk and maintenance for no requirement | requirements.csv has no such requirement |
| R-06 | Add a login page to protect the photo and content | rejected | The photo and all content are intentionally public; a login without real access control gets no credit and adds a security burden | docs/01_requirements.md (Exclusions), has_auth=false |

## Verification
Every finding was checked by running the automated checks again after each change (docs/evidence/results.json, 24 of 24 pass) and by comparing the code with the requirements list.
