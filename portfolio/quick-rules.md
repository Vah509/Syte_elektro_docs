# Карточки портфолио: короткая памятка (жёсткие правила)
Сайт: **elektroschit.com.ua** (боевой). Рабочий адрес сборки: elektro-4a1.pages.dev. Astro, репозиторий Vah509/elektro. Общение: русский. Тексты карточек: украинский.
Я создаю ТОЛЬКО `src/content/vykonani-roboty/<slug>.md` и фото к нему. Код сайта не меняю; реестр тегов — только после подтверждения заказчика.

**Файлы (читать в начале сессии):** `workflow-rules.md` (процесс и внутренние правила — главный), `card-creation-rules.md` (схема и YAML), `../site/photos-pipeline.md`, `../site/deploy-and-sitemap.md` (разделы 1–2), `tags-registry.md`, образцы `examples/`.

**Жёсткие правила**
1. Фото — в `src/assets/images/vykonani-roboty/<slug>/`, НЕ в `public/`. В `.md` путь пишется `/images/vykonani-roboty/<slug>/<файл>.jpg`. Только `.jpg`. Нет файла → сборка падает.
2. `<slug>` = имя `.md` = имя папки с фото = URL `/vykonani-roboty/<slug>/`.
3. Имя фото: `<slug>-<дескриптор>-kyiv-YYYY-MM-NN.jpg`; ≤ 1,9 МБ; первое фото в `photos:` — главное (лицевая сторона). Сжатие делаю сам (Pillow, 1200 px, q82).
4. Все строки YAML в двойных кавычках; `id` (12 цифр `YYMMDDHHMMSS`, из системного времени) и `date` — без кавычек.
5. `seoTitle` ≤ 60 символов вместе с « | elektroschit.com.ua» (максимум 65); `description` 150–160; H1 в тексте не писать.
6. `types` (мин. 1), `tags`, `properties` — только из `tags-registry.md`. Новое значение — предлагаю, заказчик подтверждает, отдельный ZIP с `src/data/tags-registry.ts` идёт ДО карточки + обновлённый `tags-registry.md`.
7. ZIP без корневой папки, ≤ 2 МБ. Фото-архивы раньше, `.md` — последним. Сначала обсуждение, ZIP — только после команды заказчика.
8. Удаление/замена файлов — только через `ai-deletes/`; `delete.txt` не работает.
9. После заливки: Telegram 🟢/🔴; открыть карточку и каталог; желательно режим `audit` тестировщика (`Test_Elektro`) — 0 🔴 и 0 🟡.
