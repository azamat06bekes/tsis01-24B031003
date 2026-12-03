---
id: 1
date: 2026-12-03
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: planning
---
## Prompt summary
Student asks the assistant to help finish TSIS #01 quickly and to say what he must do himself.

## Exact prompt
```text
[Attached: Lesson_14_-_Software_Engineering_-_TSIS_01__1_.pdf, tsis01-template.zip, TSIS__01_Submission_Guide.pdf, screenshot of the assignment page (Снимок_экрана_2026-12-02_170419.png)]

мне надо быстро и четко сдать эту работу и дедлайн час, давай у тебя 55 минут есть и что от меня требуется? у меня ещё и есть ассаймент поэтому я не успею сделать то вещи которые ты сам модешь сделать ща меня 

понял?
помоги сделай ради меня и просто скади пошагово что мне сделать и тебе там если надо скрины отправлю и тд
```

## Complete response
```text
[The agent first inspected tsis01-template.zip with a shell command (unzip + list files); then replied:]

Понял. Сначала посмотрю шаблон, чтобы понять, что уже готово.

[tool call: unzip and list template files]

Я всё посмотрел. Скажу прямо, что могу взять на себя, а что нет.

## Что я сделаю сам
Я сделаю **полный репозиторий**, готовый к заливке:
- сайт на kk/ru/en с нужными `data-testid`, `data-section` и `<html lang>`, адаптивный, с alt-текстами;
- `README`, `AGENTS`, `LICENSES`, `submission.json`;
- все файлы в `docs/`, `requirements.csv` (8 FR, 6 NFR, 6 US и AC), диаграммы Mermaid, sitemap и wireframes;
- черновики `ai/exchange-01…06`, `01_Report.pdf`, `03_AI_Evidence.pdf`, `04_Demo.txt`, `05_presentation.pptx`.

## Что я не могу и не буду делать
- **Выдумывать тесты, ручное тестирование с другим человеком и чекпоинты с преподавателем.** В гайде прямо сказано: «Report only real tests, real AI exchanges and real checkpoints. If something did not happen, say so», это нарушение целостности работы. Я заполню всё, что можно, и пометю места, где нужны ваши реальные результаты. Тесты запускаются быстро, вам останется только отметить PASS/FAIL.
- **Выдумывать факты о вас** (школа, достижения, предметы). Мне нужны ваши данные.
- **Залить на InfinityFree и GitHub, поставить тег `v1.0`, заполнить MS Forms.** Эти шаги делаете вы. Я напишу точные команды и клики.

## Что мне нужно от вас прямо сейчас (одним сообщением)
1. Student ID, ФИО, группа
2. Специальность в KBTU, прошлая школа, год поступления
3. 5–8 пройденных предметов (названия) и 2–3 интереса или хобби
4. Достижения и внеучебка (только то, что реально было), планы на будущее
5. Ссылки, которые безопасно публиковать (GitHub, LinkedIn), и email для контакта
6. Есть ли уже InfinityFree-аккаунт и поддомен? Какой URL (например `12345.freedev.app`)? Какую vibe-платформу использовали (Bolt, Lovable и т.д.) и дату?
7. Есть ли фото, которое хотите разместить? Если нет, поставлю нейтральный аватар из инициалов.

Если какого-то пункта нет, напишите «нет», и я использую безопасный вариант.

## Ваш план по времени
| Минуты | Что делаете |
|---|---|
| 0–5 | Отправляете мне данные выше |
| 5–25 | Я собираю zip, вы в это время создаёте аккаунт на InfinityFree и GitHub-репозиторий `tsis01-<StudentID>` из шаблона |
| 25–40 | Заливаете `src/` через File Manager в `htdocs`, открываете сайт по HTTPS, пробегаете по 3 языкам на телефоне, просите друга проверить |
| 40–50 | Отмечаете PASS/FAIL в `tests.csv`, делаете `git tag v1.0` и `git push origin v1.0` |
| 50–55 | Заполняете MS Forms и прикладываете `submission.json` |

Начинайте с создания GitHub-репозитория и аккаунта InfinityFree, пока я жду ваши данные.
```

## Output used
The division of work (what the assistant prepares and what the student must do), the time plan and the rule that tests and checkpoints must be real.

## Problems found
The assistant's answer mentioned 'items 6 and 7' as tasks for the student only; the student still had to supply real personal data.

## Changes made
Student decided to send his data by voice message and to create the GitHub repository and InfinityFree account himself.

## Verification sources
Assignment slides, TSIS #01 Submission Guide (integrity rules), tsis01-template.zip structure.
