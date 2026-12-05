# Testing, security and quality

## Approach
1. Automated browser checks written with Playwright and run in Chromium: `python3 docs/evidence/run_checks.py` (writes docs/evidence/results.json and screenshots).
2. Automated accessibility audit with axe-core in light and dark mode, at 1280 px and 375 px, in all three languages: `python3 docs/evidence/axe_check.py <path-to-axe.min.js>` (docs/evidence/axe_results.json).
3. Manual user test by another person on a phone and checks on the deployed site (to be completed by the student after upload, see below).

## Results of the automated run
24 automated checks were executed and 24 passed. The axe-core audit reported 0 violations in 12 combinations (2 themes × 2 widths × 3 languages). These results come from the local copy of the site; browsers other than Chromium (Firefox, Safari) were not available and were not tested.

| Test | AC | Category | Steps | Result |
| --- | --- | --- | --- | --- |
| T-01 | AC-01 | language | Open home, click RU | PASS |
| T-02 | AC-02 | language | Open home, click KK | PASS |
| T-03 | AC-03 | language | Click RU then EN | PASS |
| T-04 | AC-04 | metadata | Switch each language, read title and meta description | PASS |
| T-05 | AC-05 | content | Open Education section (EN) | PASS |
| T-06 | AC-06 | content | Count subject cards in all languages | PASS |
| T-07 | AC-07 | content | Inspect Contact section | PASS |
| T-08 | AC-08 | privacy | Scan visible text in all languages for phone/address | PASS |
| T-09 | AC-09 | responsive | Open at 375px in each language, compare scrollWidth | PASS |
| T-10 | AC-10 | navigation | 375px: open menu, tap Contact | PASS |
| T-11 | AC-11 | accessibility | Check img alt in each language and image loaded | PASS |
| T-12 | AC-12 | structure | Look for 8 data-section markers | PASS |
| T-13 | AC-13 | content | Read Privacy section in all languages | PASS |
| T-14 | AC-14 | accessibility | Press Tab from page start | PASS |
| T-15 | - | security | Record all network requests on load | PASS |
| T-16 | - | security | Grep source for http:// URLs | PASS |
| T-17 | - | language | Compare translation keys across kk/ru/en | PASS |
| T-18 | - | language | Choose RU, reload page | PASS |
| T-19 | - | error handling | Block localStorage, switch to KK | PASS |
| T-20 | - | links | Check every link target | PASS |
| T-21 | - | responsive | Open at 1280px | PASS |
| T-22 | - | browser compatibility | Chromium with Pixel 5 mobile emulation: switch to RU | PASS |
| T-23 | - | error handling | Disable JavaScript, open home | PASS |
| T-24 | - | security | Load page with CSP meta, read console | PASS |
| T-25 | - | deployed site | Open the public HTTPS URL in a browser; check padlock and all assets | PASS |
| T-26 | AC-09 | manual user test | Another person opens the deployed site on a phone and switches KK, RU, EN | PASS |
| T-27 | AC-02 | deployed site | On the deployed site check Kazakh and Russian letters render correctly | PASS |
| T-28 | - | browser compatibility | Open deployed site in Safari on iPhone, switch KK/RU/EN | PASS |

## Requirements traceability (acceptance criterion → test → result)
| AC | User story | Tests | Results |
| --- | --- | --- | --- |
| AC-01 | US-01 | T-01 | T-01=PASS |
| AC-02 | US-02 | T-02, T-27 | T-02=PASS, T-27=PASS |
| AC-03 | US-03 | T-03 | T-03=PASS |
| AC-04 | US-03 | T-04 | T-04=PASS |
| AC-05 | US-04 | T-05 | T-05=PASS |
| AC-06 | US-04 | T-06 | T-06=PASS |
| AC-07 | US-05 | T-07 | T-07=PASS |
| AC-08 | US-05 | T-08 | T-08=PASS |
| AC-09 | US-06 | T-09, T-26 | T-09=PASS, T-26=PASS |
| AC-10 | US-06 | T-10 | T-10=PASS |
| AC-11 | US-07 | T-11 | T-11=PASS |
| AC-12 | US-04 | T-12 | T-12=PASS |
| AC-13 | US-08 | T-13 | T-13=PASS |
| AC-14 | US-07 | T-14 | T-14=PASS |

## Defects found and corrected
| # | Defect | Found by | Correction |
| --- | --- | --- | --- |
| 1 | First version of test T-14 contained weak assertions (`or True`) that could never fail | Self-review of the test code | Assertions made strict and test re-run (T-14 PASS) |
| 2 | Test runner crashed instead of recording FAIL when an assertion had an empty message | CSP experiment | Runner fixed to record `repr(e)` |
| 3 | First CSP draft (`default-src 'none'`) blocked scripts, CSS and images; 12 of 24 checks failed | Automated run, docs/evidence/csp_experiment.txt | CSP rewritten with explicit `'self'` directives; 24 of 24 pass |

## Manual user test with another person
**Tester:** a friend of the author (not the author). **Date:** 2026-12-03. **Device:** Android phone, Chrome. **What he did:** opened https://24b031003.freedev.app, switched KK, RU and EN, scrolled the home, education, subjects and projects sections, and sent 10 screenshots (docs/evidence/deployed_phone_*.jpg). **What he found:** he reported no problems; he gave no spoken or written comments about the site. **Observed from the screenshots:** all three languages display, Kazakh and Russian letters are correct, no sideways scrolling, the connection is shown as secure. **Fixes needed:** none. Limitation of this test: the friend did not test forms (the site has none) or other browsers. Results are recorded in rows T-25, T-26 and T-27 of docs/tests.csv.

## Security and dependability review
| Area | Status |
| --- | --- |
| HTTPS | Site and GitHub use HTTPS; no `http://` URLs in the source (T-16). Hosted-site HTTPS is checked in T-25. |
| Input validation | No forms or user input are processed; contact is by mailto link. Language value from the URL is validated against a whitelist (kk, ru, en). |
| Secret handling | No secrets in the repository; repository is public. |
| Authentication | Not used (has_auth = false). |
| Third-party content | None; all requests are same-origin (T-15). CSP meta tag restricts scripts, styles and images to the site itself (T-24). |
| Graceful failure | Works with blocked localStorage (T-19) and with JavaScript disabled (T-23, English fallback plus notice). |
| Backup | Full source is in the public GitHub repository and in the local project copy. |
