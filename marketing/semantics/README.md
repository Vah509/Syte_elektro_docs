# Семантика elektroschit.com.ua

- `yadro-v2.csv`: ядро, 610 фраз (главный файл, правки только сюда). Excel в репозитории не храним, делаем по запросу.
- `klastery.csv`, `stranicy.csv`, `hvosty.csv`, `shkaf-vs-shchit.csv`, `slovar.csv`: остальные листы.
- `exports/`: исходные выгрузки SE Ranking от 2026-12-26 (база Украина). Цифры сервиса это оценки.

- `po-stranicam.csv`: разбивка ядра по страницам (снимок 2026-12-26).
- `pokrytie-frazy.csv`, `pokrytie-stranicy.csv`: что из ядра есть на сайте (снимок кода 2026-12-26).

Файлы с `-glavnaya` содержат только запросы главной страницы, для выводов по всему сайту они не годятся.
План: [../plan-2027.md](../plan-2027.md).

| Файл в `exports/` | Строк |
|---|---|
| `batch-keywords.csv` | 18 |
| `serp-kondensatornaya-ustanovka.csv` | 80 |
| `akcent-el-com-ua.csv` | 428 |
| `avr-com-ua.csv` | 1952 |
| `electrocontrol-com-ua-glavnaya.csv` | 41 |
| `electrocontrol-com-ua-part1.csv` | 1873 |
| `electrocontrol-com-ua-part2.csv` | 1853 |
| `electrocontrol-com-ua-part3.csv` | 1274 |
| `elektro-zavod-com-ua-part1.csv` | 1804 |
| `elektro-zavod-com-ua-part2.csv` | 1501 |
| `elektroatlas-com-ua-part1.csv` | 1599 |
| `elektroatlas-com-ua-part2.csv` | 39 |
| `ielectro-com-ua-glavnaya.csv` | 58 |
| `ielectro-com-ua.csv` | 1286 |
| `iwt-ua-odna-stranica.csv` | 31 |
| `iwt-ua.csv` | 1726 |
| `lk-energy-com-ua.csv` | 1942 |
| `m-e-s-com-ua-glavnaya.csv` | 15 |
| `volta-com-ua-glavnaya.csv` | 686 |
| `akcent-el-com-ua-pages.csv` | 43 |
