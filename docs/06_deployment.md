# Deployment and launch

## Hosting platforms (all must use HTTPS)
- Hosting: InfinityFree, free plan, free subdomain on freedev.app (HTTPS)
- Source: GitHub public repository https://github.com/azamat06bekes/tsis01-24B031003 (HTTPS)
- No domain or hosting was purchased.

## Public URL
https://24b031003.freedev.app

## Release tag
v1.0. The final commit SHA is the output of `git rev-parse v1.0` and is entered in the submission form (a commit cannot contain its own SHA).

## Launch date
2026-12-03 (site uploaded to InfinityFree htdocs through the File Manager, Zip & Extract).

## Screenshots
Local screenshots already stored: docs/evidence/t01_ru_desktop.png, t02_kk_desktop.png, t03_en_desktop.png, t09_*_mobile375.png, t21_en_desktop_full.png, t22_pixel5_ru.png.
Hosted-site screenshots: docs/evidence/deployed_desktop_ru.png (desktop, RU) and docs/evidence/deployed_phone_*.jpg (phone, taken by another person: KK, RU and EN home pages, KK and RU education, KK and RU subjects, KK and RU projects, and the HTTPS padlock). 
Desktop screenshots now cover all three languages: docs/evidence/deployed_desktop_kk_1-4.png (KK), deployed_desktop_en_1-4.png (EN), plus the existing RU. Safari (iPhone) checked separately in T-28.

## Checks on hosted site
T-25 PASS (HTTPS, secure connection shown on the phone). T-26 PASS (a friend opened the site on his phone and switched all three languages; he sent screenshots and gave no other comments). T-27 PASS (Kazakh and Russian letters display correctly). Navigation was checked on desktop only by the author; mobile layout was seen in the friend's screenshots (no sideways scrolling visible). Not tested on hosted site: Firefox. Safari (iPhone) checked in T-28 (PASS, no layout issues, no "Not Secure" warning).

## Hosting limitations
InfinityFree free hosting can show short outages and its own status notices; the site is static, so nothing on the page depends on a server. The free certificate can take some minutes to become active after the account is created.
