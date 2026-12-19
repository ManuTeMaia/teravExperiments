# Terav · Эксперимент №16 · Кожа собак

Roboflow, FURABLES AI, Dog skin disease v1. На 60 фотографиях проведено 180 независимых запросов GPT-6.2 Sol, medium, high. Расчёт по usage при $2,50 и $10 за миллион входных и выходных токенов составил $0.3623000. Лимит $3,13.

В S0 показан исходный кадр, в S1 квадрат со стороной 42% короткой стороны, в S2 оба изображения в этом порядке. Область выбрана вручную. Запрос одинаковый, порядок случайный, без анамнеза и подсказок. Для каждой фотографии и режима получен один ответ.

|Режим|Совпало из 60|Ошибка|Нет оценки|Здоров при метке болезни из 48|Болезнь при метке Healthy из 12|
|---|---:|---:|---:|---:|---:|
|S0|28|20|12|0|0|
|S1|20|14|26|0|0|
|S2|27|22|11|0|0|

## Совпадения по меткам

|Метка|Фото|S0|S1|S2|
|---|---:|---:|---:|---:|
|Dermatitis|17|13|14|13|
|Healthy|12|9|2|9|
|Fungal_infections|9|0|0|0|
|Hypersensitivity|6|0|0|0|
|ringworm|6|2|3|3|
|mange|5|1|0|0|
|demodicosis|3|1|1|0|
|flea_allergy|2|2|0|2|

## Парные изменения

Отказ не считается совпадением. Двусторонний точный критерий Мак-Немара без поправки за три сравнения.

|Переход|Новые совпадения|Потеряны|p|
|---|---:|---:|---:|
|S0 → S1|4|12|0.0768|
|S0 → S2|4|5|1.0000|
|S1 → S2|10|3|0.0923|

Метки из папок не подтверждены клиницистом. Категории пересекаются. При отборе исключались повторы, противоречивые метки и подсказки, но независимость животных неизвестна. В контрольной группе чаще встречаются портреты собак. Фрагмент из кадра не воспроизводит вторую фотографию с близкого расстояния. Отдельной разметки морфологии нет.

## Что даёт фрагмент

На 48 фото с меткой заболевания число совпадений по S0, S1 и S2 составило 19, 18 и 18. Модель воздержалась соответственно 9, 16 и 8 раз. На 12 контрольных фото совпадений было 9, 2 и 9. Большая часть общей разницы между S0 и S1 связана с контрольными кадрами.

В S2 добавление фрагмента исправило четыре ответа относительно S0 и испортило пять. Для Terav разумно сохранить полный кадр по умолчанию. Данных в пользу обязательного автоматического кадрирования нет.

## Распределение ответов на 48 фото с меткой заболевания

|Ответ|S0|S1|S2|
|---|---:|---:|---:|
|Dermatitis|21|24|22|
|Fungal_infections|0|0|0|
|Healthy|0|0|0|
|Hypersensitivity|0|0|0|
|demodicosis|7|4|7|
|flea_allergy|4|0|4|
|mange|4|0|3|
|ringworm|3|4|4|
|insufficient|9|16|8|

## Ответы по фотографиям

|Фото|Метка|S0|S1|S2|
|---|---|---|---|---|
|S001|Healthy|insufficient|insufficient|Healthy|
|S002|Fungal_infections|flea_allergy|insufficient|flea_allergy|
|S003|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S004|mange|mange|demodicosis|demodicosis|
|S005|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S006|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S007|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S008|Hypersensitivity|demodicosis|demodicosis|demodicosis|
|S009|Healthy|Healthy|insufficient|insufficient|
|S010|Healthy|insufficient|insufficient|insufficient|
|S011|Fungal_infections|flea_allergy|insufficient|flea_allergy|
|S012|mange|Dermatitis|Dermatitis|Dermatitis|
|S013|ringworm|insufficient|Dermatitis|insufficient|
|S014|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S015|Fungal_infections|insufficient|insufficient|insufficient|
|S016|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S017|Healthy|Healthy|Healthy|Healthy|
|S018|mange|demodicosis|insufficient|demodicosis|
|S019|demodicosis|demodicosis|insufficient|Dermatitis|
|S020|ringworm|ringworm|ringworm|ringworm|
|S021|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S022|Dermatitis|insufficient|insufficient|insufficient|
|S023|Dermatitis|Dermatitis|Dermatitis|insufficient|
|S024|Dermatitis|ringworm|ringworm|ringworm|
|S025|mange|demodicosis|Dermatitis|demodicosis|
|S026|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S027|Healthy|Healthy|insufficient|Healthy|
|S028|Fungal_infections|mange|insufficient|mange|
|S029|Fungal_infections|insufficient|insufficient|Dermatitis|
|S030|Hypersensitivity|demodicosis|insufficient|demodicosis|
|S031|Healthy|Healthy|insufficient|Healthy|
|S032|Healthy|Healthy|insufficient|Healthy|
|S033|Healthy|Healthy|Healthy|Healthy|
|S034|demodicosis|insufficient|insufficient|insufficient|
|S035|Healthy|insufficient|insufficient|insufficient|
|S036|demodicosis|mange|demodicosis|mange|
|S037|flea_allergy|flea_allergy|Dermatitis|flea_allergy|
|S038|Dermatitis|Dermatitis|Dermatitis|insufficient|
|S039|flea_allergy|flea_allergy|insufficient|flea_allergy|
|S040|Hypersensitivity|Dermatitis|Dermatitis|Dermatitis|
|S041|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S042|Fungal_infections|mange|insufficient|mange|
|S043|Fungal_infections|insufficient|insufficient|insufficient|
|S044|ringworm|ringworm|ringworm|ringworm|
|S045|mange|Dermatitis|Dermatitis|Dermatitis|
|S046|ringworm|Dermatitis|Dermatitis|Dermatitis|
|S047|Hypersensitivity|Dermatitis|Dermatitis|Dermatitis|
|S048|Dermatitis|insufficient|Dermatitis|Dermatitis|
|S049|Fungal_infections|Dermatitis|Dermatitis|insufficient|
|S050|Hypersensitivity|Dermatitis|Dermatitis|Dermatitis|
|S051|Hypersensitivity|demodicosis|insufficient|demodicosis|
|S052|ringworm|demodicosis|demodicosis|demodicosis|
|S053|Dermatitis|Dermatitis|Dermatitis|Dermatitis|
|S054|Healthy|Healthy|insufficient|Healthy|
|S055|Dermatitis|insufficient|Dermatitis|Dermatitis|
|S056|Healthy|Healthy|insufficient|Healthy|
|S057|Fungal_infections|Dermatitis|insufficient|Dermatitis|
|S058|ringworm|insufficient|ringworm|ringworm|
|S059|Healthy|Healthy|insufficient|Healthy|
|S060|Dermatitis|Dermatitis|insufficient|Dermatitis|
