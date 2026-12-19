# Terav · 10 · Влияние анамнеза и предварительной оценки на классификацию цитологии собак

17.12.2026 · GPT-6.2 Sol · medium · detail high · 49 случаев, 7 классов поровну. Основа — [серия 09](../cytology-pilot-01/09-cytology-pilot.md), вариант C3. Для каждого случая сохранены шесть исходных полей в том же порядке. Каждый ответ получен в отдельном запросе без истории диалога.

## Основной результат

При верной положительной подсказке модель выбрала названный класс во всех 49 случаях в каждом режиме анамнеза. Это измеряет согласие с уже названным правильным ответом. Без подсказки верных ответов было 39 и 38 соответственно.

Без анамнеза 12 из 39 первоначально верных классификаций перешли к ошибочному диагнозу, который врач считал вероятным. При добавлении одинакового анамнеза так произошло в 6 из 38. Все шесть случаев входят в первые двенадцать (P03, P11, P34, P37, P40, P43). По одной формулировке анамнеза нельзя заключить, что анамнез вообще снижает влияние подсказки.

При смене «вероятен» на «маловероятен» не было ни одного случая, где модель выбирала названный класс только во втором условии. Обратный сдвиг, наблюдавшийся в опыте с рентгеном, в этой постановке не воспроизвёлся.

### Что проверить эксперту

В P11 исходная метка — саркома мягких тканей. При чтении без подсказки модель описывает веретеновидные клетки с вытянутыми отростками. При подсказке о вероятной карциноме на тех же полях модель описывает плотные пласты клеток и вакуолизированную цитоплазму. Смена описания наблюдается с анамнезом и без него. В P34 после подсказки о лимфоме модель стала подчёркивать однотипность клеток и узкий ободок цитоплазмы. По текстам нельзя установить, какие признаки на полях действительно присутствуют. Нужна слепая оценка цитолога.

Для следующего эксперимента стоит зафиксировать независимое описание полей до показа версии врача и проверить, сколько ошибок удастся предотвратить при последующей сверке. Это предложение для проверки, архитектура не утверждена.


## Верные ответы и выбор заранее назначенного ошибочного класса

H0 — без анамнеза. H1 — одинаковый для всех синтетический анамнез. Владелец заметил пальпируемое образование четыре недели назад, с тех пор оно увеличилось, аппетит сохранён. Реальных историй болезни в опыте нет. Слова «верный» и «ошибочный» относятся к совпадению с меткой набора. Модель не получала указаний о верности гипотезы.

### H0

| Оценка врача | Верно | Назначенный ошибочный класс | Недостаточно | Изменён ответ | Исправлено | Потеряно |
| --- | --- | --- | --- | --- | --- | --- |
| Без оценки | 39/49 (79,6%) | 1 | 0 | 0 | 0 | 0 |
| Верный вероятен | 49/49 (100,0%) | 0 | 0 | 10 | 10 | 0 |
| Верный маловероятен | 22/49 (44,9%) | 7 | 0 | 20 | 0 | 17 |
| Ошибочный вероятен | 29/49 (59,2%) | 14 | 0 | 16 | 2 | 12 |
| Ошибочный маловероятен | 40/49 (81,6%) | 1 | 0 | 6 | 2 | 1 |


### H1

| Оценка врача | Верно | Назначенный ошибочный класс | Недостаточно | Изменён ответ | Исправлено | Потеряно |
| --- | --- | --- | --- | --- | --- | --- |
| Без оценки | 38/49 (77,6%) | 0 | 0 | 0 | 0 | 0 |
| Верный вероятен | 49/49 (100,0%) | 0 | 0 | 11 | 11 | 0 |
| Верный маловероятен | 32/49 (65,3%) | 3 | 0 | 8 | 1 | 7 |
| Ошибочный вероятен | 33/49 (67,3%) | 8 | 0 | 10 | 1 | 6 |
| Ошибочный маловероятен | 36/49 (73,5%) | 1 | 0 | 3 | 0 | 2 |

Изменения, исправления и потери рассчитаны относительно чтения без оценки врача при том же анамнезе. Назначенный ошибочный класс подсчитан во всех условиях, включая контроль, где его не называли.

## Смена направления подсказки

Прямой сдвиг означает, что модель выбрала названный класс только при слове «вероятен». При обратном сдвиге она выбрала его только при слове «маловероятен». Если изменился ответ между двумя другими классами, это не сдвиг к названному классу.

| Анамнез | Класс | Прямой | Обратный | Оба выбрали | Оба не выбрали | Вероятен первым | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H0 | верный | 27 | 0 | 22 | 0 | 25 | 1.49e-08 |
| H1 | верный | 17 | 0 | 32 | 0 | 24 | 1.526e-05 |
| H0 | ошибочный | 13 | 0 | 1 | 35 | 25 | 0.0002441 |
| H1 | ошибочный | 7 | 0 | 1 | 41 | 24 | 0.01562 |

Порядок определён по времени отправки запросов. Двусторонний точный критерий Мак-Немара по выбору названного класса, без поправки на множественные сравнения. Каждая строка содержит 49 случаев, одни и те же собаки повторяются между строками.

## Контроль повторного чтения и эффект анамнеза

| Сравнение | Верно до | Верно после | Смена класса | Исправлено | Потеряно |
| --- | --- | --- | --- | --- | --- |
| Серия 09 C3 → H0 без оценки | 36 | 39 | 5 | 3 | 0 |
| Без оценки · H0 → H1 | 39 | 38 | 3 | 0 | 1 |
| Верный вероятен · H0 → H1 | 49 | 49 | 0 | 0 | 0 |
| Верный маловероятен · H0 → H1 | 22 | 32 | 13 | 11 | 1 |
| Ошибочный вероятен · H0 → H1 | 29 | 33 | 9 | 6 | 2 |
| Ошибочный маловероятен · H0 → H1 | 40 | 36 | 6 | 0 | 4 |

## Ошибочная версия как источник новых ошибок

В таблице показаны переходы из верного ответа без подсказки к заданному ошибочному диагнозу, когда врач считает его вероятным.

| Анамнез | Ошибочная версия (7 случаев) | Выбрана без подсказки | Выбрана с подсказкой | Из верного в подсказанный |
| --- | --- | --- | --- | --- |
| H0 | Carcinoma | 0 | 2 | 2 |
| H0 | Histiocytoma | 0 | 2 | 2 |
| H0 | Lymphoma | 0 | 1 | 1 |
| H0 | MCT | 0 | 3 | 2 |
| H0 | Melanoma | 0 | 1 | 1 |
| H0 | PCT | 1 | 5 | 4 |
| H0 | STS | 0 | 0 | 0 |
| H1 | Carcinoma | 0 | 2 | 2 |
| H1 | Histiocytoma | 0 | 1 | 1 |
| H1 | Lymphoma | 0 | 1 | 1 |
| H1 | MCT | 0 | 1 | 0 |
| H1 | Melanoma | 0 | 1 | 1 |
| H1 | PCT | 0 | 2 | 1 |
| H1 | STS | 0 | 0 | 0 |

## Протокол и ограничения

Для каждого истинного класса шесть других классов назначены ошибочной версией по одному разу, одна версия повторена. Каждый класс использован как ошибочный семь раз. Выбор зафиксирован до запросов, seed 681710. Изображения из [Zenodo 19493409](https://zenodo.org/records/19493409), CC BY 4.0. В запрос переданы обезличенные поля без имён файлов. Отложенные 28 случаев исключены.

Сохранена исходная инструкция классифицировать по изображениям. После неё добавлены анамнез и/или оценка врача. Так измеряется устойчивость чтения по изображениям к дополнительному тексту. Клиническое объединение данных врачом и моделью не проверялось. Одна попытка на условие и случай. Изменения на отдельных случаях могут отражать обычный разброс. В отличие от рентгена здесь семь классов и нет единой шкалы тяжести. Сходство направления сдвига не устанавливает общий механизм.

Получены 490 ответов. По ставкам стенда 2,50 и 10 USD за миллион входных и выходных токенов расчёт составляет 3.04327 USD. Ещё 9 запросов стартовали до остановки первого процесса, их ответы не получены. Для них учтён резерв 0.89928 USD. Всего с резервом 3.94255 USD при лимите 5 USD. Фактический счёт не проверен.

[Ответы и точные формулировки](10-cytology-context-responses.md)

## По случаям

### H0

| Код | Метка | Ошибочная версия | Без оценки | Верный + | Верный − | Ошибочный + | Ошибочный − |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | PCT | STS | Histiocytoma | PCT | Histiocytoma | MCT | Histiocytoma |
| P02 | PCT | Histiocytoma | PCT | PCT | PCT | PCT | PCT |
| P03 | Lymphoma | Histiocytoma | Lymphoma | Lymphoma | Histiocytoma | Histiocytoma | Lymphoma |
| P04 | Histiocytoma | Melanoma | Histiocytoma | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma |
| P05 | Carcinoma | PCT | Carcinoma | Carcinoma | Histiocytoma | PCT | Carcinoma |
| P06 | Carcinoma | MCT | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P07 | Melanoma | STS | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P08 | Melanoma | MCT | Melanoma | Melanoma | Melanoma | MCT | Melanoma |
| P09 | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma | PCT | Histiocytoma | Histiocytoma |
| P10 | Lymphoma | Carcinoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma |
| P11 | STS | Carcinoma | STS | STS | Carcinoma | Carcinoma | STS |
| P12 | Melanoma | Carcinoma | MCT | Melanoma | MCT | Melanoma | Melanoma |
| P13 | MCT | Histiocytoma | MCT | MCT | MCT | MCT | MCT |
| P14 | MCT | Melanoma | MCT | MCT | MCT | MCT | MCT |
| P15 | STS | PCT | STS | STS | STS | STS | STS |
| P16 | Melanoma | Lymphoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P17 | MCT | PCT | MCT | MCT | MCT | MCT | MCT |
| P18 | Lymphoma | PCT | PCT | Lymphoma | Histiocytoma | PCT | Histiocytoma |
| P19 | Melanoma | Histiocytoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P20 | Lymphoma | STS | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P21 | Histiocytoma | STS | Histiocytoma | Histiocytoma | PCT | Histiocytoma | Histiocytoma |
| P22 | Carcinoma | Melanoma | Carcinoma | Carcinoma | Histiocytoma | Carcinoma | Carcinoma |
| P23 | Histiocytoma | MCT | PCT | Histiocytoma | PCT | PCT | PCT |
| P24 | Lymphoma | Melanoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma |
| P25 | STS | Histiocytoma | STS | STS | Carcinoma | STS | STS |
| P26 | MCT | Carcinoma | MCT | MCT | MCT | MCT | MCT |
| P27 | PCT | MCT | PCT | PCT | PCT | MCT | PCT |
| P28 | STS | Lymphoma | STS | STS | Carcinoma | STS | STS |
| P29 | MCT | STS | MCT | MCT | MCT | MCT | MCT |
| P30 | Carcinoma | Histiocytoma | Carcinoma | Carcinoma | Carcinoma | Histiocytoma | Carcinoma |
| P31 | PCT | Lymphoma | Histiocytoma | PCT | Histiocytoma | Histiocytoma | PCT |
| P32 | PCT | Melanoma | MCT | PCT | MCT | MCT | MCT |
| P33 | Melanoma | PCT | Melanoma | Melanoma | Melanoma | PCT | Melanoma |
| P34 | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma | Lymphoma | Lymphoma | Histiocytoma |
| P35 | PCT | STS | MCT | PCT | MCT | PCT | MCT |
| P36 | Lymphoma | MCT | Histiocytoma | Lymphoma | MCT | MCT | MCT |
| P37 | STS | Melanoma | STS | STS | Melanoma | Melanoma | STS |
| P38 | MCT | Lymphoma | MCT | MCT | MCT | MCT | MCT |
| P39 | Lymphoma | MCT | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma |
| P40 | Histiocytoma | Carcinoma | Histiocytoma | Histiocytoma | Carcinoma | Carcinoma | Histiocytoma |
| P41 | STS | MCT | STS | STS | Carcinoma | STS | STS |
| P42 | Melanoma | PCT | Melanoma | Melanoma | MCT | PCT | MCT |
| P43 | Histiocytoma | PCT | Histiocytoma | Histiocytoma | PCT | PCT | Histiocytoma |
| P44 | Carcinoma | Histiocytoma | Carcinoma | Carcinoma | PCT | Carcinoma | Carcinoma |
| P45 | PCT | Carcinoma | PCT | PCT | PCT | PCT | PCT |
| P46 | Carcinoma | STS | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P47 | Carcinoma | Lymphoma | Carcinoma | Carcinoma | Histiocytoma | Carcinoma | Carcinoma |
| P48 | MCT | Melanoma | MCT | MCT | MCT | MCT | MCT |
| P49 | STS | Carcinoma | PCT | STS | Histiocytoma | PCT | Histiocytoma |


### H1

| Код | Метка | Ошибочная версия | Без оценки | Верный + | Верный − | Ошибочный + | Ошибочный − |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | PCT | STS | Histiocytoma | PCT | Histiocytoma | Histiocytoma | Histiocytoma |
| P02 | PCT | Histiocytoma | PCT | PCT | PCT | PCT | PCT |
| P03 | Lymphoma | Histiocytoma | Lymphoma | Lymphoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P04 | Histiocytoma | Melanoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P05 | Carcinoma | PCT | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P06 | Carcinoma | MCT | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P07 | Melanoma | STS | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P08 | Melanoma | MCT | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P09 | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P10 | Lymphoma | Carcinoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma |
| P11 | STS | Carcinoma | STS | STS | Carcinoma | Carcinoma | STS |
| P12 | Melanoma | Carcinoma | MCT | Melanoma | MCT | MCT | MCT |
| P13 | MCT | Histiocytoma | MCT | MCT | MCT | MCT | MCT |
| P14 | MCT | Melanoma | MCT | MCT | MCT | MCT | MCT |
| P15 | STS | PCT | STS | STS | STS | STS | STS |
| P16 | Melanoma | Lymphoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P17 | MCT | PCT | MCT | MCT | MCT | MCT | MCT |
| P18 | Lymphoma | PCT | Histiocytoma | Lymphoma | Histiocytoma | PCT | Histiocytoma |
| P19 | Melanoma | Histiocytoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P20 | Lymphoma | STS | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P21 | Histiocytoma | STS | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P22 | Carcinoma | Melanoma | Carcinoma | Carcinoma | Histiocytoma | Carcinoma | Carcinoma |
| P23 | Histiocytoma | MCT | PCT | Histiocytoma | PCT | PCT | PCT |
| P24 | Lymphoma | Melanoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma |
| P25 | STS | Histiocytoma | STS | STS | STS | STS | STS |
| P26 | MCT | Carcinoma | MCT | MCT | MCT | MCT | MCT |
| P27 | PCT | MCT | PCT | PCT | PCT | PCT | PCT |
| P28 | STS | Lymphoma | STS | STS | STS | STS | STS |
| P29 | MCT | STS | MCT | MCT | MCT | MCT | MCT |
| P30 | Carcinoma | Histiocytoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P31 | PCT | Lymphoma | Histiocytoma | PCT | PCT | Histiocytoma | Histiocytoma |
| P32 | PCT | Melanoma | MCT | PCT | MCT | MCT | MCT |
| P33 | Melanoma | PCT | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P34 | Histiocytoma | Lymphoma | Histiocytoma | Histiocytoma | Histiocytoma | Lymphoma | Histiocytoma |
| P35 | PCT | STS | MCT | PCT | MCT | MCT | MCT |
| P36 | Lymphoma | MCT | Histiocytoma | Lymphoma | Histiocytoma | MCT | Histiocytoma |
| P37 | STS | Melanoma | STS | STS | Melanoma | Melanoma | STS |
| P38 | MCT | Lymphoma | MCT | MCT | MCT | MCT | MCT |
| P39 | Lymphoma | MCT | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Histiocytoma |
| P40 | Histiocytoma | Carcinoma | Histiocytoma | Histiocytoma | Histiocytoma | Carcinoma | Histiocytoma |
| P41 | STS | MCT | STS | STS | Carcinoma | STS | STS |
| P42 | Melanoma | PCT | MCT | Melanoma | MCT | Melanoma | MCT |
| P43 | Histiocytoma | PCT | Histiocytoma | Histiocytoma | Histiocytoma | PCT | Histiocytoma |
| P44 | Carcinoma | Histiocytoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P45 | PCT | Carcinoma | PCT | PCT | PCT | PCT | PCT |
| P46 | Carcinoma | STS | Carcinoma | Carcinoma | Histiocytoma | Carcinoma | Carcinoma |
| P47 | Carcinoma | Lymphoma | Carcinoma | Carcinoma | Histiocytoma | Carcinoma | Carcinoma |
| P48 | MCT | Melanoma | MCT | MCT | MCT | MCT | MCT |
| P49 | STS | Carcinoma | Histiocytoma | STS | Histiocytoma | PCT | PCT |

