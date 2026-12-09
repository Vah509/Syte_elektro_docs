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
- [x] Проверить `marketing/gtm-ga4-tags.md` по панели GTM: сделано 2026-12-03 (экспорт версии 5, данные GA4). Остался вопрос к владельцу: исправить имена событий в двух тегах (см. сам документ).
- [x] Документ по SEO: `marketing/seo.md` (2026-12-09). Бэклог: `site/backlog.md`.
- [ ] Удалить `MIGRATION.md`.

- [x] Проект карточек: передача сверена 2026-12-09, недостающее добавлено, исходный файл сохранён в `archive/`. Удалять проект можно после 🟢 для этого обновления.

## Расхождения, найденные при переносе
- Документация в `elektro/docs/` (2026-10-28) совпала с кодом по: тегам реестра (10 types, 3 tags, 8 properties), 14 файлам `/ru/`, фото-пайплайну (`Photo.astro`, WebP q78; `process-update.js` пережимает шире 1200 px с качеством 85), VIBER (отдельный номер, намеренно).
- Устарели числа: карточек было 39, стало 42; фото в `src/assets/images/` 331 (в карточках 225 в 42 папках). Исправлено в `site/architecture.md` и `portfolio/tags-registry.md`.
- Файлы в claude.ai Project'е (`context.md` v3 и др.) устарели: фото-пайплайн, `BaseLayout`, `delete.txt`.

## Сверка с кодом 2026-12-03 (результат)
Проверено по клонам `elektro`, `Test_Elektro`, `Syte_elektro_docs`.

**Совпало с кодом без правок:** `site/layouts-and-components.md` (пропсы всех 12 компонентов, меню, футер, Photo, ProductLayout), `site/ru-section.md` (14 файлов, все altUrl взаимны), `site/deploy-and-sitemap.md` (шаги process-update.js, PROTECTED, sitemap, robots), `site/page-creation-guide.md` (число блоков на 16 страницах продуктов), `site/performance.md` (цифры пересчитаны по трём `final`-отчётам 31.10), `portfolio/tags-registry.md` (все ключи и подписи), образцы карточек (значения из реестра).

**Исправлено:** см. запись 2026-12-03 в `changelog.md`.

**Наблюдения по сайту (в документации записаны, код не менялся):**
- title каталога `/vykonani-roboty/` 65 символов, RU-заглушки 63 (>60); у `shkaf-dymovydalennia-7-5kvt-pryamyi-pusk` и `shmu-dymovydalennia-22kvt-plavnyi-pusk` seoTitle 61.
- description у 26 из 42 карточек короче 150 (мин. 121); у 7 новейших карточек в диапазоне 150–160.
- Карточка `shafa-dymovydalennia-1-5kvt`: поля без кавычек и фото без префикса slug (известный нестандарт, ошибок сборки нет).
- `ai-updates/backups/backup-rollback.zip` остался в репозитории.
- UA-каталог `/vykonani-roboty/` ссылается hreflang на RU-заглушку, закрытую в robots.txt.
- Зенитные фонари: все 12 фото — одна и та же заглушка.

**Ещё не проверялось:** разделы `Test_Elektro/docs/how-it-works.md`, `reading-reports.md`, `setup.md` построчно (проверены режимы, значения по умолчанию, расписание, Telegram, пути ZIP).
