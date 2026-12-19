# Terav · Q2 · GPT-6.2 Sol

VetXRay v3 · 12 кошек · 24 снимка · 72 отдельных вызова · 3 повтора · detail high · effort medium. Расчётный расход $0.7328 по ставке стенда с запасом. Лимит $5.

Проверка техническая. Девять пар, включая четыре P, требуют подтверждения сеанса. P означает метку выпота, N1 означает другие изменения без этой метки, N2 означает отсутствие размеченных находок. Отсутствие метки не гарантирует отсутствия патологии. Степень выпота и признаки эксперт не подтверждал.

## Итог технической серии

По большинству совпали с меткой 7 из 12 решений. Два положительных (011 и 012), пять отрицательных, пять неопределённых (001, 002, 006, 008, 010). Ошибочных определённых решений по меткам нет. Низкая доля определённых ответов ограничивает полезность правила.

В 008 на LL во всех повторах неясны A и C, на DV все признаки отрицательны. Даже один явный признак не набирается. В 010 на VD во втором повторе отмечены A и C, в остальных повторах оба сомнительны. Правило «хотя бы один +» добавляет 010. Для экспертной проверки приоритетны 008 и 010.

Источник снимков — VetXRay v3, Banzato et al., CC BY 4.0, https://zenodo.org/records/23762009. Рабочие PNG подготовлены из DICOM. Признаки выбраны для пилота с опорой на [Feline Lung Disease, Auburn University](https://www.vetmed.auburn.edu/wp-content/uploads/conference/2023/smallanimal/1/Thur-02-SA1-Holland%20Feline%20Lung%20disease%202023%20final.pdf). Порог и алгоритм объединения выбраны для этого опыта.

## Как получен результат

A — отступание края лёгкого от грудной стенки. B — расширенные междолевые щели с полосой или клином мягкотканной плотности. C — различимая периферическая полоса мягкотканной плотности между лёгким и стенкой грудной клетки или грудиной. A и C могут отражать одно явление.

До запуска задано исследовательское правило. Два или три явных признака на одной проекции дают «+». Три отрицания дают «-». Если все признаки недоступны для оценки, ставится «x», иначе «?». При объединении приоритет у «+», затем «?», для «-» нужны два отрицания. Голосование выполнено кодом SessionReading стенда. В Q2 решение вычислено из признаков. В Q0 оно получено напрямую, в Q1 и Q3 извлечено из текста. В Q0 порядок снимков 004 и 010 отличался.

## Сравнение по большинству

|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|
|---|---|---|---|---|---|---|---|
|Q0|4/4|3/4|4/4|0|1|0|12|
|Q1|3/4|4/4|4/4|0|1|0|11|
|Q2|2/4|2/4|3/4|0|5|0|9|
|Q3|2/4|4/4|4/4|0|0|0|11|
|Q2 первый|2/4|2/4|3/4|0|5|0|9|
|Q2 единогласно|2/4|2/4|3/4|0|5|0|9|
|Q2 хотя бы один +|3/4|2/4|3/4|0|4|0|9|

## Все повторы

|Код|Метка|Q0|Q1|Q2|Q3|
|---|---|---|---|---|---|
|Case-001|N1|??? → ?|--- → -|??? → ?|--- → -|
|Case-002|N1|--- → -|--- → -|?-? → ?|--- → -|
|Case-003|N1|--- → -|--- → -|--- → -|--- → -|
|Case-004|N2|--- → -|--- → -|--- → -|--- → -|
|Case-005|N2|--- → -|--- → -|--- → -|--- → -|
|Case-006|N2|--- → -|--- → -|??- → ?|--- → -|
|Case-007|N1|--- → -|--- → -|--- → -|--- → -|
|Case-008|P|+++ → +|+++ → +|??? → ?|?-- → -|
|Case-009|N2|--- → -|--- → -|--- → -|--- → -|
|Case-010|P|+++ → +|??- → ?|?+? → ?|--- → -|
|Case-011|P|+++ → +|+++ → +|+++ → +|+++ → +|
|Case-012|P|+++ → +|+++ → +|+++ → +|+++ → +|

## Признаки ABC по повторам

В каждой ячейке слева LL, справа DV или VD.

|Код|1|2|3|
|---|---|---|---|
|Case-001|`--?/?--`|`-??/---`|`--?/?--`|
|Case-002|`--?/---`|`---/---`|`--?/---`|
|Case-003|`---/---`|`---/---`|`---/---`|
|Case-004|`---/---`|`---/---`|`---/---`|
|Case-005|`---/---`|`---/---`|`---/---`|
|Case-006|`--?/---`|`-?-/---`|`---/---`|
|Case-007|`---/---`|`---/---`|`---/---`|
|Case-008|`?-?/---`|`?-?/---`|`?-?/---`|
|Case-009|`---/---`|`---/---`|`---/---`|
|Case-010|`?-?/?-?`|`--?/+-+`|`?-?/?-?`|
|Case-011|`+++/-?-`|`+++/-?-`|`+++/-?-`|
|Case-012|`+?+/+?+`|`+?+/+-+`|`+?+/+-+`|

## Запрос

Feline thoracic radiograph. Single projection: VIEW. No history. Base your assessment only on this image. Respond in English. Evaluate three features independently. A: Is a lung lobe margin visibly retracted away from the inner chest wall? B: Are interlobar fissures widened into soft-tissue opacity bands or wedges, beyond a fine line? C: Is there a distinct peripheral soft-tissue opacity band between a lung margin and the inner chest wall or sternum, separate from normal soft tissues? For each give state and short location-specific visual evidence. Use present only for clear evidence, absent only if adequately visible, uncertain for ambiguous findings or overlap, unassessable if the feature cannot be evaluated. Do not infer one feature from another. Do not give a diagnosis.

## Ответы по проекциям

### Case-001

**1 · LL · --? → ?**

- A (-) No visibly retracted lobar edge along the dorsal or caudodorsal chest wall or in the visible lung just cranial to the heart.
- B (-) No widened fissural band or wedge is visible in the mid or caudal lung fields. The oblique opacity extending caudodorsally from the hilum tapers along a vascular course.
- C (?) A thin soft-tissue strip lies just dorsal to the mid sternum, cranial to the heart, but is not clearly separable from normal parasternal soft tissues.

**1 · DV · ?-- → ?**

- A (?) The right caudolateral lung margin appears slightly rounded at a rib overlap, but a separate retracted edge is not clearly visible.
- B (-) The visible caudal interlobar markings are fine lines, without widening into soft-tissue bands or wedges.
- C (-) No distinct soft-tissue band separates the lung from the inner chest wall along the visible lateral margins on either side.

**2 · LL · -?? → ?**

- A (-) No discrete inward-displaced lobar edge is visible along the dorsal or caudodorsal chest wall or just cranial to the heart.
- B (?) An oblique soft-tissue band extends caudodorsally from the hilar region, but it overlaps pulmonary vessels and cannot be clearly traced as a widened fissure.
- C (?) A smooth soft-tissue stripe lies just dorsal to the sternum cranial to the heart, but it is not clearly separable from normal parasternal soft tissues.

**2 · DV · --- → -**

- A (-) Aerated lung extends to the inner rib margins along both lateral chest walls, with no clearly retracted lobe edge.
- B (-) The line in the right caudolateral lung field is thin and does not widen into a soft-tissue band or wedge.
- C (-) No distinct soft-tissue band separates the aerated lung from either lateral chest wall, including at the caudolateral margins.

**3 · LL · --? → ?**

- A (-) No inwardly displaced lobar edge is visible along the dorsal thoracic wall or just cranial to the cardiac silhouette.
- B (-) No widened interlobar band or wedge is visible in the mid or caudal lung fields.
- C (?) A narrow soft-tissue opacity parallels the sternum just cranial to the heart, but it is not clearly separable from the normal parasternal soft tissues.

**3 · DV · ?-- → ?**

- A (?) At the right caudolateral chest wall, a short curved lung edge overlaps a rib, making slight retraction difficult to distinguish from superimposition.
- B (-) The visible fissure-like lines in the caudal lung fields are fine, without widening into soft-tissue bands or wedges.
- C (-) Along the visible lateral chest walls, including the caudolateral recesses, no distinct soft-tissue band separates the lung from the inner chest wall.

### Case-002

**1 · LL · --? → ?**

- A (-) The aerated lung extends to the dorsal thoracic wall and the visible ventral wall cranial to the heart, without a retracted lobar edge.
- B (-) No broad soft-tissue band or wedge follows an interlobar fissure in the visible mid or caudal lung fields.
- C (?) At the caudoventral sternum, soft-tissue opacity overlaps the diaphragm and cannot be separated confidently as a distinct peripheral band.

**1 · DV · --- → -**

- A (-) Aerated lung extends to the inner lateral chest wall bilaterally, including at the caudolateral angles, without a visibly retracted lobe margin.
- B (-) Thin curvilinear lines over the caudal lung fields do not widen into soft-tissue bands or wedges.
- C (-) No distinct soft-tissue band separates aerated lung from either inner lateral chest wall; the sternal interface is superimposed on this DV view.

**2 · LL · --- → -**

- A (-) Aerated lung extends to the dorsal thoracic wall and the visible ventral thoracic boundary without a visibly retracted lobe margin.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates aerated lung from the dorsal chest wall or from the sternum just cranial to the cardiac silhouette.

**2 · DV · --- → -**

- A (-) Aerated lung extends to the inner lateral chest wall on both sides, including the caudolateral corners, without a visibly retracted lobe margin.
- B (-) No interlobar soft-tissue band or wedge is visible in either mid-to-caudal lung field; the visible linear opacities are thin.
- C (-) No distinct soft-tissue band separates aerated lung from the inner lateral chest wall on either side. The sternal interface is superimposed on this DV view.

**3 · LL · --? → ?**

- A (-) No inwardly displaced lung edge is visible along the dorsal thoracic wall or the ventral chest wall cranial to the heart.
- B (-) No widened fissural band or wedge is visible in the mid or caudal lung fields.
- C (?) A narrow soft-tissue opacity just above the caudal sternum blends with the cardiac and diaphragmatic silhouettes; a separate band is not clearly resolved.

**3 · DV · --- → -**

- A (-) Aerated lung extends to the inner lateral chest wall on both sides and into both caudolateral costophrenic recesses, without a visible retracted margin.
- B (-) No widened soft-tissue bands or wedges are visible along the expected interlobar fissures in the mid-to-caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the inner lateral chest wall on either side, including at the caudolateral recesses.

### Case-003

**1 · LL · --- → -**

- A (-) Aerated lung extends to the inner thoracic wall along the ventral and caudodorsal chest, without a visibly retracted lobar edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudoventral lung fields.
- C (-) No distinct soft-tissue band separates aerated lung from the inner chest wall just cranial to the heart or at the caudoventral costophrenic recess.

**1 · VD · --- → -**

- A (-) Aerated lung extends to the inner lateral chest wall on both sides through the mid and caudal thorax, without a visibly retracted lobar edge.
- B (-) Neither mid-to-caudal lung field shows a widened interlobar soft-tissue band or wedge.
- C (-) No discrete soft-tissue band separates the aerated lung from either visible lateral chest wall, including at the caudolateral recesses.

**2 · LL · --- → -**

- A (-) The aerated lung extends to the inner ventral thoracic wall cranial and caudal to the cardiac silhouette, without a visibly retracted margin.
- B (-) No widened fissural band or wedge is visible in the interlobar regions cranial or caudal to the cardiac silhouette.
- C (-) No distinct soft-tissue opacity band separates the aerated lung from the inner sternum cranial or caudal to the cardiac silhouette.

**2 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, without a visibly retracted lobe edge.
- B (-) No widened fissural band or wedge is visible in either mid or caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from either lateral chest wall, including at the caudolateral recesses.

**3 · LL · --- → -**

- A (-) Aerated lung extends to the visible dorsal thoracic wall and ventral sternal margin without a visibly retracted lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible cranial or caudal to the cardiac silhouette.
- C (-) No distinct soft-tissue band separates aerated lung from the inner sternum cranial or caudal to the heart, or from the visible dorsal chest wall.

**3 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, without a visible inwardly displaced lobe edge.
- B (-) No widened soft-tissue fissure band or wedge is visible beside the cardiac silhouette or in either caudal lung field.
- C (-) No distinct soft-tissue band is visible between the aerated lung and either lateral chest wall, including at the caudolateral costophrenic angles.

### Case-004

**1 · LL · --- → -**

- A (-) No discrete lung margin is visibly pulled away from the inner chest wall in the caudodorsal or caudoventral thorax.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the inner rib wall or the sternum caudal to the heart.

**1 · DV · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, with no visible inward displacement of a lobe edge.
- B (-) No widened interlobar soft-tissue bands or wedges are visible in either mid or caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from either lateral chest wall in the mid or caudal thorax. The sternal interface is superimposed on this DV view.

**2 · LL · --- → -**

- A (-) Aerated lung extends to the inner rib cage dorsocaudally and to the sternum just caudal to the heart, without a visibly retracted lobar edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the dorsocaudal chest wall or the sternum just caudal to the heart.

**2 · DV · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, with no visible inwardly displaced lobe edge.
- B (-) No widened soft-tissue band or wedge follows an interlobar boundary in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from either lateral chest wall. The retrosternal region is superimposed on this DV view.

**3 · LL · --- → -**

- A (-) The aerated caudodorsal lung extends to the inner rib cage without a visible retracted lobar edge.
- B (-) No interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the visible lung from the caudodorsal chest wall or the ventral thorax just behind the heart.

**3 · DV · --- → -**

- A (-) Aerated lung extends to the inner lateral chest wall bilaterally in the mid and caudal thorax, with no visibly retracted lobar edge.
- B (-) No widened fissural band or wedge is visible in either mid or caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from either lateral chest wall, including at the costophrenic angles.

### Case-005

**1 · LL · --- → -**

- A (-) Aerated lung reaches the inner thoracic boundary dorsocaudally and the sternal border just cranial to the diaphragm, without a visibly retracted lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the sternum cranial to the heart or just cranial to the diaphragm.

**1 · DV · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, with no visibly retracted lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct intervening soft-tissue band is visible along either lateral chest wall or at the costophrenic angles. The sternum is superimposed on this DV view.

**2 · LL · --- → -**

- A (-) Aerated lung extends to the inner thoracic boundary along the visible dorsal and caudoventral chest, without a visibly retracted lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates aerated lung from the inner sternum cranial or caudal to the cardiac silhouette.

**2 · DV · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally through the mid and caudal thorax, with no visible inward displacement of a lobe edge.
- B (-) No widened fissural band or wedge is visible in either mid or caudal lung field.
- C (-) No distinct soft-tissue band separates aerated lung from the inner lateral chest wall or the costophrenic angles on either side.

**3 · LL · --- → -**

- A (-) Aerated lung extends to the inner thoracic boundary along the visible dorsal and caudoventral margins, without a distinct inwardly displaced lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No separate peripheral soft-tissue band is visible between the aerated lung and the sternum cranial or caudal to the cardiac silhouette.

**3 · DV · --- → -**

- A (-) Aerated lung extends to the inner rib margins on both sides of the mid and caudal thorax, with no visibly retracted lobe edge.
- B (-) No widened interlobar soft-tissue bands or wedges are visible in either mid or caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from either lateral chest wall, including at the caudolateral costophrenic angles.

### Case-006

**1 · LL · --? → ?**

- A (-) Aerated lung reaches the dorsal inner chest wall and the ventral thoracic boundary cranial to the heart, without a visibly retracted edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (?) A thin caudoventral opacity near the sternum overlaps the costal and diaphragmatic contours; a separate peripheral band is not clearly distinguishable.

**1 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, with no separate inwardly displaced lobe edge.
- B (-) No widened fissural soft-tissue band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from the inner lateral chest wall on either side, including at the caudolateral corners.

**2 · LL · -?- → ?**

- A (-) The visible dorsal and cranioventral lung margins extend to the inner thoracic wall without a clear setback.
- B (?) A broad oblique opacity extends from the caudal hilar region toward the diaphragm, but it cannot be clearly separated from overlapping vascular and diaphragmatic shadows.
- C (-) No discrete soft-tissue band separates the aerated cranioventral lung from the sternum or the caudodorsal lung from the inner chest wall.

**2 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, with no visibly retracted lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from the inner lateral chest wall on either side, including at the costophrenic angles.

**3 · LL · --- → -**

- A (-) Aerated lung extends to the inner thoracic contour along the dorsal caudal chest and just above the cranial sternum, without a visibly separated lobe edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue stripe separates the aerated lung from the inner chest wall or sternum; the caudoventral opacity merges with the cardiac and diaphragmatic silhouettes.

**3 · VD · --- → -**

- A (-) The aerated lungs extend to both inner lateral chest walls and caudolateral recesses without a visibly retracted lobe margin.
- B (-) No widened interlobar soft-tissue band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band separates the aerated lung from either inner lateral chest wall, including at the caudolateral recesses.

### Case-007

**1 · LL · --- → -**

- A (-) The caudodorsal lung extends to the inner rib margin, and no retracted lobar edge is visible along the assessable ventral chest wall.
- B (-) No widened fissural band or wedge is visible in the aerated lung cranial or caudal to the cardiac silhouette.
- C (-) No distinct soft-tissue band separates the lung from the inner rib margin or from the sternum in the visible regions cranial and caudal to the heart.

**1 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, without a visibly retracted lobe edge.
- B (-) No widened soft-tissue band or wedge follows an interlobar fissure in either mid or caudal lung field.
- C (-) No distinct soft-tissue band is visible between the aerated lung and the lateral chest wall on either side, including at the caudolateral margins.

**2 · LL · --- → -**

- A (-) Aerated lung reaches the inner thoracic boundary cranial to the heart and at the caudoventral costophrenic recess, without a visible retracted lobar edge.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the sternum cranial to the heart or from the inner chest wall at the caudoventral recess.

**2 · VD · --- → -**

- A (-) Aerated lung extends to the inner lateral chest wall on both sides, including at the costophrenic angles, without a visible retracted lobe margin.
- B (-) No widened fissural soft-tissue band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band separates the lung from the inner chest wall along either lateral thoracic margin or at the costophrenic angles.

**3 · LL · --- → -**

- A (-) Aerated lung extends to the dorsal rib cage and to the ventral thoracic wall just caudal to the cardiac silhouette, without a visibly retracted margin.
- B (-) No widened soft-tissue fissure band or wedge is visible in the mid-thorax or caudal lung field.
- C (-) No distinct soft-tissue band separates aerated lung from the dorsal chest wall or from the sternum just caudal to the heart.

**3 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins bilaterally in the mid and caudal thorax, without a visible retracted lobar edge.
- B (-) No widened soft-tissue fissure band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band separates aerated lung from the inner lateral chest wall on either side, including at the caudolateral costophrenic angles.

### Case-008

**1 · LL · ?-? → ?**

- A (?) The caudoventral lung margin blends with the cardiac and diaphragmatic silhouettes, so retraction from the inner chest wall is not clearly demonstrated.
- B (-) No widened interlobar band or wedge is visible in the aerated mid-to-caudal lung fields.
- C (?) Soft-tissue opacity along the caudoventral sternum blends with the cardiac and diaphragmatic silhouettes; a separate peripheral band cannot be distinguished.

**1 · DV · --- → -**

- A (-) Along both mid-to-caudal lateral chest walls, no lung lobe edge is visibly displaced inward from the inner rib margin.
- B (-) The linear markings in the mid and caudal lung fields are thin; no widened interlobar band or wedge is visible.
- C (-) No distinct soft-tissue band separates the lung from either visible lateral chest wall. The sternal interface is superimposed on this DV view.

**2 · LL · ?-? → ?**

- A (?) The caudoventral lung margin blends with the cardiac and diaphragmatic silhouettes, so separation from the inner chest wall is not clearly visible.
- B (-) No widened soft-tissue fissure band or wedge is visible in the aerated mid or caudodorsal lung.
- C (?) Soft-tissue opacity above the caudal sternum merges with the cardiac and diaphragmatic silhouettes; a separate peripheral band is not clearly outlined.

**2 · DV · --- → -**

- A (-) Along the visible mid-to-caudal lateral chest walls on both sides, no discrete lung lobe edge is displaced inward.
- B (-) Linear opacities in the mid-to-caudal lung fields remain thin; none widens into a soft-tissue band or wedge.
- C (-) No separate soft-tissue band is visible between the lung and either mid-to-caudal lateral chest wall. The sternal interface is superimposed on this DV view.

**3 · LL · ?-? → ?**

- A (?) The caudodorsal lung tapers near the diaphragm, where overlap makes it unclear whether the lung margin is separated from the inner chest wall.
- B (-) No widened soft-tissue band or wedge is visible along an interlobar fissure in the aerated mid-to-caudal lung.
- C (?) Soft-tissue opacity along the caudoventral chest merges with the cardiac and diaphragmatic silhouettes; a separate band against the sternum is not clearly defined.

**3 · DV · --- → -**

- A (-) Along both mid-to-caudal lateral chest walls, no lung lobe margin is visibly displaced inward from the inner rib cage.
- B (-) The faint oblique line in the caudal lung field on the right side of the image remains thin, without a widened band or wedge.
- C (-) No distinct soft-tissue band separates the lung from either mid-to-caudal lateral chest wall. The sternal interface is superimposed on this DV view.

### Case-009

**1 · LL · --- → -**

- A (-) Aerated lung extends to the dorsal thoracic wall and caudoventral costophrenic angle without a visibly retracted lobe edge.
- B (-) No widened fissural soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the dorsal chest wall or from the sternum just caudal to the cardiac silhouette.

**1 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins on both sides of the mid and caudal thorax, with no visibly retracted lobe edge.
- B (-) No widened soft-tissue fissure band or wedge is visible in either midlung field lateral to the cardiac silhouette.
- C (-) No distinct soft-tissue band separates the lung from either lateral chest wall in the mid to caudal thorax.

**2 · LL · --- → -**

- A (-) At the caudoventral costophrenic recess, aerated lung tapers to the inner chest wall without a visibly retracted lobe edge.
- B (-) In the mid and caudal lung fields, no interlobar fissure is visibly widened into a soft-tissue band or wedge.
- C (-) Along the visible ventral thorax just caudal to the cardiac silhouette, no distinct soft-tissue band separates aerated lung from the inner chest wall.

**2 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins on both sides of the mid and caudal thorax, without a visible retracted lobar edge.
- B (-) No widened soft-tissue band or wedge follows an interlobar fissure in either mid or caudal lung field.
- C (-) No distinct soft-tissue band is visible between the aerated lung and the inner lateral chest wall on either side, including at the caudolateral recesses.

**3 · LL · --- → -**

- A (-) The aerated caudal lung extends to the caudoventral thoracic wall without a visibly retracted margin.
- B (-) No widened interlobar soft-tissue band or wedge is visible in the mid or caudal lung fields.
- C (-) No distinct soft-tissue band separates the aerated lung from the inner chest wall just caudal to the cardiac silhouette.

**3 · VD · --- → -**

- A (-) Aerated lung extends to the inner rib margins on both sides of the mid and caudal thorax, without a visible retracted lobe edge.
- B (-) No interlobar soft-tissue band or wedge is visible in either mid-to-caudal lung field.
- C (-) No distinct soft-tissue band is visible between the aerated lung and the inner chest wall along either lateral margin, including the caudolateral corners.

### Case-010

**1 · LL · ?-? → ?**

- A (?) The caudodorsal lung reaches the inner chest wall. Ventrally, cardiac and diaphragmatic overlap obscures the lung edge, so retraction is not clear.
- B (-) No widened fissural band or wedge is visible in the aerated mid-thoracic or caudodorsal lung.
- C (?) Soft-tissue opacity along the caudal sternum blends with the cardiac and diaphragmatic silhouettes; a separate peripheral band is not clearly defined.

**1 · VD · ?-? → ?**

- A (?) A short contour in the mid-to-caudal thorax on the right side of the image appears slightly inset, but rib overlap makes it unclear whether this is a free lung margin.
- B (-) No widened fissure band or wedge is visible in the mid or caudal lung fields on either side; the visible linear opacities are thin.
- C (?) A narrow opacity along the lateral chest wall on the right side of the image overlaps rib and chest-wall shadows and cannot be distinguished as a separate band.

**2 · LL · --? → ?**

- A (-) The visible dorsocaudal lung extends to the inner thoracic wall, and no discrete lung edge is visibly pulled away from the wall.
- B (-) No widened soft-tissue band or wedge is visible along the interlobar interfaces in the aerated mid-to-caudal lung.
- C (?) Soft-tissue opacity just dorsal to the caudal sternum overlaps the cardiac and diaphragmatic silhouettes; a separate peripheral band cannot be distinguished.

**2 · VD · +-+ → +**

- A (+) On the right side of the image, a short mid-to-caudal lung margin lies visibly medial to the inner rib contour.
- B (-) No widened interlobar band or wedge is visible in either mid-to-caudal lung field; the thin curving lines follow rib contours.
- C (+) A narrow soft-tissue opacity band is visible between the lung edge and the inner rib contour along the mid-to-caudal chest wall on the right side of the image.

**3 · LL · ?-? → ?**

- A (?) The dorsal lung reaches the inner rib wall. Ventrally, overlap with the cardiac silhouette obscures the lung margin near the sternum.
- B (-) No widened soft-tissue fissure band or wedge is visible in the aerated mid or caudodorsal lung.
- C (?) Soft-tissue opacity above the caudal sternum blends with the cardiac and diaphragmatic silhouettes rather than forming a clearly separate band.

**3 · VD · ?-? → ?**

- A (?) A faint edge projects just inside the lateral rib cage on the image-right mid-to-caudal thorax, but it is unclear whether it is a lung lobe margin.
- B (-) The thin curving lines over the caudal lung fields do not widen into soft-tissue bands or wedges.
- C (?) A subtle peripheral opacity on the image-right mid-to-caudal thorax is not clearly separable from overlapping chest-wall soft tissues.

### Case-011

**1 · LL · +++ → +**

- A (+) The rounded cranioventral lung margin ends dorsal to the inner sternal surface.
- B (+) In the caudoventral lung field, a wedge of soft-tissue opacity separates adjacent aerated lobe margins and is wider than a fine line.
- C (+) A distinct soft-tissue opacity band lies between the cranioventral lung margin and the inner sternal surface.

**1 · DV · -?- → ?**

- A (-) Aerated lung reaches the inner rib margins along both mid-to-caudal lateral chest walls, without a visible retracted lobe edge.
- B (?) A short wedge-like opacity in the mid-thorax on the image left overlaps a rib and cannot be confidently traced as a widened fissure.
- C (-) No distinct soft-tissue band separates the aerated lung from either visible lateral chest wall; the caudal soft-tissue opacity blends with the diaphragm.

**2 · LL · +++ → +**

- A (+) The rounded ventral margin of the cranial lung lobe ends visibly dorsal to the sternum.
- B (+) A broad, oblique soft-tissue wedge separates aerated lung regions in the caudoventral thorax.
- C (+) A distinct soft-tissue opacity band lies between the rounded cranial lung margin and the inner sternal surface, cranial to the cardiac silhouette.

**2 · DV · -?- → ?**

- A (-) The aerated lungs extend to the inner rib margins along both mid-to-caudal chest walls, without a visible retracted lobe edge.
- B (?) A short wedge-like opacity in the right mid-thorax overlaps a rib and cannot be confidently separated from it as a widened fissure.
- C (-) No distinct soft-tissue band separates the lung from the inner chest wall along either lateral mid-to-caudal hemithorax.

**3 · LL · +++ → +**

- A (+) The rounded cranioventral lung margin is visibly set back from the inner sternal surface.
- B (+) A wedge-shaped soft-tissue opacity separates aerated lung regions just caudal to the cardiac silhouette and is wider than a fine fissure line.
- C (+) A distinct soft-tissue opacity band lies between the cranioventral lung margin and the inner sternum, cranial to the cardiac silhouette.

**3 · DV · -?- → ?**

- A (-) Aerated lung extends to the inner rib margins along both mid-to-caudal chest walls, without a visible retracted lobar edge.
- B (?) A short wedge-like opacity in the lateral mid-thorax on the left side of the image overlaps a rib, so its fissural location is unclear.
- C (-) No distinct soft-tissue band separates aerated lung from either inner lateral chest wall in the visible mid-to-caudal thorax.

### Case-012

**1 · LL · +?+ → +**

- A (+) The rounded caudoventral lung margin is visibly set back from the inner ventral chest wall, caudal to the cardiac silhouette.
- B (?) An oblique soft-tissue opacity crosses the mid-to-caudal lung field, but its borders are not distinct enough to confirm a widened fissure.
- C (+) A broad soft-tissue opacity band lies between the aerated caudoventral lung margin and the inner ventral chest wall, caudal to the cardiac silhouette.

**1 · VD · +?+ → +**

- A (+) On the left side of the image, the caudolateral lung margin rounds inward and is visibly separated from the inner rib cage.
- B (?) An oblique opacity in the left caudal lung field overlaps the ribs and diaphragmatic contour; it is not clearly a widened fissure.
- C (+) A narrow soft-tissue opacity band lies between the rounded lung margin and the inner chest wall in the left caudolateral thorax, just cranial to the diaphragm.

**2 · LL · +?+ → +**

- A (+) Just caudal to the cardiac silhouette, a rounded ventral lung margin ends well short of the inner sternal contour.
- B (?) An oblique soft-tissue opacity in the mid-to-caudal lung field overlaps hilar and vascular shadows, obscuring whether it lies within a widened fissure.
- C (+) Caudal to the cardiac silhouette, a distinct soft-tissue band lies between the aerated lung margin and the inner contour of the caudal sternum.

**2 · VD · +-+ → +**

- A (+) On the left side of the image, the caudolateral lung margin curves inward away from the inner rib cage.
- B (-) A thin oblique line is visible in the left caudal lung field, but no widened interlobar band or wedge is seen in the visible lung fields.
- C (+) A distinct soft-tissue opacity band lies between the caudolateral lung margin and the inner rib cage on the left side of the image.

**3 · LL · +?+ → +**

- A (+) Just caudal to the cardiac silhouette, a rounded lung margin is visibly separated from the inner ventral chest wall.
- B (?) An oblique soft-tissue opacity in the mid-to-caudal lung field blends with adjacent opacity, so its fissural margins cannot be clearly traced.
- C (+) A distinct soft-tissue opacity band lies between the caudoventral lung margin and the inner chest wall, dorsal to the caudal sternum.

**3 · VD · +-+ → +**

- A (+) The caudolateral lung margin on the left side of the image is rounded and visibly set back from the inner rib margin.
- B (-) The oblique line in the left caudal lung field is thin, and neither lung field shows a clearly widened interlobar band or wedge.
- C (+) A narrow soft-tissue opacity band lies between the lung edge and the inner rib margin on the left side of the image, just cranial to the costophrenic angle.
