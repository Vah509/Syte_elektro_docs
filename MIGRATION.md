# MIGRATION — перенос документации в этот репозиторий

Статус на 2026-12-03. После завершения всех пунктов файл удалить (список в `cleanup-requests/`).

## Что перенесено
| Раздел | Источник | Статус |
|---|---|---|
| `START.md`, `WORKFLOW.md`, `README.md`, `changelog.md` | написаны заново | готово |
| `site/` (8 документов + `site-changelog.md`) | `elektro/docs/site/` и `changelog.md`, ревизия 2026-10-28, сверено с кодом | перенесено 2026-12-03; счётчики карточек и фото обновлены по коду |
| `portfolio/` | `elektro/docs/portfolio/` и пакет проекта карточек (2026-12-03) | перенесено; счётчики реестра пересчитаны (42 карточки) |
| `marketing/gtm-ga4-tags.md` | `elektro/docs/marketing/` | перенесено без изменений по содержанию |
| `testing/` | проектная инструкция `testing-site-check.md` + `Test_Elektro/docs/` | перенесено |
| шаблон первого сообщения для страницы | `page-template.md` | заменён разделом E в `site/page-creation-guide.md`, отдельного файла нет |

## Что осталось сделать
- [ ] Заменить `docs/` в репозитории `elektro` на один файл-указатель на этот репозиторий (`ai-deletes/` разрешает `docs/`).
- [ ] Заменить `Test_Elektro/docs/` на указатель (или оставить как есть и считать копией).
- [ ] Убрать устаревшие файлы из claude.ai Project'ов (`context.md` v3, `layouts.md`, `docs-pointer.md`, `page-template.md`, `sitemap-process-description.md`, `deploy-and-sitemap-v2.md`, `testing-site-check.md`), оставить только указание: клонировать этот репозиторий и прочитать `START.md`.
- [ ] Проверить `marketing/gtm-ga4-tags.md` по панели GTM (код проверить нельзя: GTM-панель не в репозитории).
- [ ] Добавить в `site/` или `marketing/` документ по SEO, если нужен отдельный.
- [ ] Удалить `MIGRATION.md`.

## Расхождения, найденные при переносе
- Документация в `elektro/docs/` (2026-10-28) совпала с кодом по: тегам реестра (10 types, 3 tags, 8 properties), 14 файлам `/ru/`, фото-пайплайну (`Photo.astro`, WebP q78; `process-update.js` пережимает шире 1200 px с качеством 85), VIBER (отдельный номер, намеренно).
- Устарели числа: карточек было 39, стало 42; фото в `src/assets/images/` 331 (в карточках 225 в 42 папках). Исправлено в `site/architecture.md` и `portfolio/tags-registry.md`.
- Файлы в claude.ai Project'е (`context.md` v3 и др.) устарели: фото-пайплайн, `BaseLayout`, `delete.txt`.
