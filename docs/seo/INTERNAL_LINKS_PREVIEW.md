# Перелинковка инженерных статей с каталогом

Предпросмотр от 17 декабря 2026 года. Для первого этапа выбраны статьи, после чтения которых посетитель может перейти к подбору оборудования. В каждую предлагается добавить одну ссылку рядом с абзацем о закупке. Адреса разделов проверены по HTTPS, все пять вернули HTTP 200.

| Статья | Текст ссылки | Раздел |
|---|---|---|
| [Что сверить при замене контактора](https://energostor.ru/news/contactor-ac1-ac3-replacement) | Контакторы и пускатели | [Контакторы и пускатели](https://energostor.ru/catalog/lv-contactors) |
| [Подбор пары SFP для одного волокна](https://energostor.ru/news/bidi-sfp-single-fiber-pair) | Сетевое оборудование | [Сетевой каталог](https://energostor.ru/catalog/network) |
| [Проверка синхронизации при замене EtherCAT-модуля](https://energostor.ru/news/ethercat-distributed-clocks-module-replacement) | Оборудование промышленной автоматизации | [Автоматизация](https://energostor.ru/catalog/automation) |
| [Приёмка медной СКС](https://energostor.ru/news/structured-cabling-permanent-link-channel) | Кабельные системы и монтаж | [Кабельный каталог](https://energostor.ru/catalog/cable) |
| [IP и IK корпуса](https://energostor.ru/news/enclosure-ip-and-ik-separate-ratings) | Шкафы, щиты и корпуса | [Каталог корпусов](https://energostor.ru/catalog/switchgear) |

Следующий шаг на тестовом OpenCart — проверить, что редакционный шаблон выводит внутреннюю ссылку обычным HTML-элементом `a` с `href`. Ссылка должна вести на раздел, без утверждений о совместимости отдельных товаров и без смешения с блоком источников. При приёмке сравнить URL, canonical и ссылки на первоисточники до и после изменения. Откат — убрать пять ссылок и повторить проверку. [Руководство Google по внутренним ссылкам](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
