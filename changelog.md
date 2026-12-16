# Журнал изменений документации

Новые записи сверху. Формат: `ГГГГ-ММ-ДД: что изменилось (файл)`.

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
