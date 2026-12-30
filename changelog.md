# Журнал изменений документации

Новые записи сверху. Формат: `ГГГГ-ММ-ДД: что изменилось (файл)`.

- 2026-12-30: IndexNow проверен, статус индексации Google и Bing, запрос 5 карточек, ответы ИИ, идея информационных статей (`marketing/seo.md`, `site/backlog.md`)

- 2026-12-28: первый замер позиций (`marketing/positions/`)

- 2026-12-27: новый порядок деплоя (`site/deploy-and-sitemap.md`, `site/tools.md`, `site/site-changelog.md`, `site/backlog.md`)

- 2026-12-27: итоги аудита после правок сайта (description, hreflang, минификация JS): `marketing/seo.md`, `site/backlog.md`, `site/architecture.md`, `site/layouts-and-components.md`

- 2026-12-26: настроены редирект `www`, Crawler Hints (IndexNow), Bing Webmaster Tools (`marketing/seo.md`, `marketing/plan-2027.md`, `site/backlog.md`)

- 2026-12-26: концепция страниц, покрытие ядра, IndexNow, «Где остановились» (`marketing/plan-2027.md`, `marketing/seo.md`, `site/backlog.md`, `marketing/semantics/`: три новых CSV)

- 2026-12-26: раздел «Где остановились» обновлён для перехода в новый чат (`site/backlog.md`)

- 2026-12-26: elektromontazh.kiev.ua как источник ссылок (`marketing/plan-2027.md`), его выгрузка в `marketing/semantics/exports/`

- 2026-12-26: в ядро добавлены данные пакетной проверки SE Ranking, ещё 39 фраз (`marketing/semantics/yadro-v2.csv`)

- 2026-12-26: формат хранения семантики CSV, Excel не храним (`marketing/semantics/README.md`)

- 2026-12-26: новая папка `marketing/semantics/` (ядро v2 в CSV, выгрузки SE Ranking)
- 2026-12-26: новый `marketing/plan-2027.md` (план и решения, страницы с 15.01.2027); ядро `marketing/semantics/yadro-v2.csv` (SE Ranking, фразы конкурентов); `site/backlog.md`, `START.md`, `README.md`, `marketing/seo.md`: ссылки и текущее состояние

- 2026-12-26: `site/backlog.md`: раздел «Где остановились» для перехода в новый чат

- 2026-12-26: `marketing/seo.md`: добавлен термин ВРП (вводно-распределительная панель); `marketing/old-site-akcent-el.md`: выводы из отчёта Google Ads старого сайта вместо Search Console

- 2026-12-20: новый `marketing/old-site-akcent-el.md` (роль старого сайта akcent-el.com.ua, решение, план до февраля, открытые вопросы); `marketing/seo.md`: раздел 12 дополнен (путь к файлу ядра, выгрузка Search Console старого сайта вместо GA4 по звонкам); `site/backlog.md`: ссылки на ядро и старый сайт, пункт 10 очереди; `START.md` (режим D) и `README.md`: ссылки на новый документ и файл ядра

- 2026-12-19: `marketing/seo.md`: новый раздел 12 (три выгрузки Keyword Planner по направлениям, термины ГРЩ/ВРЩ/ВРУ/ШУЗ, шум в данных, таблица тем против сайта), расшифровка «ШУЗ-1» в разделе 11; `site/backlog.md`: новый раздел «Развитие 2027» (предложение, порядок не утверждён), пункт 9 в очереди работ, пункт 1 очереди разблокирован

- 2026-12-18: `marketing/seo.md`: новый раздел 11 «Подбор ключевых слов» (результаты Keyword Planner от 2026-12-17, выводы, план, как повторить выгрузку); `site/backlog.md`: новый раздел «Очередь работ (на 2026-12-18)», отметка о полученной выгрузке; `site/deploy-and-sitemap.md`: раздел «Слияние ветки в `main` через Pull Request»
- 2026-12-17: перелинковка слита в `main` (Pull Request №2, 05:52 по Братиславе): `site/layouts-and-components.md` (блок «Виконані роботи» в ProductLayout, компоненты `WorksBlock`, `WorksGroups`, раздел «Блоки работ на хабах», бейдж типа в `WorkDescription`), `site/architecture.md` (дерево: компоненты и утилиты `worksSelection.ts`, `serviceLinks.ts`, правило для нового продукта), `site/backlog.md`, `site/site-changelog.md`, `marketing/seo.md` (журнал раздела 10)
- 2026-12-17: перелинковка, версия 3 (правки после проверки на телефоне): `site/backlog.md`, `site/site-changelog.md`, `marketing/seo.md` обновлены (названия работ в группах целиком, без повторов между группами, мельче список на услугах)
- 2026-12-17: `site/backlog.md`: раздел «Перелинковка и АВР» обновлён (версия 2 в ветке: текстовые группы на главной, мелкие превью на услугах, русские версии блоков), новый раздел «Направления развития» (АВР не развиваем, приоритет: противопожарная автоматика и агро, план и список запросов для подбора ключевых слов), запись в «Принятые решения»; `site/site-changelog.md`, `marketing/seo.md` (журнал раздела 10) обновлены
- 2026-12-16: `site/backlog.md`: раздел «Перелинковка и АВР» переписан по факту (код готов в отдельной ветке, что сделано, что нет, процесс слияния); `site/site-changelog.md`, `marketing/seo.md` (журнал раздела 10): записи о ветке с перелинковкой
- 2026-12-16: проставлены фактические даты заливки (сайт и документация залиты 2026-12-16, сверено по `git log`): `marketing/seo.md` (раздел 10, даты замеров 16.01.2027 и 16.02.2027), `site/backlog.md`, `site/site-changelog.md`; `START.md`: правило 7 «два ZIP на каждое изменение»
- 2026-12-16: `marketing/seo.md`: правило-исключение для title страниц услуг, раздел 10 (базовые показы и клики на 2026-12-14, что изменено, как сравнивать); `site/backlog.md`: статус title/description, находки и предложение по перелинковке и АВР (не утверждено); `site/site-changelog.md`: запись о правках title
- 2026-12-14: в план добавлено наполнение подвала (`site/backlog.md`)
- 2026-12-14: в план добавлены title/description для ГРЩ/ВРЩ и ШУЗ и пять тем статей (`site/backlog.md`)
- 2026-12-14: план перелинковки на карточки, два варианта (`site/backlog.md`); статус индексации по Search Console (`marketing/seo.md`)
- 2026-12-09: перенос документации завершён: в `elektro` удалены 12 старых файлов `docs/`, остался указатель `docs/README.md`, корневой `README.md` ведёт сюда (сверено по свежему клону). `Test_Elektro/docs/` оставлен как копия, источник правды здесь. `MIGRATION.md` убран (список в `cleanup-requests/`), ссылки на него исправлены (`README.md`, `START.md`, `WORKFLOW.md`, `marketing/seo.md`); `site/architecture.md`, `site/backlog.md`: актуальный статус `docs/` и `backup-rollback.zip` (удаляется вручную через GitHub, `ai-deletes/` не принимает `ai-updates/`)
- 2026-12-09: `README.md`: четыре режима, добавлены `marketing/seo.md` и `archive/` в содержание
- 2026-12-09: сверка с передачей из проекта карточек: правила, реестр, фото, доставка и образцы уже совпадали с `portfolio/` и `site/`; добавлены `site/project-history.md` (история, стиль работы, закрытые вопросы), `portfolio/card-request-template.md` (что присылать для карточки), `archive/cards-project-handoff-2026-12-09.md` (полный исходный файл без потерь); `START.md`: разделы 7–8 (что менять и с каким подтверждением, стиль работы); `marketing/seo.md`: раздел «История SEO-аудита»
- 2026-12-09: добавлены `marketing/seo.md` (правила, состояние, замечания, процесс) и `site/backlog.md` (возможные работы, принятые решения); `START.md`: работа в одном проекте, текст инструкций проекта, режим D «SEO и анализ сайта»; `MIGRATION.md`: пункты по проектам

- 2026-12-03: `marketing/gtm-ga4-tags.md` v4.1: сверка с экспортом GTM (версия 5) и данными GA4; найдены ошибочные имена событий двух тегов (`click_cta_header Связаться`, `GA4 — click_cta_hero`), уточнена широта триггера `click_cta_hero`, Viber, переменная Measurement ID, тег ahrefs, реальные данные за ноябрь
- 2026-12-03: сверка документации с кодом (сайт, тестировщик, карточки). Исправлено: `site/architecture.md` (astro.config, `dymovydalennia` 10 фото, `backup-rollback.zip` не удалён, `.astro/` и `.gitkeep`, title >60 у каталога), `site/photos-pipeline.md` (комплект dymovydalennia, результаты проверки фото), `site/tools.md` (переписан: audit-site/psi-report заменены `Test_Elektro`), `testing/testing-site-check.md` (расписание, Telegram без вложений, новые файлы репозитория), `testing/job-format.md` (синонимы режимов, `scheduledOnly`, `pinnedWorks`), `portfolio/*` (ссылки на audit-site заменены режимом `audit`); `START.md` (вопрос про расписание)
- 2026-12-03: перенос документации: `site/` (8 документов + `site-changelog.md`), `portfolio/` (правила, реестр, опыт, образцы), `marketing/gtm-ga4-tags.md`, `testing/` (инструкция и документы тестировщика); добавлен `MIGRATION.md`. Сверено с кодом `elektro`: счётчики обновлены (42 карточки, 331 фото в `src/assets/images/`), реестр пересчитан
- 2026-12-03: добавлены `START.md` (диспетчер из трёх режимов: тест, карточка, сайт) и `WORKFLOW.md`; обновлён `README.md`
- 2026-12-03: повторная проверка автоматики заливки ZIP: работает, ZIP удаляется, коммит создаётся
- 2026-12-02: тест автоматики заливки ZIP, обновлён README.md
- 2026-12-02: создан репозиторий, загружена автоматика (workflow и scripts)
