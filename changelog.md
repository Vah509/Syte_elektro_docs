# Журнал изменений документации

Новые записи сверху. Формат: `ГГГГ-ММ-ДД: что изменилось (файл)`.

- 2026-12-03: `marketing/gtm-ga4-tags.md` v4.1: сверка с экспортом GTM (версия 5) и данными GA4; найдены ошибочные имена событий двух тегов (`click_cta_header Связаться`, `GA4 — click_cta_hero`), уточнена широта триггера `click_cta_hero`, Viber, переменная Measurement ID, тег ahrefs, реальные данные за ноябрь
- 2026-12-03: сверка документации с кодом (сайт, тестировщик, карточки). Исправлено: `site/architecture.md` (astro.config, `dymovydalennia` 10 фото, `backup-rollback.zip` не удалён, `.astro/` и `.gitkeep`, title >60 у каталога), `site/photos-pipeline.md` (комплект dymovydalennia, результаты проверки фото), `site/tools.md` (переписан: audit-site/psi-report заменены `Test_Elektro`), `testing/testing-site-check.md` (расписание, Telegram без вложений, новые файлы репозитория), `testing/job-format.md` (синонимы режимов, `scheduledOnly`, `pinnedWorks`), `portfolio/*` (ссылки на audit-site заменены режимом `audit`); `START.md` (вопрос про расписание)
- 2026-12-03: перенос документации: `site/` (8 документов + `site-changelog.md`), `portfolio/` (правила, реестр, опыт, образцы), `marketing/gtm-ga4-tags.md`, `testing/` (инструкция и документы тестировщика); добавлен `MIGRATION.md`. Сверено с кодом `elektro`: счётчики обновлены (42 карточки, 331 фото в `src/assets/images/`), реестр пересчитан
- 2026-12-03: добавлены `START.md` (диспетчер из трёх режимов: тест, карточка, сайт) и `WORKFLOW.md`; обновлён `README.md`
- 2026-12-03: повторная проверка автоматики заливки ZIP: работает, ZIP удаляется, коммит создаётся
- 2026-12-02: тест автоматики заливки ZIP, обновлён README.md
- 2026-12-02: создан репозиторий, загружена автоматика (workflow и scripts)
