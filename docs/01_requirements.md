# Requirements baseline

## Target audience
Lecturers and course assessors, classmates, and possible employers or internship hosts who want a quick, honest overview of Azamat Bekesov as a KBTU student. Visitors may read Kazakh, Russian or English and often use a phone.

## User goals
- Learn who the student is, what he studies and which courses he has completed.
- Read the page in the language they prefer.
- Find a safe way to contact the student.
- Trust that the page shows only verified information and collects no data.

## Scope
A static, single-page, three-language personal website (kk / ru / en) with the sections intro, education, subjects, activities, projects, plans, contact and privacy. Hosted on InfinityFree under a free subdomain over HTTPS. Source in a public GitHub repository.

## Constraints
- Free hosting and free subdomain only; nothing may be purchased.
- Static hosting: HTML, CSS and JavaScript only; no database and no server-side code.
- Deadline 6 December 2026 23:59 (UTC+5); one student, individual work.
- Public repository: no secrets and no private data.
- The student could not document his school awards, so no achievements are published.

## Risks
| Risk | Mitigation |
| --- | --- |
| Oversharing personal data | Content classification in docs/02_content_privacy.md; photo EXIF removed |
| Machine-translated text is wrong or awkward | Translations reviewed by the student (native Kazakh and Russian speaker) before launch |
| Free host downtime or certificate delay | Source also in GitHub; hosting limitations recorded in docs/06_deployment.md |
| AI-generated claims that are not true | Every fact comes from the student's own message; no achievements invented |
| Very short time before the deadline | Small scope, no frameworks, automated checks |

## Exclusions
Login or authentication, contact form, blog, database, analytics, cookies, any private photo or document, grades and GPA values.

## Requirements list
| ID | Type | Parent | Text | Priority | Iter. |
| --- | --- | --- | --- | --- | --- |
| FR-01 | FR |  | Visitor can switch language (Kazakh, Russian, English) on every main page | high | 1 |
| FR-02 | FR |  | Home section shows name, role, photo and a short introduction | high | 1 |
| FR-03 | FR |  | Education section shows KBTU, major, enrolment year and previous school | high | 1 |
| FR-04 | FR |  | Completed subjects section lists six KBTU courses with short descriptions | high | 1 |
| FR-05 | FR |  | Hobbies and activities section lists chess and table tennis | medium | 1 |
| FR-06 | FR |  | Projects section shows this website and the planned learning app, with safe links only | medium | 2 |
| FR-07 | FR |  | Future plans section describes graduating with a strong GPA and building an educational app | medium | 1 |
| FR-08 | FR |  | Contact section offers email and GitHub and does not expose phone or address | high | 1 |
| FR-09 | FR |  | Privacy statement is available in all three languages | high | 2 |
| FR-10 | FR |  | Page title, meta description and html lang change together with the selected language | medium | 2 |
| NFR-01 | NFR |  | Responsive: no horizontal scrolling at 375 px width or on desktop | high | 1 |
| NFR-02 | NFR |  | Usability: sticky navigation with anchors; collapsible menu on mobile | medium | 1 |
| NFR-03 | NFR |  | Accessibility: alt text, keyboard access, skip link, WCAG AA contrast, reduced-motion support | high | 2 |
| NFR-04 | NFR |  | Privacy: no phone, address, grades, documents or private identifiers; photo metadata removed | high | 2 |
| NFR-05 | NFR |  | Security: HTTPS only, no third-party assets, Content-Security-Policy, no secrets in repository | high | 2 |
| NFR-06 | NFR |  | Performance: no external requests; whole site under 500 KB | medium | 1 |
| NFR-07 | NFR |  | Maintainability: content separated from presentation, README and AGENTS.md, no framework dependencies | medium | 1 |
| US-01 | US | FR-01 | As a Russian-speaking visitor I want to read the site in Russian so that I understand everything | high | 1 |
| US-02 | US | FR-01 | As a Kazakh-speaking visitor I want to read the site in Kazakh so that I can use my native language | high | 1 |
| US-03 | US | FR-10 | As an English-speaking visitor I want to switch to English and see a matching page title so that I can share the page with international contacts | high | 2 |
| US-04 | US | FR-03 | As a recruiter or lecturer I want to see education and subjects clearly so that I can understand the student's background | high | 1 |
| US-05 | US | FR-08 | As a visitor I want to contact the student without seeing private data so that both sides stay safe | high | 1 |
| US-06 | US | NFR-01 | As a mobile visitor I want a layout that fits a small screen so that I never scroll sideways | high | 1 |
| US-07 | US | NFR-03 | As a keyboard or screen-reader user I want skip links, alt text and reachable controls so that I can use the site | high | 2 |
| US-08 | US | FR-09 | As a visitor I want a clear privacy statement so that I know what the site collects | medium | 2 |
| AC-01 | AC | US-01 | Given the home page, When I select RU, Then html lang is ru and all headings and text are Russian | high | 1 |
| AC-02 | AC | US-02 | Given the home page, When I select KK, Then html lang is kk and the text is Kazakh including letters ә ғ қ ң ө ү | high | 1 |
| AC-03 | AC | US-03 | Given any language, When I select EN, Then html lang is en and the text is English | high | 2 |
| AC-04 | AC | US-03 | Given the home page, When I switch language, Then the page title and meta description change to that language | medium | 2 |
| AC-05 | AC | US-04 | Given the Education section, When I read it, Then KBTU, the major, the school and 2024 are shown | high | 1 |
| AC-06 | AC | US-04 | Given the Subjects section, When I switch language, Then six translated course cards are shown | high | 1 |
| AC-07 | AC | US-05 | Given the Contact section, When I inspect it, Then there is a mailto link and an HTTPS GitHub link | high | 1 |
| AC-08 | AC | US-05 | Given any language, When I read all visible text, Then no phone number or home address appears | high | 2 |
| AC-09 | AC | US-06 | Given a 375 px wide screen, When I open the page in any language, Then there is no horizontal scrolling | high | 1 |
| AC-10 | AC | US-06 | Given a 375 px wide screen, When I open the menu and tap a link, Then the page scrolls to that section and the menu closes | medium | 1 |
| AC-11 | AC | US-07 | Given any language, When I inspect images, Then every image has non-empty alt text in that language | high | 2 |
| AC-12 | AC | US-04 | Given the page, When it loads, Then the eight content blocks intro, education, subjects, activities, projects, plans, contact, privacy are present | medium | 1 |
| AC-13 | AC | US-08 | Given any language, When I open the Privacy section, Then a statement in that language is shown | medium | 2 |
| AC-14 | AC | US-07 | Given keyboard-only use, When I press Tab from the page start, Then the skip link is focused first and the language buttons are reachable | high | 2 |

## Backlog and iterations
Priority order of the backlog: FR-01, FR-02, FR-03, FR-08, NFR-01 (must have) → FR-04, FR-05, FR-07, NFR-02, NFR-06, NFR-07 → FR-06, FR-09, FR-10, NFR-03, NFR-04, NFR-05 (hardening).

**Iteration 1 (core build).** Language switching, all content sections, responsive layout, maintainable structure. Result: first usable version (docs/evidence/first_output_src.zip).

**Iteration 2 (quality and hardening).** Privacy statement, metadata per language, accessibility, security. What changed in this iteration: a `<noscript>` notice (R-01), `color-scheme` meta (R-02), a Content-Security-Policy after a first draft broke the site (R-04), an automated accessibility audit (R-03) and extra tests T-14, T-23 and T-24.

Teacher feedback after each supervision checkpoint is recorded separately in docs/08_checkpoints.md.
