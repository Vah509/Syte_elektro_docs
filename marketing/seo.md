# SEO — elektroschit.com.ua

Актуально на 2026-12-09. Источники: код `elektro`, записи работы по проекту. Данные Search Console и Ahrefs датированы, перед выводами их нужно обновить у Вахтанга (скриншот или экспорт).

## 1. Правила (действуют всегда)
- **Title:** до 60 символов. Шаблон: `Виготовлення [назва] на замовлення — [ампераж или особенность] | elektroschit.com.ua`. Для карточек можно задать `seoTitle` в frontmatter.
- **Description:** 150–160 символов.
- **H1:** начинается с «Виготовлення» (для ПЛК: «Програмування»). Один H1 на страницу.
- **canonical:** только через `SITE_CANONICAL` из `src/config.ts`, со слешем в конце.
- Все внутренние ссылки и canonical со слешем в конце.
- Язык сайта: украинский; RU-версия под `/ru/` (подробности в `../site/ru-section.md`).
- Целевая аудитория: B2B (промышленность, склады, агро, строительство). Не жилой сектор.

## 2. Что уже реализовано
- Sitemap: собственный `sitemap.xml.ts` с `lastmod` из `lastmod-map.json` (см. `../site/deploy-and-sitemap.md`). `/admin_509` и `/ru/vykonani-roboty/` исключены.
- `robots.txt`: закрыты `/admin_509` и `/ru/vykonani-roboty/`, указан Sitemap.
- Разметка: LocalBusiness, BreadcrumbList, Organization (проверено в Google Rich Results Test без ошибок); FAQPage в `FaqAccordion.astro`.
- Open Graph и Twitter Card в `BaseLayout.astro`. `hreflang` через `page.lang` и `page.altUrl`.
- Контакты и домен только из `config.ts`.
- Скорость: 0 из 68 страниц ниже 90 в PSI mobile (см. `../site/performance.md`).

## 3. Известные замечания (по состоянию на 2026-12-03, сверка с кодом)
| Замечание | Что делать |
|---|---|
| Title каталога `/vykonani-roboty/` 65 символов, RU-заглушки 63 | сократить до ≤60 |
| seoTitle 61 символ у `shkaf-dymovydalennia-7-5kvt-pryamyi-pusk` и `shmu-dymovydalennia-22kvt-plavnyi-pusk` | сократить на 1–2 символа |
| Description короче 150 у 26 из 42 карточек (минимум 121) | довести до 150–160 |
| UA-каталог `/vykonani-roboty/` ссылается hreflang на RU-заглушку, закрытую в robots.txt | решить: убрать hreflang или открыть заглушку |
| Зенитные фонари: все 12 фото одинаковые (заглушка) | заменить реальными фото |
| Ahrefs: предупреждение hreflang для `/vykonani-roboty/` | признано артефактом обхода, правка не нужна |

Перед правкой проверять по коду, актуально ли замечание.

## 4. Индексация и поисковые системы
- Search Console: sitemap отправлен.
- Search Console, данные от 2026-12-11: проиндексировано 64, не проиндексировано 8. Обнаружены, не обходились (4): `hrshch-400a-skladskyi-kompleks`, `hrshch-avr-200a-skladske`, `shafa-keruvannia-ahro-ventyliatory-shakhty`, `shafa-keruvannia-zenitni-lihtari-ovr-pr100` (было 7). Обойдена 30.07, не в индексе (1): `shkpp-pidpir-povitria`. Ещё по одному: 404, robots.txt, переадресация (адреса не проверены). План перелинковки: `../site/backlog.md`.
- Ahrefs используется для аудита (экспорты CSV в UTF-16LE: перед обработкой `iconv -f UTF-16LE -t UTF-8`).

## 5. AI-краулеры (Cloudflare)
- Переключатели AI Crawl Control отключены, все краулеры разрешены.
- **Этап 2 не завершён:** выборочно закрыть обучающие боты (GPTBot, ClaudeBot, Bytespider, CCBot), оставить поисковые и цитирующие (OAI-SearchBot, Claude-SearchBot, PerplexityBot). Настраивается в панели Cloudflare вручную, не в коде.

## 6. Аналитика
Теги и события: `gtm-ga4-tags.md`. Ждёт решения: Google Ads и конверсии (после накопления данных GA4), Microsoft Clarity (`CLARITY_ID` пуст), исключение user-agent `Chrome-Lighthouse` в GTM.

## 7. Как работать над SEO в этом проекте
1. Вахтанг присылает данные (Search Console, Ahrefs, запрос, страницу) или просит аудит.
2. Для структурного аудита: задание `mode: audit` в `Test_Elektro` (см. `../testing/testing-site-check.md`).
3. Claude разбирает находки, предлагает список правок. Обсуждение, затем «делай».
4. Правки страниц: ZIP в `ai-updates/` репозитория `elektro`. Карточки: `../portfolio/`.
5. Результат правок записать в `../site/site-changelog.md`, при изменении правил в этот файл и в `../changelog.md`.

## 8. История SEO-аудита
- Август 2026 (до запуска): аудит выявил пустые теги заголовков в украинской версии, проблемы hreflang и структурированных данных.
- Текущее состояние: структурированные данные проверены в Google Rich Results Test без ошибок; предупреждение Ahrefs по hreflang для `/vykonani-roboty/` признано артефактом обхода; последний структурный аудит `Test_Elektro` (31.10.2026, 68 страниц): 🔴 0, 🟡 2 (кэш), ⚪ 245. Пустые заголовки в нём не отмечены; свежий статус подтверждать режимом `audit`.
- Ранее аудит запускался скриптом `audit-site.mjs`; теперь это режим `audit` в `Test_Elektro`.
- До перехода на Astro сайт работал на WordPress (Rank Math, Polylang): при проблемах с индексацией учитывать возможные старые URL.

## 9. Идеи (не решены, обсуждать с Вахтангом)
- Статьи или блог по запросам заказчиков (выбор ГРЩ, расчёт КРМ, АВР).
- Отдельные страницы под услуги, по которым есть запросы (смотреть Search Console).
- Фото реальных объектов для зенитных фонарей.
