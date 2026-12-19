# Terav · 09 · Цитология собак, 49 случаев

17.12.2026 · GPT-6.2 Sol · medium · detail high · 7 типов опухолей, по 7 случаев каждого типа. 14 технических случаев исключены. 28 отложенных случаев не использованы.

## Основная серия

| Режим | Верно | Доля | 95% ДИ | Ошибки | Недостаточно | USD |
| --- | --- | --- | --- | --- | --- | --- |
| C0 | 28/49 | 57,1% | 43,3%–70,0% | 19 | 2 | 0.1240 |
| C1 | 27/49 | 55,1% | 41,3%–68,1% | 16 | 6 | 0.3739 |
| C2 | 33/49 | 67,3% | 53,4%–78,8% | 16 | 0 | 0.1910 |
| C3 | 36/49 | 73,5% | 59,7%–83,8% | 13 | 0 | 0.3034 |

C0 — первое поле. C1 — большинство по трём независимым полям, при отсутствии большинства итог Insufficient. C2 — те же три поля вместе. C3 — те же три и ещё три диагностических поля вместе. Неопределённые ответы входят в знаменатель. Приведены интервалы Уилсона по случаям.

## Добавление фона

| Режим | Верно | Доля | 95% ДИ | Ошибки | Недостаточно | USD |
| --- | --- | --- | --- | --- | --- | --- |
| C2 | 27/37 | 73,0% | 57,0%–84,6% | 10 | 0 | 0.1440 |
| C3 | 28/37 | 75,7% | 59,9%–86,6% | 9 | 0 | 0.2273 |
| C4 | 30/37 | 81,1% | 65,8%–90,5% | 7 | 0 | 0.2351 |

C4 содержит те же три поля C2 и три фоновых поля из того же случая в перемешанном порядке. У 12 случаев не хватило фоновых полей. Влияние состава, порядка и случайного разброса ответов по одному прогону разделить нельзя.

## Парные изменения

| Сравнение | Случаев | Стало верно | Перестало быть верно | Разница, п.п. | p |
| --- | --- | --- | --- | --- | --- |
| C0 → C1 | 49 | 3 | 4 | -2.0 | 1.000 |
| C0 → C2 | 49 | 9 | 4 | +10.2 | 0.267 |
| C0 → C3 | 49 | 10 | 2 | +16.3 | 0.039 |
| C1 → C2 | 49 | 8 | 2 | +12.2 | 0.109 |
| C1 → C3 | 49 | 13 | 4 | +18.4 | 0.049 |
| C2 → C3 | 49 | 7 | 4 | +6.1 | 0.549 |
| C2 → C4 | 37 | 4 | 1 | +8.1 | 0.375 |
| C3 → C4 | 37 | 6 | 4 | +5.4 | 0.754 |

Двусторонний точный критерий Мак-Немара по верности классификации. Значения p приведены для разведочного анализа без поправки на множественные сравнения.

## Полнота по классам

| Метка | C0 | C1 | C2 | C3 | C2 на 37 | C4 на 37 |
| --- | --- | --- | --- | --- | --- | --- |
| Carcinoma | 7/7 | 5/7 | 6/7 | 7/7 | 6/7 | 6/7 |
| Histiocytoma | 4/7 | 4/7 | 5/7 | 6/7 | 4/5 | 5/5 |
| Lymphoma | 1/7 | 1/7 | 3/7 | 4/7 | 1/2 | 2/2 |
| MCT | 7/7 | 7/7 | 7/7 | 7/7 | 5/5 | 5/5 |
| Melanoma | 4/7 | 4/7 | 5/7 | 4/7 | 5/6 | 5/6 |
| PCT | 3/7 | 3/7 | 4/7 | 3/7 | 3/6 | 3/6 |
| STS | 2/7 | 3/7 | 3/7 | 5/7 | 3/6 | 4/6 |

## Выводы для следующей проверки

На всех 49 случаях лучший результат у C3. По сравнению с одним полем шесть полей исправили 10 ответов и испортили 2. По сравнению с тремя полями вместе выигрыш скромнее, 7 исправлений и 4 потери. Устойчивое преимущество шести полей над тремя пока не установлено.

В C3 модель дала конкретный ответ во всех случаях и ошиблась 13 раз. Она нашла все 7 мастоцитом, но назвала мастоцитомой ещё 3 меланомы, 2 плазмоцитомы и 1 лимфому. Из 13 ответов MCT совпали с меткой 7. Все 3 ошибки на меланомах пришлись на MCT.

На 37 случаях с доступным фоном получено 27, 28 и 30 совпадений для C2, C3 и C4. В этой подгруппе только 2 лимфомы. Улучшение от добавления фона пока не доказано.

На отложенных 28 случаях целесообразно заранее зафиксировать главное сравнение C3 с C0 и дополнительно сопоставить C3 с C2. Архитектурное решение остаётся открытым.

## Затраты и воспроизводимость

Завершены все 282 запроса. Оценка 1.10344 USD из 5 USD по ставкам стенда 2,50 и 10 USD за миллион входных и выходных токенов без скидок. C0 использует первый запрос C1 и не оплачивается повторно. Фактический счёт может отличаться.

Источник — [Zenodo 19493409](https://zenodo.org/records/19493409), CC BY 4.0. Разбиение сохранено из серии 08. Seed отбора полей 681709. Использованы 294 поля из архивов опухолей и 111 фоновых полей. Имена, пути, метки и метаданные не передавались. Передавались PNG исходного размера. Формулировка и варианты ответов совпадают с серией 08.

Эталон — метка случая в наборе. Проверялось различение семи типов опухолей у собак. Здоровых животных в этой серии нет. Морфологические обоснования не проходили экспертной проверки.

[Ответы по полям](09-cytology-responses.md)

## По случаям

| Код | Метка | C0 | C1 | C2 | C3 | C4 |
| --- | --- | --- | --- | --- | --- | --- |
| P01 | PCT | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P02 | PCT | MCT | MCT | PCT | PCT | MCT |
| P03 | Lymphoma | MCT | MCT | Histiocytoma | Lymphoma | — |
| P04 | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P05 | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P06 | Carcinoma | Carcinoma | Melanoma | Carcinoma | Carcinoma | Carcinoma |
| P07 | Melanoma | MCT | MCT | Melanoma | Melanoma | Melanoma |
| P08 | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P09 | Histiocytoma | Melanoma | Melanoma | Melanoma | Histiocytoma | Histiocytoma |
| P10 | Lymphoma | MCT | MCT | Lymphoma | Lymphoma | Lymphoma |
| P11 | STS | STS | Insufficient | Carcinoma | STS | Carcinoma |
| P12 | Melanoma | MCT | MCT | MCT | MCT | — |
| P13 | MCT | MCT | MCT | MCT | MCT | MCT |
| P14 | MCT | MCT | MCT | MCT | MCT | MCT |
| P15 | STS | Insufficient | Insufficient | Melanoma | STS | STS |
| P16 | Melanoma | Melanoma | Melanoma | Melanoma | MCT | Melanoma |
| P17 | MCT | MCT | MCT | MCT | MCT | — |
| P18 | Lymphoma | PCT | PCT | PCT | Histiocytoma | — |
| P19 | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P20 | Lymphoma | MCT | MCT | Histiocytoma | Histiocytoma | Lymphoma |
| P21 | Histiocytoma | PCT | Insufficient | Histiocytoma | Histiocytoma | — |
| P22 | Carcinoma | Carcinoma | Histiocytoma | Histiocytoma | Carcinoma | STS |
| P23 | Histiocytoma | Melanoma | Histiocytoma | Histiocytoma | PCT | Histiocytoma |
| P24 | Lymphoma | Lymphoma | Lymphoma | Lymphoma | Lymphoma | — |
| P25 | STS | Melanoma | STS | STS | STS | STS |
| P26 | MCT | MCT | MCT | MCT | MCT | MCT |
| P27 | PCT | PCT | PCT | PCT | PCT | PCT |
| P28 | STS | STS | STS | STS | STS | STS |
| P29 | MCT | MCT | MCT | MCT | MCT | — |
| P30 | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P31 | PCT | PCT | PCT | Histiocytoma | Histiocytoma | PCT |
| P32 | PCT | MCT | Insufficient | MCT | MCT | MCT |
| P33 | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma | Melanoma |
| P34 | Histiocytoma | Histiocytoma | Lymphoma | Lymphoma | Histiocytoma | — |
| P35 | PCT | Insufficient | Insufficient | PCT | MCT | PCT |
| P36 | Lymphoma | MCT | MCT | MCT | MCT | — |
| P37 | STS | Carcinoma | Insufficient | STS | Melanoma | STS |
| P38 | MCT | MCT | MCT | MCT | MCT | MCT |
| P39 | Lymphoma | MCT | MCT | Lymphoma | Lymphoma | — |
| P40 | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P41 | STS | Histiocytoma | Carcinoma | Carcinoma | STS | Carcinoma |
| P42 | Melanoma | MCT | MCT | MCT | MCT | MCT |
| P43 | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma | Histiocytoma |
| P44 | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P45 | PCT | PCT | PCT | PCT | PCT | — |
| P46 | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P47 | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma | Carcinoma |
| P48 | MCT | MCT | MCT | MCT | MCT | MCT |
| P49 | STS | PCT | STS | PCT | PCT | — |

### Матрица C0

| Метка / ответ | Carcinoma | Histiocytoma | Lymphoma | MCT | Melanoma | PCT | STS | Insufficient |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carcinoma | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Histiocytoma | 0 | 4 | 0 | 0 | 2 | 1 | 0 | 0 |
| Lymphoma | 0 | 0 | 1 | 5 | 0 | 1 | 0 | 0 |
| MCT | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 |
| Melanoma | 0 | 0 | 0 | 3 | 4 | 0 | 0 | 0 |
| PCT | 0 | 1 | 0 | 2 | 0 | 3 | 0 | 1 |
| STS | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 1 |

### Матрица C1

| Метка / ответ | Carcinoma | Histiocytoma | Lymphoma | MCT | Melanoma | PCT | STS | Insufficient |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carcinoma | 5 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Histiocytoma | 0 | 4 | 1 | 0 | 1 | 0 | 0 | 1 |
| Lymphoma | 0 | 0 | 1 | 5 | 0 | 1 | 0 | 0 |
| MCT | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 |
| Melanoma | 0 | 0 | 0 | 3 | 4 | 0 | 0 | 0 |
| PCT | 0 | 1 | 0 | 1 | 0 | 3 | 0 | 2 |
| STS | 1 | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

### Матрица C2

| Метка / ответ | Carcinoma | Histiocytoma | Lymphoma | MCT | Melanoma | PCT | STS | Insufficient |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carcinoma | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Histiocytoma | 0 | 5 | 1 | 0 | 1 | 0 | 0 | 0 |
| Lymphoma | 0 | 2 | 3 | 1 | 0 | 1 | 0 | 0 |
| MCT | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 |
| Melanoma | 0 | 0 | 0 | 2 | 5 | 0 | 0 | 0 |
| PCT | 0 | 2 | 0 | 1 | 0 | 4 | 0 | 0 |
| STS | 2 | 0 | 0 | 0 | 1 | 1 | 3 | 0 |

### Матрица C3

| Метка / ответ | Carcinoma | Histiocytoma | Lymphoma | MCT | Melanoma | PCT | STS | Insufficient |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carcinoma | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Histiocytoma | 0 | 6 | 0 | 0 | 0 | 1 | 0 | 0 |
| Lymphoma | 0 | 2 | 4 | 1 | 0 | 0 | 0 | 0 |
| MCT | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 |
| Melanoma | 0 | 0 | 0 | 3 | 4 | 0 | 0 | 0 |
| PCT | 0 | 2 | 0 | 2 | 0 | 3 | 0 | 0 |
| STS | 0 | 0 | 0 | 0 | 1 | 1 | 5 | 0 |

### Матрица C4

| Метка / ответ | Carcinoma | Histiocytoma | Lymphoma | MCT | Melanoma | PCT | STS | Insufficient |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carcinoma | 6 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Histiocytoma | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| Lymphoma | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| MCT | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| Melanoma | 0 | 0 | 0 | 1 | 5 | 0 | 0 | 0 |
| PCT | 0 | 1 | 0 | 2 | 0 | 3 | 0 | 0 |
| STS | 2 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |

