# Terav · Q1 и Q3 на технической выборке VetXRay

GPT-6.2 Sol и Claude Opus 5.5 · 12 кошек · 24 PNG · три повтора · 288 новых запросов. Исследовательская серия без экспертного подтверждения. Для девяти пар, включая все четыре P, нужна проверка сеанса.

Q0 — прямой вопрос о выпоте из предыдущего запуска. Q1 — оценка плевральной полости. Q3 — полное описание по 12 областям. Все три режима читают проекции раздельно. В Q1 и Q3 исправлен порядок изображений 004 и 010. Латеральность и DV/VD по таблице независимо не подтверждены.

Извлечение по тексту отчётов до сопоставления с метками, без раскрытия имени провайдера и случая при разборе фрагментов. Оценка ассистента, без независимого рентгенолога. «+» означает утверждение или наиболее вероятный выпот, «−» — явное отрицание или описание нормальной плевры, «?» — сомнение, «x» — невозможность оценки или пропуск. Общая оговорка о чувствительности не меняет явного отрицания. При объединении двух снимков приоритет у положительного ответа, далее сомнение. Для отрицания нужны два отрицательных ответа.

P — метка выпота, N1 — другие изменения без метки выпота, N2 — без размеченных находок. Показано совпадение с меткой, а не клиническая точность.

Знак «!» обозначает технический сбой. Opus Q3, Case-011, третий повтор LL достиг лимита 3000 токенов. Этот случай исключён из расчётов с тремя повторами только для Opus Q3. Стабильны те случаи, где результат совпал во всех трёх повторах. В Q0 статус структурированный, в Q1 и Q3 он извлечён из текста.

## Что показал пилот

GPT в Q3 пропустил Case-008 и Case-010 по меткам. В Q1 Case-008 был положительным трижды, Case-010 остался сомнительным по большинству. В обоих случаях Q3 ни разу не дал положительного ответа. Opus в Q3 дал положительные ответы на Case-001 и Case-004 вопреки меткам. В Q1 остался один такой случай, Case-004. Сначала стоит проверить у эксперта эти четыре пары.

Во всех 144 сопоставлениях между моделями совпали хеши снимка и текста запроса. Новая серия оценивается в $8,02, из них GPT $1,61 и Opus $6,40. Q0 в расход не входит.

## Результаты по случаям

|Код|Метка|GPT Q0|GPT Q1|GPT Q3|Opus Q0|Opus Q1|Opus Q3|
|---|---|---|---|---|---|---|---|
|Case-001|N1|??? → ?|--- → -|--- → -|?++ → +|-?? → ?|?++ → +|
|Case-002|N1|--- → -|--- → -|--- → -|--- → -|-?- → -|--- → -|
|Case-003|N1|--- → -|--- → -|--- → -|--- → -|--- → -|--- → -|
|Case-004|N2|--- → -|--- → -|--- → -|+?? → ?|+-+ → +|+-+ → +|
|Case-005|N2|--- → -|--- → -|--- → -|--- → -|--- → -|--- → -|
|Case-006|N2|--- → -|--- → -|--- → -|--- → -|--- → -|--- → -|
|Case-007|N1|--- → -|--- → -|--- → -|--- → -|?-- → -|-?x → ?|
|Case-008|P|+++ → +|+++ → +|?-- → -|+++ → +|+++ → +|+++ → +|
|Case-009|N2|--- → -|--- → -|--- → -|?++ → +|?-+ → ?|-?? → ?|
|Case-010|P|+++ → +|??- → ?|--- → -|+++ → +|+++ → +|+++ → +|
|Case-011|P|+++ → +|+++ → +|+++ → +|+++ → +|+++ → +|++! → !|
|Case-012|P|+++ → +|+++ → +|+++ → +|+++ → +|+++ → +|+++ → +|

## Большинство

|Модель|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|Сбой|
|---|---|---|---|---|---|---|---|---|---|
|GPT|Q0|4/4|3/4|4/4|0|1|0|12|0|
|GPT|Q1|3/4|4/4|4/4|0|1|0|11|0|
|GPT|Q3|2/4|4/4|4/4|0|0|0|11|0|
|Opus|Q0|4/4|3/4|2/4|2|1|0|9|0|
|Opus|Q1|4/4|3/4|2/4|1|2|0|7|0|
|Opus|Q3|3/3|2/4|2/4|2|2|0|7|1|

## Большинство без 004 и 010

|Модель|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|Сбой|
|---|---|---|---|---|---|---|---|---|---|
|GPT|Q0|3/3|3/4|3/3|0|1|0|10|0|
|GPT|Q1|3/3|4/4|3/3|0|0|0|10|0|
|GPT|Q3|2/3|4/4|3/3|0|0|0|9|0|
|Opus|Q0|3/3|3/4|2/3|2|0|0|8|0|
|Opus|Q1|3/3|3/4|2/3|0|2|0|6|0|
|Opus|Q3|2/2|2/4|2/3|1|2|0|6|1|

## Первый повтор

|Модель|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|Сбой|
|---|---|---|---|---|---|---|---|---|---|
|GPT|Q0|4/4|3/4|4/4|0|1|0|12|0|
|GPT|Q1|3/4|4/4|4/4|0|1|0|11|0|
|GPT|Q3|2/4|4/4|4/4|0|1|0|11|0|
|Opus|Q0|4/4|3/4|2/4|1|2|0|9|0|
|Opus|Q1|4/4|3/4|2/4|1|2|0|7|0|
|Opus|Q3|4/4|3/4|3/4|1|1|0|7|0|

## Единогласно

|Модель|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|Сбой|
|---|---|---|---|---|---|---|---|---|---|
|GPT|Q0|4/4|3/4|4/4|0|1|0|12|0|
|GPT|Q1|3/4|4/4|4/4|0|1|0|11|0|
|GPT|Q3|2/4|4/4|4/4|0|1|0|11|0|
|Opus|Q0|4/4|3/4|2/4|0|3|0|9|0|
|Opus|Q1|4/4|1/4|2/4|0|5|0|7|0|
|Opus|Q3|3/3|2/4|2/4|0|4|0|7|1|

## Хотя бы одно обнаружение

|Модель|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|Сбой|
|---|---|---|---|---|---|---|---|---|---|
|GPT|Q0|4/4|3/4|4/4|0|1|0|12|0|
|GPT|Q1|3/4|4/4|4/4|0|1|0|11|0|
|GPT|Q3|2/4|4/4|4/4|0|1|0|11|0|
|Opus|Q0|4/4|3/4|2/4|3|0|0|9|0|
|Opus|Q1|4/4|1/4|2/4|2|3|0|7|0|
|Opus|Q3|3/3|2/4|2/4|2|2|0|7|1|

## Новые запросы и расход

Стоимость по ставкам стенда с запасом на запись кеша GPT. Показаны задержки одного запроса.

|Модель|Вариант|Вызовы|Вход|Выход|USD|p50, с|p95, с|
|---|---|---|---|---|---|---|---|
|GPT|Q1|72|210321|8469|0.6105|4.4|11.3|
|GPT|Q3|72|223353|44436|1.0027|12.7|16.5|
|Opus|Q1|72|308334|56261|2.3586|11.0|17.4|
|Opus|Q3|72|330654|136077|4.0442|21.6|27.9|

## Полные ответы в порядке случаев

### Case-001

**GPT · Q1 · 1 · LL · -**

> Pleural space: No visible lung lobe retraction, widened interlobar fissures, or peripheral gas lucency on the single left lateral view. The cranial pleural margins are partly obscured by the forelimbs.
> Impression: No visible pleural effusion or pneumothorax; small volumes of fluid or gas are not excluded on this single view.

**Opus · Q1 · 1 · LL · -**

> Pleural space: The lungs are well inflated and dark. The caudodorsal lung margins reach the thoracic wall and diaphragm, with no visible retraction, scalloping or rounding of lobe margins. No interlobar fissure lines are seen. The cardiac silhouette and diaphragmatic outline remain visible, with no fluid opacity effacing them. No free gas is seen between the lungs and the thoracic wall, and the heart is not elevated from the sternum. Interpretation: no visible pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate. Only one lateral view is available, so small-volume or unilateral effusion or pneumothorax cannot be excluded. The cranioventral thorax is partly superimposed by the forelimbs and the soft tissue of the cranial mediastinum and heart, which limits assessment there. A VD/DV view would be needed to exclude subtle disease.
> 
> Impression: No visible pleural space abnormality on this single lateral projection. Small-volume pleural fluid or air is not excluded.

**GPT · Q1 · 1 · DV · -**

> Pleural space: Faint, thin caudal interlobar fissure lines, most evident on the right, may reflect trace fluid or pleural thickening. No visible lung-margin retraction or peripheral gas lucency. Small pleural collections cannot be excluded on this single DV view.
> Impression: Subtle, nonspecific pleural fissure lines; no overt pleural effusion or pneumothorax.

**Opus · Q1 · 1 · DV · -**

> Pleural space: Lung margins extend to the thoracic wall bilaterally with no visible retraction from the ribs, no fissure lines, no rounding of lung borders, and no scalloping of the cardiac or diaphragmatic outlines. No free gas is seen beyond the lung margins. Interpretation: no visible change, i.e. no radiographic evidence of pleural effusion or pneumothorax on this view. Uncertainty: low to moderate. A single DV projection is less sensitive than VD or horizontal-beam views for small-volume effusion, which pools dorsally. Small effusion or minimal pneumothorax, particularly in the cranial thorax where the scapulae and soft tissues superimpose, cannot be excluded. Orthogonal views were not available.
> 
> Impression: No visible pleural abnormality on this single DV radiograph. Small-volume pleural fluid or gas is not excluded; a lateral and/or VD projection would improve assessment.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible abnormality on the left lateral view; no widened pleural fissures, lung-lobe retraction, or peripheral gas lucency. Small pleural fluid or gas collections cannot be reliably assessed on this single projection.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 2 · LL · ?**

> Pleural space: Caudodorsal lung margins extend to the costophrenic angle and diaphragm, with no visible retraction, scalloping or rounding. The cranioventral thorax is hazy, and the cardiac silhouette borders are partly indistinct, with soft tissue opacity overlying the ventral cranial thorax. Interpretation: no definite pleural effusion or pneumothorax is visible. A small-volume ventral effusion, or mediastinal fat superimposed on the ventral cranial thorax, cannot be excluded, and the forelimb positioning and soft tissue overlap limit assessment. Uncertainty: moderate; partly assessable only. Pneumothorax: no visible change. There is no gas lucency between the lung margins and the thoracic wall, and the cardiac silhouette is not elevated from the sternum. Uncertainty: low to moderate, given the single projection. Pleural fissure lines: no definite fissure lines are visible; the ventral region is unclear owing to superimposition. Impression: no definite radiographic evidence of pleural effusion or pneumothorax on this single lateral view. The cranioventral thorax is incompletely assessable, so a small-volume effusion cannot be excluded. Orthogonal views (VD/DV), with or without thoracic ultrasound, are recommended if clinically indicated.

**GPT · Q1 · 2 · DV · -**

> Pleural space: Subtle, thin caudal interlobar fissure lines are visible, without convincing lung-lobe retraction or costophrenic blunting. No visible pneumothorax or sizable effusion; the fissure lines are nonspecific, and trace fluid or mild pleural thickening cannot be distinguished on this single DV view.
> Impression: Subtle pleural fissure lines of uncertain significance; no overt pleural effusion or pneumothorax.

**Opus · Q1 · 2 · DV · -**

> Pleural space: Lung margins extend to the thoracic wall bilaterally; no visible pleural fissure lines, no retraction or scalloping of lung borders from the ribs, no rounding of the costophrenic angles, and no free gas or lung lobe separation from the wall. Interpretation: no visible pleural change. Uncertainty: moderate. A single DV projection without an orthogonal view limits assessment. Small-volume effusion or mild pneumothorax cannot be excluded, especially ventrally and in the cranial mediastinal and cardiac regions, which are partly superimposed on the spine, sternum and scapulae.
> 
> Impression: No radiographic evidence of pleural effusion, pneumothorax or pleural mass on this single DV view. Small-volume pleural disease is not excluded; a lateral projection would improve assessment.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible lung lobe retraction, widened pleural fissures, or peripheral accumulation of fluid or gas. No pleural abnormality is visible; small-volume fluid or gas cannot be excluded on this single left lateral view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this projection.

**Opus · Q1 · 3 · LL · ?**

> Pleural space: The caudodorsal lung field is well aerated, with lung margins extending to the thoracic wall and diaphragm. No retraction of lung lobes, scalloping of lung borders, widened interlobar fissure lines or free gas (pneumothorax) is evident there. The cranioventral and ventral thorax shows increased soft-tissue opacity that partially obscures the cardiac silhouette and the cranial lung. This is more likely superimposition of the forelimb, shoulder soft tissues and cranial mediastinum. A small-volume pleural effusion or cranioventral pleural or mediastinal disease cannot be excluded. Interpretation: no visible change dorsally and caudally; unclear ventrally and cranially. Uncertainty: moderate. A single lateral projection limits sensitivity for small-volume effusion and pneumothorax, and a lack of visible fluid or gas does not exclude disease. An orthogonal VD/DV view, ideally with the forelimbs fully extended cranially, is recommended. Thoracic ultrasound is an option if effusion is clinically suspected.
> Impression: No definite pleural effusion or pneumothorax on this single LL view. The cranioventral thorax is incompletely assessable, so mild pleural fluid cannot be excluded; further views are recommended.

**GPT · Q1 · 3 · DV · -**

> Pleural space: A faint, short right caudal line may represent a visible interlobar fissure. The costophrenic angles are sharp, with no visible lung-margin retraction or peripheral pleural gas. Trace fluid or gas cannot be excluded on this single DV view.
> Impression: No convincing pleural effusion or pneumothorax; equivocal thin right caudal fissure line.

**Opus · Q1 · 3 · DV · -**

> Pleural space: Lung margins extend to the thoracic wall bilaterally; no visible pleural fissure lines, no retraction of lung lobes from the wall, no scalloping of lung margins, no rounded lung lobe borders; costophrenic angles appear sharp; cardiac silhouette and diaphragmatic outline remain visible; no free gas lucency separating lung from wall (lung vascular markings reach the periphery). Interpretation: no visible pleural change (no radiographic evidence of pleural effusion or pneumothorax). Uncertainty: moderate; a single DV projection is relatively insensitive to small-volume effusion, which pools ventrally and may be masked by the cardiac silhouette and sternum; a small pneumothorax may be missed without a lateral or VD view. Cranial mediastinal/cranial thoracic pleural region is partly obscured by scapulae and superimposed soft tissue, so it is only partially assessable there. Nonvisualization does not exclude disease.
> 
> Impression: No visible pleural space abnormality on this single DV view; small-volume effusion or pneumothorax cannot be excluded. Orthogonal (right lateral ± VD) views recommended if clinically indicated.

**GPT · Q3 · 1 · LL · -**

> 1. Technique — Single left lateral view includes the thoracic inlet through the caudal costophrenic recesses. Exposure is diagnostic and inspiration is moderate. Mild obliquity and shoulder overlap limit the cranial thorax.
> 2. Thoracic wall and soft tissues — Visible contours are smooth, without focal swelling or subcutaneous gas; the cranial wall is partly obscured by the forelimbs.
> 3. Ribs, sternum, spine and shoulder girdle — No visible fracture, displacement or focal bone destruction. Mild costal cartilage mineralization is present; overlapping structures limit assessment of individual ribs and shoulders.
> 4. Diaphragm and cranial abdomen — The diaphragmatic outline is smooth and the visible costophrenic recesses are sharp. No gross abnormality in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space — No visible fissure lines, lung-margin retraction or pleural opacity to suggest effusion or pneumothorax; small volumes may not be visible on this view.
> 6. Mediastinum — No gross widening or focal contour bulge on the lateral view. Lateral displacement cannot be assessed, and individual lymph nodes are not resolved.
> 7. Trachea and major bronchi — The visible tracheal air column is patent without obvious deviation or focal narrowing. The carina and main bronchi are partly obscured by hilar superimposition.
> 8. Esophagus — No visible esophageal gas or distension. The nondistended esophagus is not separately delineated, so mural disease cannot be assessed.
> 9. Cardiac silhouette — No overt enlargement, contour bulge or displacement. Sternal contact is not obviously increased, and a narrow caudal lung lucency separates the heart from the diaphragm. Chamber-specific assessment is limited.
> 10. Great vessels and pulmonary vasculature — No gross great-vessel contour enlargement or obvious pulmonary vascular distension. Individual arteries and veins are only partly separable on this view.
> 11. Lungs — Lung volume is reasonably preserved. Mild perihilar bronchial markings are nonspecific, and cranial lung opacity is difficult to separate from shoulder overlap and dependent atelectasis. No convincing focal consolidation, discrete nodule or mass in the assessable lung.
> 12. Incidental findings and devices — No visible implanted or external device and no additional incidental finding on this view.
> 
> Impression: Mild nonspecific perihilar bronchial prominence. No overt cardiomegaly, pleural disease or focal pulmonary lesion on this single view. Cranial lung assessment is limited; nonvisualization does not exclude disease.

**Opus · Q3 · 1 · LL · ?**

> 1. Technical quality: Single right/left lateral projection with no orthogonal view, so lesions cannot be localized or lateralized. Rotation is mild at most; rib heads are roughly superimposed. Inspiration is moderate, with the caudodorsal lung extending to about T12–T13. Exposure is adequate for the lungs and slightly underpenetrated ventrally. The forelimbs are incompletely extended, so the humeri and scapulae overlie the cranial thorax, limiting assessment of the cranial mediastinum and cranioventral lung. The field of view includes the caudal cervical region to the cranial abdomen. Uncertainty is moderate.
> 2. Thoracic wall and soft tissues: Subcutaneous and intra-abdominal fat is abundant (overconditioned). No visible gas, mass or wall defect. Uncertainty is low.
> 3. Skeleton: No visible change in the vertebrae, ribs, sternebrae, scapulae or humeri. Mild sternal and vertebral irregularities are not assessable in detail. No visible fracture or lysis. Uncertainty is low to moderate.
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic contour is visible caudodorsally. Ventrally, the diaphragm–cardiac interface is partly effaced by soft tissue opacity, so it is unclear there. The stomach contains gas and ingesta, which appears normal. Liver size is not reliably assessable. Uncertainty is moderate.
> 5. Pleural space: No visible pneumothorax. Ventral lung margins appear indistinct and possibly separated from the sternum, with soft tissue opacity in the ventral thorax. This raises possible mild to moderate pleural effusion, but there are no definite interlobar fissure lines. It is unclear and needs a VD/DV view or ultrasound. Uncertainty is high.
> 6. Mediastinum: The cranial mediastinum is partly obscured by superimposed limbs and soft tissue, so it is not assessable. A cranial mediastinal mass cannot be excluded. Lymph nodes (sternal, tracheobronchial) are not separately identified and not assessable. Uncertainty is high.
> 7. Trachea: The trachea is gas-filled with a normal visible lumen. It runs nearly parallel to the spine and appears dorsally displaced caudally. This is consistent with an enlarged cardiac silhouette or a ventral or cranial mediastinal mass effect. The carina and main bronchi are poorly defined. Uncertainty is moderate.
> 8. Esophagus: Not visible; no gas dilation. Not assessable beyond that.
> 9. Cardiac silhouette: Margins are poorly defined and partly effaced. There is a broad soft tissue opacity in the mid to ventral thorax, with increased sternal contact suspected. Cardiomegaly is suspected but cannot be confirmed because of border effacement, possible fluid and the single view. Uncertainty is high.
> 10. Vessels: The caudal vena cava is faintly visible. The aorta is partly seen. Pulmonary arteries and veins are not reliably assessable because of perihilar opacity. Uncertainty is high.
> 11. Lungs: Caudodorsal and cranioventral lung fields are aerated with a visible interstitial-bronchial marking pattern. Ill-defined, patchy interstitial to alveolar opacity is present in the perihilar and ventral mid-thorax, effacing cardiac margins. Differentials:
> - cardiogenic edema, which is typical patchy in cats
> - pleural fluid summation
> - pneumonia
> - haemorrhage or neoplasia
> No discrete nodule is identified, but small nodules cannot be excluded. Uncertainty is moderate to high.
> 12. Incidental and devices: No devices. Obesity noted.
> Impression: Poorly defined, suspected enlarged cardiac silhouette with dorsal tracheal displacement. There is patchy perihilar/ventral pulmonary opacity and possible pleural effusion. This pattern is most suggestive of feline cardiac disease with possible congestive heart failure. Differentials are a mediastinal mass or other pulmonary or pleural disease. Findings are limited by a single view and limb superimposition. Recommend orthogonal VD/DV views and thoracic/cardiac ultrasound (echocardiography, pleural fluid check).

**GPT · Q3 · 1 · DV · -**

> 1. Technique — Single DV view includes the entire thorax and part of the cranial abdomen. Mild rotation; inspiration and exposure are adequate.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; deep soft tissues are partly obscured by superimposition.
> 3. Skeleton — No visible displaced fracture or focal destructive lesion in the ribs, vertebrae or included shoulder girdle. The sternum is superimposed on the spine and not reliably assessed.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contour is intact where visible, with sharp costophrenic angles. A small left cranial abdominal gas pocket likely represents gastric gas; the abdomen is incompletely included.
> 5. Pleural space — Lungs extend to the chest wall without visible retraction. Fine caudal linear opacities may be fissural; no visible pneumothorax or appreciable pleural effusion.
> 6. Mediastinum — No gross widening, shift or discrete mass contour. Individual lymph nodes are not resolved, so enlargement cannot be excluded.
> 7. Trachea and main bronchi — Visible trachea is near midline without obvious focal narrowing. The carina and main bronchial lumina are partly obscured and not fully assessed.
> 8. Esophagus — Not separately delineated; no visible gas or fluid distention or adjacent mass effect. The esophageal wall and lumen are otherwise not assessable.
> 9. Cardiac silhouette — Smooth, near midline and not overtly enlarged on DV. Sternal and diaphragmatic contact cannot be reliably assessed on this projection.
> 10. Great and pulmonary vessels — Visible pulmonary vessels taper without obvious arterial or venous enlargement. The great vessels are not separately delineated well enough for caliber assessment.
> 11. Lungs — Well expanded, with mildly prominent perihilar bronchial to bronchointerstitial markings. No visible focal consolidation or discrete nodule; subtle lesions may be obscured on this single view.
> 12. Incidental findings and devices — No visible implanted device, tube or radiopaque foreign body; no other definite incidental finding.
> Impression — Mild, nonspecific perihilar bronchial to bronchointerstitial prominence. No visible focal consolidation, pleural effusion, pneumothorax or overt cardiomegaly. A single DV view does not exclude occult disease.

**Opus · Q3 · 1 · DV · -**

> FELINE THORAX – single DV projection, no history. Single-view study: lateral views are needed for complete assessment. Not seeing a finding does not exclude disease.
> 
> 1. Technical: Diagnostic. Spine is superimposed on the sternum, with minimal rotation at most. Inspiration is deep to possibly excessive, with the diaphragm projecting caudally at about T11–T12. Exposure is adequate, though soft tissues are slightly dark peripherally. The field covers the thoracic inlet to the cranial abdomen, with the shoulders included. Uncertainty: low.
> 
> 2. Thoracic wall and soft tissues: Abundant subcutaneous and intrathoracic-wall fat, consistent with overweight body condition. No visible swelling, gas or mineralization. No visible change. Uncertainty: low.
> 
> 3. Skeleton: Ribs, visible vertebrae, scapulae and humeri show no visible fracture or lysis. Focal mineral opacities at the cranial costochondral junctions are consistent with age-related costal cartilage mineralization (incidental). The sternum is superimposed on the spine and cannot be assessed on this view. Uncertainty: low for ribs; sternum not assessable.
> 
> 4. Diaphragm and cranial abdomen: Diaphragmatic outline is smooth and continuous. Domes are caudally positioned and mildly flattened, with sharp costophrenic angles. The gas-filled gastric fundus lies left in normal position. Hepatic margin is unremarkable. Interpretation: deep inspiration versus mild hyperinflation. Uncertainty: moderate.
> 
> 5. Pleural space: Lung margins contact the thoracic wall. No visible fissure lines, retraction, pleural fluid or pneumothorax. No visible change. Small-volume effusion cannot be excluded on a DV alone. Uncertainty: low–moderate.
> 
> 6. Mediastinum: Normal width for body condition. Fat widens the cranial mediastinum mildly, which is within expected limits. Mediastinum is midline. Lymph nodes are not individually visible. No visible mass, but the cranial mediastinum is partly superimposed on the spine. Uncertainty: moderate.
> 
> 7. Trachea: Largely superimposed on the spine. The lumen, carina and main bronchi cannot be adequately assessed. Not assessable.
> 
> 8. Esophagus: Not visualized; no gas-dilated esophagus evident. Not assessable on a DV view.
> 
> 9. Cardiac silhouette: Relatively narrow and elongated, positioned mostly left of midline. The left border is smooth, from about the 4th to the 8th intercostal space. The right border is largely superimposed on the spine. No visible enlargement or &#x27;valentine&#x27; shape. The heart may appear small; this likely reflects deep inspiration and posture, but hypovolemia cannot be excluded. Uncertainty: moderate; size needs a lateral view or VHS.
> 
> 10. Great vessels and pulmonary vessels: Aortic arch is not prominent. Caudal lobar arteries and veins are faintly visible, thin and of similar size, with no visible enlargement. Cranial lobar vessels are not assessable on DV. Uncertainty: moderate.
> 
> 11. Lungs: Volume is large, with deep inspiration or possible mild hyperinflation. Opacity is generally normal to hyperlucent. There is a faint, mild bronchial or interstitial marking in the caudal lung fields, of equivocal significance for this projection and body condition. No alveolar pattern, nodule or mass is seen. Superimposed regions (paraspinal and perihilar) are not fully assessable. Uncertainty: moderate; feline lower airway disease cannot be confirmed or excluded.
> 
> 12. Incidental findings and devices: No devices. Costal cartilage mineralization. Obese body condition.
> 
> IMPRESSION:
> - No definitive thoracic abnormality on this single DV view.
> - Large lung volume with caudal, flattened diaphragm: deep inspiration versus mild hyperinflation. Hyperinflation can occur with feline lower airway disease, but there is no convincing bronchial pattern.
> - Cardiac silhouette is not enlarged and may appear relatively small; interpret with clinical hydration and volume status.
> - Trachea, esophagus, sternum and superimposed regions are not assessable.
> - Recommend right and left lateral views for complete evaluation.

**GPT · Q3 · 2 · LL · -**

> 1. Technique — Single left lateral (LL) view. The thorax is included from inlet to diaphragm; rib-head offset indicates rotation, and the shoulders obscure the cranial thorax. Exposure is adequate; inspiration appears mildly shallow.
> 2. Thoracic wall and soft tissues — Visible soft-tissue contours are smooth, without focal swelling or subcutaneous gas; the two sides overlap on LL.
> 3. Skeleton — No visible displaced fracture or aggressive osseous lesion in the ribs, sternum, thoracic vertebrae or included shoulder girdle; overlap limits assessment of subtle lesions.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contour is smooth and the visible caudodorsal costophrenic recess is sharp. Gas and ingesta are present in the partially included stomach; the remainder of the abdomen is not assessed.
> 5. Pleura — No visible pleural fluid, gas, widened fissures or lung-margin retraction from the chest wall on LL; small volumes may be occult.
> 6. Mediastinum — No gross contour expansion or visible nodal enlargement. Transverse width and lateral position are not assessable on LL, and individual nodes are not reliably delineated.
> 7. Trachea and main bronchi — The visible tracheal air column follows the expected course without obvious focal narrowing; the carina and main bronchi are only partly delineated by this view.
> 8. Esophagus — Not separately delineated; no visible gas or fluid distension or adjacent mass effect. The esophageal wall is not assessable.
> 9. Cardiac silhouette — Smooth and ovoid, without convincing enlargement or displacement; ventral sternal contact is not clearly increased. Rotation limits chamber-specific assessment.
> 10. Great and pulmonary vessels — Visible caudal pulmonary vessels taper without convincing enlargement; individual artery–vein pairs and great-vessel contours are incompletely separated on LL.
> 11. Lungs — Mildly reduced expansion with subtle perihilar bronchial markings; mild airway change is possible, but shallow inspiration and superimposition limit confidence. No discrete nodule or focal alveolar consolidation is visible; the cranial lungs are partly obscured.
> 12. Incidental findings and devices — Mild costal cartilage mineralization; no radiopaque device is visible.
> 
> Impression — Equivocal mild perihilar bronchial prominence on a rotated, mildly shallow LL view. No convincing cardiomegaly, pleural abnormality or focal pulmonary consolidation. Nonvisualization on a single projection does not exclude disease.

**Opus · Q3 · 2 · LL · +**

> 1. Technical quality: Single right/left lateral (side not identifiable). Exposure is adequate. Mild obliquity cannot be excluded. Inspiration appears moderate. The forelimbs are not fully drawn cranially, so the humeri and scapulae superimpose the cranial thorax, and the neck is flexed. The field includes the caudal skull to the mid-abdomen. Cranioventral thorax assessment is limited.
> 2. Thoracic wall and soft tissues: No visible change. No swelling, gas or mineralization is seen. Limb superimposition limits cranial assessment; moderate confidence.
> 3. Skeleton: Ribs, sternebrae, vertebrae and the included shoulder girdle show no visible fracture or lysis. Mild spondylosis is not clearly present. The cranial ribs are partly obscured; moderate confidence.
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic crus is visible. The ventral diaphragmatic outline is effaced by ventral thoracic soft-tissue opacity, so it is not assessable. The stomach is moderately gas- and ingesta-filled, which is likely normal. The liver margin is partly effaced.
> 5. Pleural space: Visible abnormality. There is a homogeneous soft-tissue opacity in the ventral thorax. The ventral lung margins appear retracted from the sternum and rounded. Ill-defined fissure-like lines are present. This is consistent with pleural effusion, likely moderate. Differentials include fluid type (unknown) and pleural or mediastinal mass. Moderate confidence.
> 6. Mediastinum: Suspected abnormality. There is increased soft-tissue opacity in the cranioventral thorax, ventral to the trachea, which is not separable from the heart. This raises suspicion of a cranial mediastinal mass (lymphoma, thymoma) versus effusion summation. Lymph nodes are not assessable. Uncertain; an orthogonal view and ultrasound are needed.
> 7. Trachea: The intrathoracic trachea appears dorsally displaced, running close and nearly parallel to the spine. This supports a cranial mediastinal or cardiac mass effect, or effusion. The lumen is grossly patent. The carina and main bronchi are poorly seen; moderate confidence.
> 8. Esophagus: Not specifically identified. No clear gas or fluid dilation is visible. Assessment is limited by superimposition; low confidence.
> 9. Cardiac silhouette: Not assessable. The margins are effaced by ventral pleural fluid or mediastinal opacity. Size and shape cannot be determined, and cardiomegaly is not excluded.
> 10. Great vessels and pulmonary vessels: The aorta is partly visible dorsally. The caudal vena cava and caudal lobar vessels are poorly defined. The pulmonary arteries and veins are not reliably assessable.
> 11. Lungs: The caudodorsal lung is aerated with a mild bronchial/interstitial pattern, of uncertain significance in a cat (possible bronchial disease vs age). The ventral and cranial lung is reduced in volume and partly effaced, which is likely compressive from effusion. Concurrent consolidation or mass cannot be excluded. No discrete nodule is seen in the visible lung, but nonvisualization does not exclude disease.
> 12. Incidental changes and devices: No devices. No other incidental findings.
> Impression: Findings are suggestive of moderate pleural effusion with dorsal tracheal displacement and cranioventral soft-tissue opacity. A cranial mediastinal mass is a concern, versus cardiomegaly or effusion alone. The cardiac silhouette, ventral lung and mediastinum are not assessable. Recommend thoracic ultrasound, thoracocentesis with fluid analysis, orthogonal (DV/VD) and post-drainage radiographs, and echocardiography.

**GPT · Q3 · 2 · DV · -**

> 1. Technique — Single DV view with mild cranial rotation, good lung expansion and adequate exposure; the entire thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas on the DV view.
> 3. Skeleton — No visible displaced rib fracture or gross lesion in the included vertebrae or scapulae; the sternum is largely obscured by spinal superimposition.
> 4. Diaphragm and cranial abdomen — Diaphragmatic margins are smooth and costophrenic angles sharp. A small gastric gas pocket is visible; the remainder of the abdomen is incompletely assessed.
> 5. Pleural space — Thin caudal linear opacities may represent fissure lines. No visible lung-margin retraction or costophrenic blunting to suggest pneumothorax or appreciable effusion.
> 6. Mediastinum — No visible widening, shift or focal contour bulge. Individual lymph nodes are not resolved; enlargement cannot be excluded.
> 7. Trachea and main bronchi — The visible trachea is near midline without gross narrowing; the carina and main bronchial lumina are not adequately resolved.
> 8. Esophagus — Not separately delineated. No visible gas dilation or radiopaque foreign body; nondistended esophageal disease cannot be assessed.
> 9. Cardiac silhouette — Smooth, slender silhouette with the apex left of midline and no overt enlargement on DV; sternal contact and chamber-specific size are not reliably assessed.
> 10. Great and pulmonary vessels — Visible pulmonary vessels taper without obvious enlargement; artery–vein comparison and great-vessel contours are limited by superimposition.
> 11. Lungs — Well expanded, with mild bilateral perihilar bronchial markings. No definite focal consolidation or discrete mass; subtle lesions may be obscured on this single view.
> 12. Incidental findings and devices — No additional incidental abnormality or implanted device is visible.
> Impression — Mild nonspecific bronchial pattern. No overt cardiomegaly or appreciable pleural effusion on this single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · DV · -**

> Feline thorax, single DV projection, no history. All findings are limited by having only one view.
> 
> 1. Technical quality: The spine is superimposed on the sternum with no relevant rotation. Inspiration is good, possibly generous, with lungs reaching about the 11th–12th intercostal space. Exposure is adequate. The field of view covers the thoracic inlet to the cranial abdomen, with the scapulae superimposed on the cranial thorax. Overall diagnostic, but with a single view the ventral and dorsal thorax and silhouette assessment are limited.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and axillary fat is moderate to abundant, consistent with good to overweight body condition. No visible change otherwise: no emphysema, mass or swelling.
> 
> 3. Skeleton: Small round mineral opacities at several costochondral junctions, bilaterally near the scapulae, most likely costal cartilage mineralisation, an incidental finding. No visible change in the ribs, vertebrae or shoulder girdle. The sternum is superimposed on the spine and cannot be assessed.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and continuous. The costophrenic angles are sharp. Mild flattening or caudal position is equivocal and may be inspiratory. Gas is seen in the gastric fundus on the left, which is normal. Liver margins are not specifically assessable.
> 
> 5. Pleural space: Lung margins reach the chest wall, with no fissure lines, retraction or pleural fluid or gas evident. No visible change. A small volume of effusion cannot be excluded on one view.
> 
> 6. Mediastinum: The mediastinum is midline and of normal width, with no widening. Sternal, cranial mediastinal and tracheobronchial lymph nodes are not visualised and cannot be assessed; this does not exclude enlargement.
> 
> 7. Trachea: The trachea is largely superimposed on the spine. Course, lumen and carina are not reliably assessable on DV. No deviation is evident.
> 
> 8. Esophagus: Not visualised. There is no gas dilation, but the oesophagus cannot otherwise be assessed.
> 
> 9. Cardiac silhouette: The heart is elongated, oval and slightly left of midline, with a smooth margin. Width appears within normal limits, with no focal bulge such as left auricular or valentine shape. Positional left shift is likely. Mild chamber enlargement cannot be excluded without a lateral view or echocardiography.
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar arteries and veins are partly visible, with no obvious enlargement or tortuosity. The aorta and cranial lobar vessels are not separately assessable. Overall uncertain or normal.
> 
> 11. Lungs: Volume is good. There is a mild, equivocal increase in bronchial or interstitial markings, mainly in the caudal lobes, of uncertain significance; it may be age-related or reflect mild lower airway disease. No alveolar pattern, nodule or mass is seen. Small nodules may be hidden by superimposed heart, spine and scapulae.
> 
> 12. Incidental findings and devices: Costal cartilage mineralisation and moderate body fat. No devices.
> 
> Impression: There is no major thoracic abnormality on this single DV view. Equivocal findings are a mild bronchial or interstitial pattern and possible mild hyperinflation, so feline lower airway disease cannot be excluded. The cardiac silhouette appears within normal limits. Costal cartilage mineralisation is incidental. Orthogonal lateral views are recommended for a complete assessment.

**GPT · Q3 · 3 · LL · -**

> 1. Technique — Single left lateral (LL) view includes the entire thorax and part of the cranial abdomen. Exposure is adequate and inspiration is fair. Incomplete rib superimposition indicates mild rotation; the forelimbs partly obscure the cranial thorax.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the cranial chest wall is partly obscured by the shoulders.
> 3. Skeleton — No visible displaced fracture or aggressive bone lesion in the ribs, sternum, vertebrae or included shoulder girdle; overlap limits assessment of subtle lesions.
> 4. Diaphragm and cranial abdomen — The visible diaphragmatic contour is smooth and the caudodorsal costophrenic recess is sharp. Gas and ingesta are present in the partly included stomach; the abdomen is not fully assessable.
> 5. Pleural space — No visible fissure widening, lung retraction or pleural gas line to suggest effusion or pneumothorax; small volumes may not be visible on this view.
> 6. Mediastinum and lymph nodes — No gross contour bulge or displacement of visible mediastinal structures. Transverse width and lateral position cannot be assessed on LL; individual lymph nodes are not resolved.
> 7. Trachea and main bronchi — The visible tracheal air column follows the expected course without obvious focal narrowing; the carina and main bronchi are only partly delineated.
> 8. Esophagus — Not separately delineated. No visible gas or soft-tissue distension along its expected course; nondistending disease cannot be assessed.
> 9. Cardiac silhouette — Smooth contour, expected position and sternal contact, and no overt enlargement on LL. Chamber-specific size and transverse dimensions are not reliably assessed.
> 10. Great and pulmonary vessels — No gross enlargement of the visible great-vessel contours or caudal pulmonary vessels; hilar overlap limits separate assessment of arteries and veins.
> 11. Lungs — Fairly expanded, with mild perihilar bronchial prominence and slight cranial opacity where the shoulders overlap. No discrete nodule, focal consolidation or lobar collapse is visible; subtle disease in the superimposed or dependent lung cannot be excluded.
> 12. Incidental findings and devices — Mild costal cartilage mineralization; no radiopaque device is visible.
> 
> Impression: Mild nonspecific perihilar bronchial prominence. No focal pulmonary lesion, pleural abnormality or overt cardiac enlargement identified on this single LL view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · +**

> Feline thorax, single right/left lateral (LL) view; no history. Findings are limited by the single projection, and nonvisualization does not exclude disease.
> 
> 1. Technical: Exposure adequate. Field includes the caudal cervical region to the cranial abdomen. Mild rotation is possible (rib heads not perfectly superimposed). Forelimbs are only partly extended, so the cranial thorax overlaps the brachium. Inspiration is moderate to good, with the caudodorsal lung well aerated. Moderate confidence.
> 
> 2. Thoracic wall and soft tissues: No visible change. No swelling, gas or mineralisation seen. High confidence.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture or lytic or proliferative lesion. Sternebrae are aligned, with possible mild sternal segment malalignment (common, likely incidental). The cranial thoracic skeleton is partly obscured by the forelimbs. Moderate confidence.
> 
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic crura are smoothly outlined. The ventral diaphragm and cupula are effaced by ventral thoracic soft tissue opacity, so they are partly not assessable. The stomach contains gas and ingesta. Hepatic margin is not clearly assessable. Moderate confidence.
> 
> 5. Pleural space: Abnormal. Homogeneous fluid/soft tissue opacity fills the ventral thorax. Ventral lung margins appear retracted and rounded away from the sternum, and the cardiac and diaphragmatic outlines are effaced. Probable interlobar fissure lines are present. This is consistent with pleural effusion; a mass component cannot be excluded. Moderate confidence.
> 
> 6. Mediastinum: The cranial mediastinum is diffusely soft tissue opaque, with no aerated cranioventral lung. The trachea appears dorsally displaced toward the spine. These findings raise suspicion of a cranial mediastinal mass (e.g., lymphoma or thymoma) or mediastinal fluid. Sternal and tracheobronchial lymph nodes are not assessable. Low to moderate confidence.
> 
> 7. Trachea: Lumen is patent where visible. The course is dorsally displaced and approaches the spine in the cranial thorax. Carina and main bronchi are poorly defined because of superimposed opacity. Moderate confidence.
> 
> 8. Esophagus: Not distinctly visible. A possible small gas lucency dorsal to the trachea is probably physiologic. No megaesophagus identified. Low confidence.
> 
> 9. Cardiac silhouette: Size, shape and contact surfaces are not assessable; borders are effaced by pleural and/or mediastinal opacity. Cardiomegaly cannot be confirmed or excluded.
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar vessels are visible dorsally with no obvious enlargement. Aorta, caudal vena cava and cranial lobar vessels are not reliably assessable. Low confidence.
> 
> 11. Lungs: The caudodorsal lung is aerated with a mild bronchointerstitial pattern, which may be normal for a cat or mild airway disease (low confidence). The cranioventral and ventral lung is reduced in volume or not aerated, likely from compression or atelectasis by fluid or mass. Underlying consolidation or a nodule cannot be excluded in this region. No focal lesion is seen in the aerated lung.
> 
> 12. Incidental findings and devices: No devices. No other incidental findings.
> 
> IMPRESSION: Ventral thoracic fluid/soft tissue opacity with retracted lung margins and effaced cardiac silhouette, most consistent with pleural effusion. Dorsal tracheal displacement and cranial mediastinal opacity raise concern for a cranial mediastinal mass, though cardiomegaly/effusion cannot be excluded. Cardiac size is not assessable. Recommend an orthogonal (DV/VD) view, thoracic ultrasound, and thoracocentesis with fluid analysis, then repeat radiographs after drainage.

**GPT · Q3 · 3 · DV · -**

> 1. Technique — Single DV view with mild rotation, adequate inspiration and exposure; the entire thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues — No visible focal swelling, mass, or subcutaneous gas on this view.
> 3. Skeleton — No visible displaced rib fracture or aggressive bone lesion in the included ribs, vertebrae, or shoulder girdle; the sternum is largely obscured by vertebral overlap.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contours are smooth and the costophrenic angles remain sharp. A small gastric gas bubble is visible; the cranial abdomen is only partly assessed.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction or costophrenic blunting. A few thin caudal lines are nonspecific (vessels versus fissures); no visible pneumothorax or pleural effusion.
> 6. Mediastinum and lymph nodes — No visible widening, shift, or focal contour bulge. Individual lymph nodes are not resolved and cannot be assessed directly.
> 7. Trachea and main bronchi — The visible trachea is near midline without gross narrowing; the carina and main bronchial lumina are not well resolved owing to superimposition.
> 8. Esophagus — Not separately visible; no gas dilation or radiopaque foreign body is seen along its expected course. The esophageal wall cannot be assessed.
> 9. Heart — Smooth, slightly left-of-midline silhouette without overt enlargement or abnormal diaphragmatic contact. Sternal contact and individual chamber size are not reliably assessed on DV alone.
> 10. Vessels — Visible pulmonary branches taper without gross enlargement; artery–vein comparison and the great-vessel origins are limited by superimposition.
> 11. Lungs — Well expanded, with mild bilateral perihilar bronchial markings. No convincing focal consolidation, discrete nodule, or lobar volume loss on this view.
> 12. Incidental findings and devices — No other visible incidental abnormality or implanted device in the field.
> 
> Impression — Mild nonspecific bronchial prominence. No visible focal airspace disease, pleural effusion, pneumothorax, or overt cardiomegaly. This single DV view does not exclude subtle or superimposed disease.

**Opus · Q3 · 3 · DV · -**

> Feline thorax, single DV projection, no history. All findings are limited by the lack of an orthogonal (lateral) view.
> 
> 1. Technical: DV projection with the L marker on the image right. Mild rotation is possible because the spine projects slightly right of midline over the caudal thorax; the sternum cannot be confirmed superimposed. Inspiration is adequate, with lungs reaching about the 10th-11th rib space and a flattened diaphragm. Exposure is adequate. The field of view includes the thoracic inlet through the cranial abdomen, but the cranial thoracic inlet and the lateral right body wall are partially truncated. Quality is diagnostic, with moderate limitation.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and body wall soft tissues are symmetric and moderately abundant. There is no visible gas, mass or mineralization, so no visible change.
> 
> 3. Skeleton: Ribs, thoracic vertebrae, scapulae and the proximal humeri are visible. No visible fracture, lysis or proliferation. Costochondral junction mineralization is consistent with normal or age-related change. The sternum is superimposed on the spine and cannot be assessed.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic cupula is smooth and continuous. The costophrenic angles are sharp. Gas in the gastric fundus lies left of midline, which is normal. The liver is not assessable for size on this view. No visible change.
> 
> 5. Pleural space: Lung margins contact the thoracic wall. There are no visible fissure lines, retraction or pleural gas. No visible change, but a small volume of effusion or pneumothorax cannot be excluded on a single DV.
> 
> 6. Mediastinum: The cranial mediastinum is not widened and its contours are smooth. There is no visible shift. Sternal and tracheobronchial lymph nodes cannot be assessed on DV; no visible change otherwise.
> 
> 7. Trachea: The tracheal lumen is largely superimposed on the spine. The carina and main bronchi are poorly seen. This region is not reliably assessable.
> 
> 8. Esophagus: Not visualized and not distended with gas. No visible change, but non-visualization does not exclude disease.
> 
> 9. Cardiac silhouette: Normal feline elongated, oblique shape, with the apex to the left. Width appears within normal limits relative to the thorax (estimated under about 2/3 of thoracic width). There is no rounding or valentine shape and no visible change. Mild enlargement cannot be excluded without lateral views or vertebral heart score.
> 
> 10. Vessels: The caudal lobar arteries and veins are visible crossing the 9th-10th ribs and appear similar in size, not exceeding rib width. The aortic arch is not prominent and the caudal vena cava is not distinct. No visible change, with moderate uncertainty.
> 
> 11. Lungs: Inflation is good. There is a mild diffuse fine interstitial-to-bronchial pattern, most noticeable in the caudal fields. This is likely within normal limits given the projection, but mild bronchial disease (e.g., feline asthma) is uncertain. There is no alveolar pattern and no visible nodule or mass. Small nodules, and lesions hidden by the heart or spine, cannot be excluded.
> 
> 12. Incidental findings and devices: No devices. Costal cartilage mineralization is incidental.
> 
> Impression: No definite thoracic abnormality on this single DV projection. The cardiac silhouette and pulmonary vasculature show no visible change. A possible mild bronchointerstitial pattern is equivocal. The trachea, sternum, lymph nodes and esophagus are not assessable. Recommend right and left lateral views for complete evaluation.

### Case-002

**GPT · Q1 · 1 · LL · -**

> Pleural space (LL): No visible pleural abnormality; no widened pleural fissures, lung lobe retraction, or peripheral gas lucency. The cranial pleural margin is partly obscured by the forelimbs.
> Impression: No visible pleural effusion or pneumothorax. Small volumes of pleural fluid or gas cannot be excluded on this single view.

**Opus · Q1 · 1 · LL · -**

> Projection: single lateral (LL) feline thorax; no orthogonal view, so laterality and small-volume changes are limited.
> 
> Pleural space: Lung margins extend to the thoracic wall dorsally and caudodorsally, with no visible retraction, scalloping, or rounded lobe borders. No interlobar fissure lines, no ventral fluid opacity effacing the cardiac silhouette or sternum, and no free gas outlining a retracted lung or elevating the heart. Interpretation: no visible pleural effusion or pneumothorax. Uncertainty: low to moderate. Small-volume effusion or pneumothorax, especially ventrally or unilaterally, cannot be excluded on one lateral view. The ventral cardiac and sternal region is partly obscured by superimposed soft tissue and the forelimb, so this zone is only partly assessable.
> 
> Pleural/extrapleural masses: No discrete pleural-based or extrapleural soft-tissue opacity is visible along the ribs or diaphragm. Interpretation: no visible change. Uncertainty: moderate, because small lesions may be hidden by superimposition.
> 
> Diaphragm/pleural reflections: The diaphragmatic contour is smooth and continuous, and the costophrenic region is clear. Interpretation: no visible change. Uncertainty: low.
> 
> Impression: No radiographic evidence of pleural effusion, pneumothorax, or pleural mass on this single lateral projection. Small-volume or unilateral pleural disease cannot be excluded. An orthogonal (VD/DV) view would be needed to complete the assessment if clinically indicated.

**GPT · Q1 · 1 · DV · -**

> Pleural space: No visible abnormality on the single DV view; the costophrenic angles are sharp, with no widened pleural fissures or lung margin retraction. Small volumes of pleural fluid or air cannot be excluded on this view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on the provided projection.

**Opus · Q1 · 1 · DV · -**

> Pleural space (DV): Lung margins appear to reach the thoracic wall bilaterally. There are no visible interlobar fissure lines, no lung lobe retraction or rounded lobe margins, no scalloping along the mediastinum, and no gas lucency without vascular markings. The costophrenic recesses look sharp and the diaphragmatic outline is clearly defined. Interpretation: no visible pleural change, meaning no radiographic evidence of pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate. This is a single DV projection. Small volumes of fluid pool ventrally and may only blur the cardiac or mediastinal margins, and the cardiac silhouette is not sharply delineated on this view (possibly summation or positioning). Small-volume effusion, minimal pneumothorax and subtle pleural thickening therefore cannot be excluded. Nonvisualization does not exclude disease. Orthogonal lateral views would be needed for full assessment.
> 
> Impression: No visible pleural space abnormality on this single DV view. Small-volume pleural disease is not excluded.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible lung lobe retraction, widened pleural fissures, or peripheral gas or fluid. The cranial pleural margins are partly obscured by the forelimbs on this single left lateral view.
> Impression: No visible pleural effusion or pneumothorax; small volumes of fluid or gas are not excluded.

**Opus · Q1 · 2 · LL · ?**

> Pleural space (LL, single view): Dorsal and caudodorsal lung margins extend to the thoracic wall and diaphragm without retraction, and no gas lucency lacking vascular markings is seen. The cardiac silhouette is not elevated from the sternum. Interpretation: no visible pneumothorax and no visible large-volume effusion. Ventral thorax: the cardiac and sternal-adjacent margins are mildly indistinct, with soft tissue opacity in the ventral thorax, but no definite interlobar fissure lines, lobar rounding or scalloping is seen. Interpretation: unclear; this may be superimposition or summation, but a small-volume pleural effusion cannot be excluded (moderate uncertainty). Pleural masses or thickening: no visible change, low-moderate confidence. A single lateral view limits evaluation of lateralised or small-volume disease. Nonvisualisation does not exclude pleural disease.
> Impression: No radiographic evidence of pneumothorax or substantial pleural effusion. Mild ventral thoracic indistinctness is equivocal and cannot exclude a small effusion. Orthogonal (VD/DV) and opposite lateral views, or thoracic ultrasound, are recommended if clinically indicated.

**GPT · Q1 · 2 · DV · -**

> Pleural space: No visible abnormality on the DV view. The costophrenic angles are sharp, with no widened pleural fissures, lung margin retraction, or peripheral gas lucency. Trace pleural fluid or gas cannot be excluded on this single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 2 · DV · -**

> Pleural space (DV view): Lung margins reach the thoracic wall bilaterally, and pulmonary vascular markings extend to the periphery. No pleural fissure lines, lung lobe retraction, rounded lobe margins, free gas lucency or pleural fluid opacity are seen, and the costophrenic angles appear sharp. Interpretation: no visible pleural change. Uncertainty: moderate. The cranial thorax is superimposed by scapulae and forelimb soft tissues and is only partly assessable there. The cardiac silhouette is indistinct, so the mediastinal and cardiac borders cannot be fully evaluated. A single DV projection without orthogonal views may miss small-volume effusion or pneumothorax, so nonvisualization does not exclude them.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this DV view. Assessment is limited cranially and by the single projection; orthogonal views are recommended if clinically indicated.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible lung lobe retraction, widened pleural fissures, or peripheral gas lucency to suggest pleural effusion or pneumothorax. Trace fluid or gas cannot be reliably assessed on this single left lateral view.
> Impression: No visible pleural abnormality; small-volume effusion or pneumothorax is not excluded.

**Opus · Q1 · 3 · LL · -**

> Pleural space: Lung margins reach the thoracic wall dorsally and ventrally and contact the diaphragm. No interlobar fissure lines, scalloping of lung borders, lobar retraction or rounding are seen. The cardiac silhouette contacts the sternum without dorsal elevation, and no gas lucency without vascular markings is present. Interpretation: no visible pleural change, with no radiographic evidence of pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate. With only one lateral projection, a small-volume effusion, a small or unilateral pneumothorax, or a subtle pleural lesion cannot be excluded, because nonvisualization does not exclude disease. An orthogonal VD/DV view, ideally with the opposite lateral view, would improve assessment.
> 
> Impression: No visible pleural space abnormality on this single lateral view. Mild pleural disease is not excluded.

**GPT · Q1 · 3 · DV · -**

> Pleural space: Lung margins extend to the thoracic wall and costophrenic angles remain sharp, with no visible lung retraction, pleural fissure widening, or peripheral fluid opacity. Small or localized pleural abnormalities cannot be excluded on this single DV view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this projection.

**Opus · Q1 · 3 · DV · -**

> Pleural space (DV view only): Lung margins reach the thoracic wall bilaterally, with no visible retraction or rounded lobar borders. No interlobar fissure lines are seen, and the costophrenic angles appear sharp. No peripheral gas lucency lacking vascular markings is seen, the cardiac silhouette is not displaced from the sternal/midline position, and the diaphragmatic outline is visible bilaterally. Interpretation: no visible pleural change, meaning no radiographic evidence of pleural effusion, pneumothorax or pleural mass on this image. Uncertainty: moderate. With only one DV projection, small-volume effusion (which pools ventrally in DV positioning) or a small pneumothorax may not be seen, and lateral views were not available for confirmation. Nonvisualization does not exclude disease.
> Impression: No visible pleural space abnormality on this single DV radiograph. Small effusion or pneumothorax cannot be excluded. Orthogonal lateral views or thoracic ultrasound are recommended if clinically suspected.

**GPT · Q3 · 1 · LL · -**

> 1. Technique: Single left lateral (LL) view with mild rotation (incomplete rib-head superimposition), adequate inspiration and exposure, and coverage from thoracic inlet to diaphragm; shoulder overlap limits cranial detail.
> 2. Thoracic wall and soft tissues: Smooth visible contours without focal swelling or subcutaneous gas; right and left walls are superimposed on LL.
> 3. Bones: No visible displaced fracture or destructive lesion of the ribs, sternum, vertebrae, or included shoulder girdle; shoulder overlap limits fine detail.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp visible costophrenic recesses; no gross change in the included cranial abdomen, which is only partially imaged.
> 5. Pleural space: No visible fissure lines, lung-margin retraction, or separation from the chest wall to suggest effusion or pneumothorax on LL.
> 6. Mediastinum and lymph nodes: No focal bulge or gross contour distortion; mediastinal width and lateral position are not reliably assessed on LL. Individual nodes are not delineated; enlargement is not excluded.
> 7. Trachea and bronchi: Tracheal air column follows the expected course without visible narrowing; no gross displacement at the carina, but the main bronchi are only partly delineated.
> 8. Esophagus: Not separately delineated; no visible gas dilation, radiopaque foreign body, or adjacent mass effect. Esophageal disease is not excluded.
> 9. Cardiac silhouette: Within expected size on LL, with a smooth ovoid contour, expected position, and no increased sternal contact; chamber size and transverse width are not reliably assessed.
> 10. Vessels: No gross enlargement of the visible aortic contour or caudal pulmonary vessels; cranial pulmonary arterial and venous calibers are incompletely assessed because of overlap.
> 11. Lungs: Adequate volume with mildly prominent perihilar and caudal bronchial markings; no visible focal consolidation or discrete nodule. Superimposition limits detection and localization of subtle lesions.
> 12. Incidental findings and devices: No additional visible incidental change or radiopaque device in the included field.
> 
> Impression: Mild nonspecific bronchial prominence. No visible cardiomegaly, pleural disease, or focal pulmonary lesion on this single lateral view; subtle disease is not excluded.

**Opus · Q3 · 1 · LL · -**

> Feline thorax, single right/left lateral (LL) view; no history; one projection limits localisation and assessment of laterality and subtle disease. 1. Technical: Good exposure and contrast. Rib heads and costochondral junctions are roughly superimposed, so rotation is minimal. Inspiration is deep, possibly excessive. The field includes the thoracic inlet, shoulders and cranial abdomen, but the cranioventral thorax is partly superimposed by the forelimbs and scapulae, so it is only partly assessable. 2. Thoracic wall and soft tissues: Symmetric subcutaneous and muscle thickness with normal fat opacity; no visible change. Moderate certainty. 3. Ribs, sternum, vertebrae and shoulder girdle: Cortices and alignment appear intact. No visible fracture, lysis or proliferation. The scapula and humerus overlap is unremarkable. Subtle lesions cannot be excluded on one view. 4. Diaphragm and cranial abdomen: The diaphragm is caudally positioned near T12–T13 and appears flattened, with a widened, deep caudodorsal lung angle. This suggests pulmonary hyperinflation, with a moderate-confidence differential of a deep inspiratory phase. The visible liver, gastric gas and intestines show no visible change, and serosal detail is adequate. 5. Pleural space: No visible free gas or fluid line. There are no clear fissure lines, although the ventral lung margins near the sternum are partly obscured by soft-tissue and fat opacity. Small-volume effusion cannot be excluded; low-to-moderate uncertainty. 6. Mediastinum: Normal position on this view. The cranial mediastinum is partly superimposed and not fully assessable. Sternal and tracheobronchial lymph nodes are not visibly enlarged, but this does not exclude lymphadenopathy. 7. Trachea: Smooth course, roughly parallel to the spine, with a uniform lumen. Carina and main bronchi are visible without visible compression or narrowing. Dynamic collapse cannot be assessed. 8. Oesophagus: Not visible, with no gas or fluid dilatation. Nonvisualisation is normal and does not exclude disease. 9. Cardiac silhouette: Size appears within normal limits or small relative to the hyperinflated thorax. Its margins, particularly cranial and sternal, are partly indistinct because of overlap and hyperinflation. There is no visible enlargement or abnormal shape. Moderate uncertainty, as one view cannot assess chamber detail. 10. Vessels: The aorta and caudal vena cava appear unremarkable. The caudal lobar arteries and veins appear of similar, normal size; no visible change. Cranial lobar vessels cannot be assessed. 11. Lungs: Volume is increased with increased lucency, most marked caudodorsally. There is a diffuse mild-to-moderate bronchial pattern of thickened bronchial walls (&#x27;tram lines&#x27; and rings), most evident in the caudodorsal and perihilar lungs. There is no alveolar pattern, no focal mass and no nodule clearly visible. Superimposed areas and small nodules cannot be excluded. Moderate confidence. 12. Incidental and devices: No devices. No mineralised foreign material. No other incidental findings visible. IMPRESSION: Diffuse bronchial pattern with probable pulmonary hyperinflation and flattened, caudally displaced diaphragm. This is most consistent with feline lower airway disease (asthma or chronic bronchitis). Differentials include infectious or parasitic bronchitis, such as lungworm or heartworm-associated disease. No visible cardiomegaly, pleural effusion or mass. Cranioventral thorax is incompletely assessed. Orthogonal (VD/DV) and opposite lateral views, with clinical correlation and airway sampling (e.g., bronchoalveolar lavage, BAL) and parasite testing, are recommended.

**GPT · Q3 · 1 · DV · -**

> 1. Technique — Single DV view with minimal rotation, adequate inspiration and exposure, and the entire thorax included; central structures are partly obscured by superimposition.
> 2. Thoracic wall and soft tissues — Symmetric soft-tissue contours without visible swelling or subcutaneous gas; small lesions may be obscured.
> 3. Skeleton — No visible displaced fracture or focal bone destruction in the ribs, vertebrae or included shoulder girdle; the sternum is not separately assessable on DV.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp costophrenic angles; no gross abnormality in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction, pleural fluid or widened fissures; small pleural collections cannot be excluded.
> 6. Mediastinum — No visible widening, shift or focal bulge; individual mediastinal lymph nodes are not assessable.
> 7. Trachea and bronchi — Visible tracheal air column is near midline without obvious focal narrowing; the carina and main bronchi are only partly delineated.
> 8. Esophagus — Not separately visualized; no visible esophageal gas distension or adjacent mass effect. The lumen and wall are not assessable.
> 9. Cardiac silhouette — Near midline and not overtly enlarged or misshapen; sternal contact and chamber-specific changes are not reliably assessed on DV alone.
> 10. Great and pulmonary vessels — Visible pulmonary vessels taper peripherally without obvious enlargement; artery–vein comparison and great-vessel assessment are limited by overlap.
> 11. Lungs — Well expanded, with mildly prominent bilateral bronchial markings; no visible focal consolidation, mass or lobar volume loss. The bronchial prominence is nonspecific on this single view.
> 12. Incidental findings and devices — No visible device, radiopaque foreign body or other incidental finding in the included field.
> 
> Impression: Mild nonspecific bronchial prominence. No visible focal pulmonary opacity, pleural abnormality or overt cardiomegaly on this single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · DV · -**

> Feline thorax, single DV projection, no history. Without an orthogonal lateral view, lesions may be missed or poorly localised, and nonvisualisation does not exclude disease.
> 1. Technical quality: Field of view covers the shoulders to the cranial abdomen. The spine and sternum are superimposed and straight, so there is no significant rotation. Inspiration is deep, possibly exaggerated. Exposure is adequate, with lung fields slightly dark. Diagnostic, but limited by the single projection.
> 2. Thoracic wall and soft tissues: Symmetric, with normal subcutaneous fat. No visible change.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fractures or lytic or proliferative lesions. Vertebrae are only partly assessable because the sternum is superimposed. Shoulders and scapulae show no visible change.
> 4. Diaphragm and cranial abdomen: The diaphragm is smooth and positioned caudally at about the T11–T12 level. The domes appear mildly flattened and the costophrenic angles are deep and sharp. Interpretation: increased lung volume, which could be a deep inspiration or air trapping; moderate uncertainty. The visible cranial abdomen (liver, gas-containing stomach and bowel) shows no visible change.
> 5. Pleural space: Lung margins reach the chest wall and the costophrenic angles are sharp. No visible fissure lines, effusion or pneumothorax. Small volumes cannot be excluded on one view.
> 6. Mediastinum: Narrow and midline. The cranial mediastinum is not widened. Sternal and tracheobronchial lymph nodes cannot be assessed on DV alone.
> 7. Trachea, carina and main bronchi: The trachea is midline, superimposed on the spine, with no visible deviation. Lumen and carina are poorly assessable because of the superimposed spine.
> 8. Esophagus: Not visualised, so not assessable. No visible dilation or gas.
> 9. Cardiac silhouette: Small and poorly marginated, with a narrow outline close to the midline and borders partly effaced by perihilar opacity. Position is midline. Interpretation: possible microcardia (hypovolaemia or dehydration) versus apparent small size relative to hyperinflated lungs. Moderate uncertainty; a lateral view is needed.
> 10. Great vessels and pulmonary vessels: The caudal lobar arteries and veins are thin but traceable, and not enlarged. Thin vessels are compatible with hypovolaemia; uncertain.
> 11. Lungs: Volume is increased and the lungs are hyperlucent. There is a mild to moderate diffuse bronchial to bronchointerstitial pattern, with ring and line shadows most evident in the perihilar and caudal lung fields. No visible alveolar pattern, nodule or mass. Interpretation: lower airway disease, most consistent with feline asthma or chronic bronchitis; differentials include parasitic or infectious bronchitis. Moderate certainty.
> 12. Incidental changes and devices: No devices. No other incidental finding identified.
> Impression: Diffuse mild to moderate bronchial pattern with increased lung volume and flattened diaphragm, suggestive of feline lower airway disease (asthma or bronchitis) with possible air trapping. The cardiac silhouette and pulmonary vessels appear small, possibly from hypovolaemia, but this is uncertain. No visible pleural effusion, pneumothorax or mass. A right lateral view, plus airway lavage and parasite testing if clinically indicated, is recommended.

**GPT · Q3 · 2 · LL · -**

> 1. Technique: Single left lateral (LL) view with mild rotation, adequate inspiration and diagnostic exposure; the full thorax is included, but shoulder overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues: Smooth visible contours without focal swelling or subcutaneous gas; overlapping shoulder tissues limit assessment cranially.
> 3. Bones: No visible fracture, malalignment or focal destructive lesion in the ribs, sternum, thoracic vertebrae or included shoulder girdle; superimposition limits fine detail.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp visible costophrenic recesses; no gross abnormality in the included cranial abdomen, which is only partly shown.
> 5. Pleural space: Lung margins are not retracted; no visible pleural gas, fluid or widened fissures on this view.
> 6. Mediastinum: No gross widening or contour bulge; lateral displacement cannot be assessed on LL, and individual lymph nodes are not discernible.
> 7. Trachea and bronchi: Trachea follows a smooth course with a patent gas column; no gross narrowing at the carina or proximal main bronchi, which are partly superimposed.
> 8. Esophagus: Not separately delineated; no visible gas or fluid distension, radiopaque foreign material or adjacent mass effect. The esophageal wall is not assessable.
> 9. Heart: Silhouette is within expected limits for size, shape and position on LL, with no obvious increase in sternal or diaphragmatic contact; chamber-specific assessment is limited.
> 10. Vessels: No gross great-vessel contour enlargement or pulmonary vascular distension; individual artery–vein pairs are incompletely resolved on LL.
> 11. Lungs: Adequate volume with mildly prominent central bronchial markings of uncertain significance; no visible focal consolidation, nodule or lobar volume loss. Superimposition and dependent opacity may obscure subtle lesions.
> 12. Incidental findings and devices: No visible incidental change or radiopaque device in the included field.
> 
> Impression: Mild nonspecific bronchial prominence; otherwise no overt cardiopulmonary abnormality on this single LL view. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · LL · -**

> Feline thorax, single right/left lateral (LL) projection, no history; assessment limited by lack of an orthogonal view. 1. Technical: Field includes thoracic inlet to cranial abdomen; exposure is adequate. Rib heads are reasonably superimposed, so there is no marked rotation. Inspiration is deep, possibly hyperinflated (see 4/11). Forelimbs are only partly extended, so the scapulae and humerus overlie the cranial thorax and limit cranial mediastinal assessment. Moderate confidence. 2. Thoracic wall/soft tissues: No visible change; subcutaneous fat is normal and no gas or mass is seen. High confidence. 3. Ribs/sternum/vertebrae/shoulder girdle: No visible fracture, lysis or proliferation. Sternebrae are aligned; manubrial region is partly overlapped. Shoulder joints are superimposed and incompletely assessable. Moderate confidence. 4. Diaphragm/cranial abdomen: The diaphragm is caudally positioned at approximately T12-T13 and appears somewhat flattened, with a wide lucent caudodorsal lung field. This suggests hyperinflation, a differential versus deep inspiration. Liver and gastric silhouette are unremarkable on this view. Moderate uncertainty. 5. Pleural space: No visible free fluid, no retraction of lung margins and no pneumothorax; lung margins contact the chest wall. Small-volume effusion is not excluded on a single view. Moderate confidence. 6. Mediastinum: The caudal mediastinum shows no visible change. The cranial mediastinum is partly obscured by the limbs and is unclear; no obvious mass. Sternal and tracheobronchial lymph nodes are not visibly enlarged. Low-moderate confidence cranially. 7. Trachea/carina/bronchi: Course is normal, slightly converging with the spine cranially, consistent with normal feline/positional appearance. Lumen is uniform without visible narrowing. The carina is grossly normal. Main bronchi are not well separated on lateral. Moderate confidence. 8. Esophagus: Not visualized, with no gas or dilation; this is a normal expectation. Nonvisualization does not exclude disease. 9. Cardiac silhouette: Size is subjectively within normal limits, with normal feline oblique orientation and sternal contact. The ventral and caudal borders are somewhat indistinct due to superimposed lung/soft-tissue opacity. Chamber enlargement cannot be excluded without a VD/DV view and measurement. Moderate uncertainty. 10. Vessels: Caudal vena cava and aorta are grossly normal. Lobar pulmonary arteries and veins are partially visible caudodorsally and are not overtly enlarged. Cranial lobar vessels are not reliably assessable due to overlap. Low-moderate confidence. 11. Lungs: Volume is increased, with hyperlucent caudodorsal fields. There is a mild-moderate diffuse bronchial pattern, with thickened bronchial walls producing lines and rings, most evident caudodorsally and perihilar. There is mild hazy unstructured interstitial opacity ventral/perihilar over the cardiac region. No focal nodule or mass is identified. No definite alveolar pattern is seen, though early ventral consolidation (e.g., right middle lobe) cannot be excluded on one view. Moderate confidence. 12. Incidental/devices: No devices are seen. No other incidental findings. Impression: Mild-moderate diffuse bronchial pattern with probable pulmonary hyperinflation and caudal diaphragm displacement. This is most consistent with feline lower airway disease (asthma/chronic bronchitis); differentials include bronchopneumonia or lungworm/parasitic disease. Cardiac silhouette and pleural space show no definite change. Cranial mediastinum and cranial lung are incompletely assessable due to limb superimposition. Recommend orthogonal VD/DV and opposite lateral views, with clinical correlation (e.g., BAL/airway sampling, fecal Baermann).

**GPT · Q3 · 2 · DV · -**

> 1. Technique: Single DV view includes the entire thorax and part of the cranial abdomen. Mild rotation and image grain limit fine detail; inspiration is good and exposure is diagnostic.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; subtle lesions may be obscured by superimposition.
> 3. Osseous structures: No visible displaced fracture or focal bone destruction in the ribs, vertebrae or included shoulder girdle; the sternum is poorly assessed over the spine on this view.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp costophrenic angles. No gross abnormality in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction or widened fissures; no visible pleural fluid or gas.
> 6. Mediastinum: No visible widening, shift or focal contour bulge. Lymph nodes are not individually discernible and cannot be assessed.
> 7. Trachea and main bronchi: Visible tracheal lumen is near midline without obvious narrowing; the carina and main bronchi are partly obscured and not fully assessable.
> 8. Esophagus: Not separately visible; no visible esophageal gas dilation or adjacent mass effect. The lumen and wall are not assessable.
> 9. Cardiac silhouette: Not visibly enlarged or displaced, with smooth contours where discernible. Sternal contact and dorsoventral dimensions cannot be assessed on this view.
> 10. Great and pulmonary vessels: No obvious great-vessel contour enlargement or peripheral pulmonary vascular distension; proximal vessels and pulmonary artery-to-vein comparisons are incompletely assessed.
> 11. Lungs: Well expanded, with mild bilateral peribronchial rings and linear markings, most evident caudally. No visible focal consolidation or discrete nodule; subtle lesions may be obscured on a single view.
> 12. Incidental findings and devices: No additional incidental change or radiopaque device visible in the field.
> 
> Impression: Mild bilateral bronchial pattern, nonspecific. No visible focal pulmonary consolidation, pleural effusion, pneumothorax or cardiac enlargement. Nonvisualization on this single DV view does not exclude disease.

**Opus · Q3 · 2 · DV · -**

> Feline thorax, single DV projection, no history; this assessment uses this image only. A single view limits assessment: lateral views are needed to characterise or exclude findings.
> 
> 1. Technical: Field extends from the shoulders to the cranial/mid abdomen, so the thorax is fully included. Spinous processes and sternum are superimposed, indicating minimal rotation. Inspiration is good to deep. Exposure is adequate for the lungs, but the mediastinum and heart are relatively underpenetrated and low in contrast.
> 
> 2. Thoracic wall and soft tissues: Symmetric, with no swelling, gas or mineralisation. No visible change.
> 
> 3. Skeleton: Ribs, visible sternum, thoracic vertebrae, scapulae and proximal humeri show no visible fracture, lysis or proliferation. Fine detail of the superimposed sternum and vertebrae is limited, so subtle lesions cannot be fully assessed.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and continuous, sitting caudally with mildly flattened domes. Costophrenic angles appear sharp but deep. This suggests mild lung hyperinflation; the appearance is equivocal and may be positional or inspiratory. Liver and gastric silhouette are unremarkable. Gas-filled bowel loops caudally appear normal. Low uncertainty for the abdominal structures.
> 
> 5. Pleural space: No fissure lines, pleural fluid, retraction of lung margins or pneumothorax. Lung margins contact the chest wall. No visible change. Small volumes cannot be excluded on a single DV view.
> 
> 6. Mediastinum: Midline and not widened. Cranial mediastinal width is within normal limits. Sternal, tracheobronchial and cranial mediastinal lymph nodes are not assessable on DV; lymphadenopathy is not excluded.
> 
> 7. Trachea: Largely superimposed on the spine. The lumen and carina are not reliably assessable; no gross deviation is seen. Main bronchi are partly visible and not narrowed.
> 
> 8. Esophagus: Not visualised, with no gas or mineral in its expected course. It cannot be assessed further; nonvisualisation does not exclude disease.
> 
> 9. Cardiac silhouette: Midline. It is poorly marginated and appears relatively small and narrow, with no gross enlargement or abnormal contour. It may appear small because of deep inspiration or hyperinflation; reduced circulating volume (microcardia) cannot be excluded. Moderate uncertainty; a lateral view is needed for VHS.
> 
> 10. Vessels: Aorta is not clearly separable. Caudal lobar arteries and veins are partly seen; they are not obviously enlarged and may be small. Moderate uncertainty; size relative to the ribs cannot be reliably assessed.
> 
> 11. Lungs: Volume is increased or well inflated. A mild to moderate bronchial/bronchointerstitial pattern is present, most evident perihilar and in the caudal lobes. There are ring and tramline shadows, with no alveolar pattern, mass or nodule visible. This is consistent with lower airway disease, such as feline inflammatory bronchial disease or asthma, or chronic bronchitis. Differentials include parasitic (lungworm, heartworm) and infectious bronchitis, or an age-related change. Moderate uncertainty. Small nodules may be hidden by summation over the heart, mediastinum or spine.
> 
> 12. Incidental findings and devices: No devices. No incidental changes identified.
> 
> Impression: Mild to moderate bronchial/bronchointerstitial pattern, mainly caudal and perihilar, with possible mild hyperinflation. This is most consistent with lower airway disease (feline asthma or bronchitis); parasitic or infectious causes are possible. The cardiac silhouette and vessels appear relatively small, which may reflect inflation versus hypovolaemia (uncertain). No pleural effusion, pneumothorax or mass is visible. Lateral views and clinical correlation (BAL, faecal or heartworm testing) are recommended.

**GPT · Q3 · 3 · LL · -**

> 1. Technique — Single left lateral (LL) view with mild rotation, adequate inspiration and exposure, and the full thorax included; shoulder overlap limits assessment of the thoracic inlet.
> 2. Thoracic wall and soft tissues — Smooth visible soft-tissue contours without focal swelling or subcutaneous gas; the cranial wall is partly obscured by the shoulders.
> 3. Bones — No visible fracture, displacement, or focal bone destruction in the ribs, sternum, vertebrae, or included shoulder girdle; overlapping structures limit detail.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp visible costophrenic angles; no gross change in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space — No visible fissure widening, lung-margin retraction, or pleural gas or fluid; small volumes may be occult on one view.
> 6. Mediastinum — No gross widening or focal contour bulge; transverse position is not assessable on LL, and lymph nodes are not separately visualized.
> 7. Trachea and major bronchi — Tracheal air column is patent and follows an expected course; no gross narrowing at the carina, but the main bronchi are only partly delineated.
> 8. Esophagus — Not separately visualized; no visible gas or fluid distension or adjacent mass effect. The esophageal wall is not assessable.
> 9. Cardiac silhouette — Within expected lateral size limits, with smooth contours, expected position and sternal contact, and no visible abnormal diaphragmatic contact; transverse shape is not assessable.
> 10. Vessels — No gross enlargement of the visible aortic contour or pulmonary vessels; individual pulmonary artery–vein pairs are not consistently separable on LL.
> 11. Lungs — Adequate expansion with mild diffuse bronchial prominence, most evident centrally; no visible focal consolidation or discrete nodule. Superimposition limits lobar localization and detection of small lesions.
> 12. Incidental findings and devices — No visible device or other conspicuous incidental finding in the included field.
> Impression — Mild nonspecific bronchial prominence. No focal pulmonary, pleural, or cardiac abnormality identified on this single LL view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · -**

> Feline thorax, single right/left lateral (LL) projection; no history. One view only, so lesion side and lateral or ventrodorsal extent cannot be assessed, and nonvisualization does not exclude disease.
> 1. Technical: Diagnostic exposure. Mild rotation is suspected from incomplete superimposition of the rib heads, but this is uncertain. Inspiration appears deep. The forelimbs are not drawn cranially; the humerus and scapula overlie the cranial thorax, which limits assessment of the cranioventral lung and mediastinum. The field of view includes the thorax and cranial abdomen.
> 2. Thoracic wall and soft tissues: No visible change. Subcutaneous and muscle opacity appear normal. No gas or mass is seen.
> 3. Bones: No visible change in the ribs, sternebrae or thoracic vertebrae on this view. The shoulder girdle superimposes the cranial thorax and is only partly assessable.
> 4. Diaphragm and cranial abdomen: The diaphragm appears caudally positioned and somewhat flattened, with the caudodorsal lung reaching about T13 and a widened lumbodiaphragmatic recess. This suggests hyperinflation or air trapping, with moderate confidence. Liver and stomach are unremarkable within the limits of a single view.
> 5. Pleura: No visible pleural fluid, gas or fissure lines. No retraction of lung margins from the chest wall. Small effusion cannot be excluded on one view.
> 6. Mediastinum: No visible widening or mass. The cranial mediastinum and sternal lymph node region are partly obscured by the forelimbs. Assessment is limited.
> 7. Trachea: Normal course and lumen to the carina. Main bronchi are only partly seen. No visible change.
> 8. Esophagus: Not visualized, which is normal. No gas dilation is seen.
> 9. Cardiac silhouette: Size appears within normal limits. Its ventral and caudal margins are partly effaced by superimposed heterogeneous soft-tissue opacity, so size and shape are not fully assessable.
> 10. Vessels: The aorta and caudal vena cava are unremarkable. Pulmonary arteries and veins are not enlarged where visible. Lobar vessel assessment is limited without a ventrodorsal or dorsoventral view.
> 11. Lungs: Volume is increased with hyperlucent caudal fields. A diffuse, moderate bronchial pattern is present, with thickened bronchial walls seen as rings and tram lines, most evident caudodorsally. A poorly marginated, heterogeneous soft-tissue to alveolar opacity overlies the cardiac silhouette in the expected right middle lobe region. Its side and lobe cannot be confirmed on one view. Differentials are lobar atelectasis or collapse, often seen with lower airway disease, versus pneumonia, with moderate uncertainty. No discrete nodule or mass is seen, but small lesions cannot be excluded.
> 12. Incidental findings and devices: None seen.
> IMPRESSION: Diffuse bronchial pattern with pulmonary hyperinflation and caudally displaced, flattened diaphragm, most consistent with feline lower airway disease (asthma or chronic bronchitis); infectious or parasitic bronchitis is a differential. Suspected right middle lobe atelectasis or consolidation over the heart is uncertain on a single view. Recommend orthogonal views (ventrodorsal or dorsoventral and opposite lateral), with clinical correlation and airway sampling if indicated.

**GPT · Q3 · 3 · DV · -**

> 1. Technique — Single DV view includes the entire thorax and cranial abdomen. Mild rotation; lungs are well expanded. Exposure is adequate for the lungs, but vertebral superimposition limits central detail.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas in the included tissues.
> 3. Skeleton — No visible displaced rib fracture or gross vertebral or shoulder-girdle lesion; the sternum is not separately assessable on this DV view.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic outline and sharp costophrenic angles; no gross change in the included cranial abdomen, which is only partly imaged.
> 5. Pleura — Lung margins extend to the chest wall without visible retraction, pleural gas, fluid, or widened fissures.
> 6. Mediastinum — No gross widening, shift, or focal contour bulge. Lymph nodes are not individually resolved; enlargement cannot be excluded.
> 7. Trachea and central bronchi — Visible tracheal air column is near midline without gross narrowing. The carina and main bronchi are not well enough resolved to assess fully.
> 8. Esophagus — Not separately visible; no gas distension or adjacent mass effect is seen. The esophageal wall and lumen cannot otherwise be assessed.
> 9. Heart — Cardiac silhouette is near midline without definite enlargement or focal contour bulge. Sternal and diaphragmatic contact cannot be reliably assessed on this view.
> 10. Vessels — No gross great-vessel contour enlargement or enlargement of the visible pulmonary vessels; individual arterial and venous margins are incompletely resolved.
> 11. Lungs — Well expanded, with mild diffuse bronchial prominence (scattered ring and parallel-line opacities), most apparent caudally. No visible focal consolidation or discrete nodule; subtle lesions may be obscured on this single view.
> 12. Incidental findings and devices — No additional visible incidental abnormality or device.
> 
> Impression — Mild nonspecific bronchial pattern. No visible focal pulmonary or pleural abnormality or definite cardiomegaly on this single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · DV · -**

> Feline thorax, single DV projection; no history. Findings are limited by the single view, so absence of a finding does not exclude disease.
> 
> 1. Technical quality: There is mild or no rotation, with spinous processes and sternum superimposed on the vertebral column. Inspiration is deep. Exposure is adequate, with slight overexposure peripherally. The field of view runs from the shoulders to the cranial abdomen. The cranial thorax is partly superimposed by the scapulae and forelimb soft tissues, limiting assessment there.
> 
> 2. Thoracic wall, soft tissues and subcutaneous tissues: Contours are symmetric with no mass, swelling or gas. No visible change.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No fracture, lysis or proliferation is seen. Ribs are evenly spaced, though intercostal spaces look relatively wide. The sternum is superimposed on the spine and not assessable. No visible change, with this limitation.
> 
> 4. Diaphragm, costophrenic angles and cranial abdomen: The diaphragm is caudally positioned at about T11–T12 and appears mildly flattened. Costophrenic angles are deep and sharp. Liver and gastric outlines are unremarkable, and gas-containing bowel loops are seen caudally. Interpretation: possible hyperinflation, moderate certainty.
> 
> 5. Pleural space: No fissure lines, retraction of the lung margins or pleural fluid or gas are visible. Lung margins contact the thoracic wall. No visible change. A small volume of fluid cannot be excluded on one view.
> 
> 6. Mediastinum: The mediastinum is midline and of normal width. The cranial mediastinum is partly obscured by the spine and scapulae. Sternal and tracheobronchial lymph nodes are not assessable on DV.
> 
> 7. Trachea, carina and main bronchi: These are superimposed on the spine. The trachea appears midline. Lumen and carina are not reliably assessable.
> 
> 8. Esophagus: Not visualized, and no gas dilation is seen. Not assessable.
> 
> 9. Cardiac silhouette: The silhouette is mostly superimposed on the spine, with poorly defined margins. It appears narrow to small and midline, with no rounding or enlargement evident. This may be relative, due to hyperinflation. Size is uncertain; a lateral view is needed.
> 
> 10. Great vessels and pulmonary vessels: The caudal lobar arteries and veins are faintly visible and not enlarged. Formal comparison with the 9th rib is limited. The aorta is not assessable.
> 
> 11. Lungs: The lungs are hyperlucent and expanded. A mild to moderate diffuse bronchial pattern is present, with ring and tramline markings most evident in the perihilar and caudal fields. Mild ill-defined perihilar interstitial opacity is also present. No focal mass, nodule or alveolar pattern is seen. Interpretation: lower airway disease such as feline asthma or chronic bronchitis is favored, with moderate certainty. Differentials are inflammatory, infectious or parasitic bronchitis.
> 
> 12. Incidental findings and devices: No devices. No incidental findings of note.
> 
> Impression: There is a diffuse bronchial pattern with hyperlucent, hyperinflated lungs and a caudally positioned, mildly flattened diaphragm. This is most consistent with lower airway disease, such as feline asthma or chronic bronchitis. No pleural effusion or cardiomegaly is evident on this single view. The cardiac silhouette, trachea and mediastinal lymph nodes are incompletely assessable. A right lateral view is recommended, with clinical correlation and possibly BAL or cytology.

### Case-003

**GPT · Q1 · 1 · LL · -**

> Pleural space (single LL view): No visible lung-lobe retraction, widened pleural fissures, or pleural gas or fluid. Small or focal collections cannot be reliably assessed on this view alone.
> Impression: No visible pleural effusion or pneumothorax; subtle pleural disease is not excluded.

**Opus · Q1 · 1 · LL · -**

> Pleural space (LL only): No visible abnormality. Lung margins extend to the thoracic wall dorsally and ventrally. No pleural fissure lines, no retraction or scalloping of lung lobes, and no fluid opacity silhouetting the cardiac or ventral diaphragmatic borders. The cardiac silhouette stays clearly outlined. No free gas: the heart is not elevated from the sternum, and there is no gas-dense space without lung markings dorsal or caudodorsal to the lungs. Interpretation: no radiographic evidence of pleural effusion, pneumothorax or pleural mass. Uncertainty: low to moderate. A small effusion or small pneumothorax can go undetected on a single lateral view. Small volumes may only show on a VD/DV view, an opposite lateral view or a horizontal-beam view. Nonvisualization does not exclude disease.
> 
> Impression: No visible pleural space change on this single lateral projection. Small-volume pleural fluid or gas cannot be excluded; obtain an orthogonal view if clinically indicated.

**GPT · Q1 · 1 · VD · -**

> Pleural space: No visible abnormality on this VD view; lung margins are not retracted, the costophrenic angles are sharp, and no pleural fissure widening is seen. Trace pleural air or fluid cannot be reliably assessed on this single projection.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 1 · VD · -**

> Projection/quality: single VD view, forelimbs extended; reasonable positioning, mild rotation cannot be excluded. Microchip in the dorsal cervical soft tissues. Pleural space: no visible change. The lung margins extend to the thoracic wall bilaterally without retraction. No interlobar fissure lines, scalloping of lung borders, or rounding of the costophrenic angles are seen. The cardiac silhouette and diaphragmatic outline remain distinct. No free gas is seen separating the lung from the thoracic wall. Interpretation: no radiographic evidence of pleural effusion or pneumothorax. Uncertainty: a small-volume effusion or a small pneumothorax may not be detectable on a single VD projection; a lateral or DV view would be needed to exclude these. Assessment of the cranial mediastinal and pleural region is limited by superimposition of the scapulae and forelimb soft tissues, so that region is only partially assessable. Impression: no visible pleural space abnormality on this single VD view; small-volume pleural fluid or gas cannot be excluded.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible abnormality on the single left lateral view: no lung lobe retraction, widened pleural fissures, or costophrenic blunting. Small volumes of pleural gas or fluid cannot be reliably assessed on this view alone.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this projection; trace amounts are not excluded.

**Opus · Q1 · 2 · LL · -**

> Pleural space (LL only): Lung margins extend to the thoracic wall and diaphragm. There is no visible retraction of the lung from the wall, no scalloping of the lung borders, no visible pleural fissure lines, and the cardiac silhouette and diaphragmatic outline are clearly marginated. No free gas is seen separating the heart from the sternum, and no retracted lung lobes are seen. Interpretation: no visible pleural effusion, pneumothorax or pleural mass. Uncertainty: low to moderate. With a single lateral projection, small-volume effusion, minimal pneumothorax or a small unilateral pleural lesion cannot be excluded, and an orthogonal VD/DV view would be needed. Incidental extrathoracic finding: the stomach appears distended with fluid/soft tissue content and the intestines contain gas. This is of uncertain significance on this projection.
> 
> Impression: No radiographic evidence of pleural space disease on this single lateral view. This is no visible change, not an inability to assess. Subtle pleural disease is not excluded without orthogonal views.

**GPT · Q1 · 2 · VD · -**

> Pleural space: No visible abnormality on the VD view; the costophrenic angles are sharp, with no visible pleural fissure widening or lung margin retraction. Trace pleural fluid or air cannot be reliably assessed on a single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view; trace amounts are not excluded.

**Opus · Q1 · 2 · VD · -**

> Projection/quality: single VD view, forelimbs extended, near-symmetric positioning; a linear metallic object (likely microchip/wire) is projected over the cervicothoracic region dorsally and is not relevant to the pleura. Pleural space: lungs extend to the thoracic wall bilaterally with pulmonary vessels traceable to the periphery, no visible pleural fissure lines, no rounding or scalloping of lung margins, sharp diaphragmatic and cardiac silhouettes, and no retraction of lung from the wall. This is interpreted as no visible pleural effusion or pneumothorax, with moderate confidence. Uncertainty: small-volume effusion or small pneumothorax cannot be excluded on a single VD view; small fluid volumes may collect dorsally and be missed, and fluid distributes differently than on a DV view. Pleural thickening or masses: none seen, but they cannot be confidently assessed without an orthogonal view. Impression: no visible pleural space abnormality on this single VD view. Nonvisualization does not exclude mild pleural disease. A lateral view, a horizontal-beam view, or ultrasound would be needed if clinically suspected.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible abnormality on the left lateral view; no lung margin retraction, pleural fissure widening, or blunting of the visible costophrenic recess. Trace pleural fluid or air cannot be reliably excluded on this single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 3 · LL · -**

> Projection: single lateral (LL) feline thorax; no orthogonal view, which limits detection of small-volume or unilateral pleural changes.
> 
> Pleural space: No visible change. The lung margins extend to the thoracic wall dorsally and ventrally. No pleural fissure lines and no scalloping or rounding of the lung borders are seen. The cardiac silhouette and the diaphragmatic outline are clearly marginated. There is no retraction of the lungs from the spine or sternum, and no free gas lucency to suggest pneumothorax. The heart is not elevated from the sternum. Interpretation: no radiographic evidence of pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate. Small-volume effusion or mild pneumothorax may not be detectable on a single lateral view, and nonvisualization does not exclude disease. A VD/DV view or thoracic ultrasound would be needed to exclude it.
> 
> Impression: Pleural space shows no visible abnormality on this single lateral projection. Small-volume pleural fluid or gas cannot be excluded.

**GPT · Q1 · 3 · VD · -**

> Pleural space: No visible abnormality; the lungs extend to the chest wall, the costophrenic angles are sharp, and no pleural fissure widening or lung retraction is seen. Trace fluid or air cannot be excluded on this single VD view.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 3 · VD · -**

> Projection/quality: Single VD view; patient fairly straight, thorax included to the diaphragm; mild superimposition of forelimb soft tissues cranially. A microchip is noted in the dorsal cervical region. Single projection limits assessment.
> Pleural space – no visible change: Lung margins extend to the thoracic wall bilaterally. There is no visible soft-tissue or fluid opacity separating lung from ribs, no rounding of lung lobe margins, and no scalloping at the cardiac or diaphragmatic borders. Interlobar fissure lines are not seen. The cardiac silhouette and diaphragmatic outline remain clearly defined. Interpretation: no radiographic evidence of pleural effusion. Uncertainty: low for moderate to large volume; a small effusion cannot be excluded on a single VD view, which is less sensitive than a DV or horizontal-beam view.
> Pleural space – pneumothorax: No retraction of lung margins from the thoracic wall. No gas-filled space lacking pulmonary vessel markings is seen peripherally. The heart is not separated from the sternum, although this sign is not assessable on the VD view. Interpretation: no visible pneumothorax. Uncertainty: moderate; a small pneumothorax may be missed without a lateral projection.
> Pleural space – mass or thickening: No focal pleural-based soft-tissue opacity is seen. No pleural thickening or extrapleural sign is identified. Interpretation: no visible change. Uncertainty: moderate; small lesions may be hidden where they overlap the cardiac silhouette, spine or cranial thoracic soft tissues. The cranial thorax is partly unclear because of forelimb and soft-tissue superimposition.
> Impression: No radiographic evidence of pleural effusion, pneumothorax or pleural mass on this single VD view. Small-volume effusion or pneumothorax cannot be excluded; orthogonal views (lateral ± DV) are recommended if clinically indicated.

**GPT · Q3 · 1 · LL · -**

> 1. Technique: Single left lateral (LL) projection. Mild rotation (paired ribs are not fully superimposed); lungs are adequately inflated and exposure is diagnostic. The thorax and cranial abdomen are included, with shoulder overlap at the thoracic inlet.
> 2. Thoracic wall and soft tissues: Visible chest wall contours are smooth, without focal swelling or subcutaneous gas; the two sides overlap on LL.
> 3. Bones: No visible fracture, destructive lesion, or malalignment of the ribs, sternum, thoracic spine, or included shoulder girdle; shoulder detail is limited by overlap and collimation.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contour is smooth and the caudoventral costophrenic recess is sharp. No gross abnormality in the included cranial abdomen; the abdomen is only partly imaged.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, widened fissures, or dependent fluid opacity. No visible pneumothorax or pleural effusion on LL.
> 6. Mediastinum: No focal contour bulge or mass effect is visible. Transverse width and lateral position cannot be assessed on LL; individual lymph nodes are not separately resolved.
> 7. Trachea and bronchi: The tracheal air column follows the expected course with uniform caliber through the carina. No gross narrowing or displacement of the visible proximal main bronchi; distal bronchi are not individually assessable.
> 8. Esophagus: Not separately delineated; no visible gas or soft-tissue distension along its expected course and no adjacent mass effect. The esophageal wall is not assessable.
> 9. Cardiac silhouette: Smooth and ovoid, with no visible enlargement or displacement and no excessive sternal or diaphragmatic contact on LL. Transverse dimensions and individual chamber size are not reliably assessed.
> 10. Vessels: Visible great-vessel contours are unremarkable, and the pulmonary vessels taper without obvious enlargement or arterial–venous disparity. Superimposed branches are not individually assessable.
> 11. Lungs: Adequate volume and generally uniform aeration, with no convincing abnormal bronchial or interstitial pattern, focal consolidation, or discrete nodule. Superimposition limits detection and side localization of subtle lesions.
> 12. Incidental findings and devices: No incidental abnormality, radiopaque foreign body, or device is visible in the included field.
> 
> Impression: No convincing thoracic abnormality on this single LL projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · LL · -**

> Feline thorax, single left/right lateral (LL) projection; side of recumbency unknown; no orthogonal view, so lesions are not localised or excluded.
> 
> 1. Technical quality: Good inspiration with lungs extending to about T12–T13. Exposure is adequate. Mild rib-head malalignment suggests slight rotation. Cranial thorax is partly superimposed by the forelimbs. The field includes the thoracic inlet to the cranial abdomen, but the most cranial inlet is limited. Diagnostic study; moderate confidence.
> 2. Thoracic wall and soft tissues: No visible change. Subcutaneous fat is moderate, with no gas or mass seen. High confidence.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture or lytic or productive lesion. Sternebrae are aligned. Mild smooth ventral spondylosis-like margins cannot be excluded in the mid-thoracic spine; uncertain and likely incidental. The shoulder girdle is superimposed and only partially assessable.
> 4. Diaphragm and cranial abdomen: Diaphragm is smoothly contoured with no visible change. Ventral costophrenic recesses are clear. Visible liver is within normal limits. Stomach and bowel contain gas and ingesta with no visible change. Abdominal assessment is limited on a thoracic study.
> 5. Pleural space: No visible pleural fluid, fissure lines, lung-margin retraction or pneumothorax. Lung margins contact the thoracic wall. Small volumes cannot be excluded on one view. Moderate–high confidence.
> 6. Mediastinum: Width and position are within normal limits on this view; mediastinal width is better assessed on a VD/DV view. Cranial mediastinum is partly obscured by forelimb muscles. Sternal and tracheobronchial lymph nodes are not visibly enlarged. This view is limited for lymph node assessment.
> 7. Trachea: Normal course and diameter with a smooth lumen, parallel to the spine. Carina and main-stem bronchi show no visible change. High confidence.
> 8. Esophagus: Not visualised, with no gas or fluid dilation, which is consistent with normal. Nonvisualization does not exclude disease.
> 9. Cardiac silhouette: Size and shape are within normal limits for a cat. The heart lies at about the 4th–6th intercostal spaces with moderate sternal contact. There is no visible enlargement or valentine-type rounding. Lateral view only, so atrial enlargement cannot be fully excluded. Moderate confidence.
> 10. Great vessels: Aorta has a normal course. Caudal vena cava has normal width. Visible caudal lobar pulmonary arteries and veins are of similar, normal size. Cranial lobar vessels are only partly assessable because of superimposition.
> 11. Lungs: Volume is normal. Opacity is within normal limits, with no visible alveolar or nodular pattern or focal mass. A faint mild bronchial or bronchointerstitial pattern in the caudodorsal lung is equivocal and may be age-related or technique-related versus mild lower airway disease (e.g. feline bronchial disease). Low confidence. Small nodules or contralateral-lung lesions cannot be excluded on a single view.
> 12. Incidental findings and devices: No devices seen. No other incidental findings beyond possible minor spinal changes.
> 
> Impression: No definitive thoracic abnormality on this single lateral view. Cardiac silhouette, pleural space, mediastinum and trachea show no visible change. There is a possible mild bronchial pattern of uncertain significance. An orthogonal (DV/VD) and opposite lateral view are recommended for complete assessment, especially if there are respiratory or cardiac signs; echocardiography is needed to exclude cardiomyopathy.

**GPT · Q3 · 1 · VD · -**

> 1. Technical quality: Single VD view with minimal rotation, adequate inspiration and diagnostic exposure; the entire thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues: Soft-tissue contours are symmetric, with no visible focal swelling or subcutaneous gas.
> 3. Bones: No visible displaced fracture or focal bone lesion in the ribs, vertebrae or included shoulder girdle; the sternum is superimposed on the spine and not adequately assessed.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic margins and sharp costophrenic angles; no gross abnormality in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, widened fissures or pleural fluid lines; no visible pneumothorax or effusion.
> 6. Mediastinum and lymph nodes: Mediastinum is midline without focal widening or contour bulge; lymph nodes are not individually resolved.
> 7. Trachea and main bronchi: Visible tracheal air column is near midline without obvious narrowing; the carina and main bronchi are partly obscured by superimposition.
> 8. Esophagus: Not separately delineated; no visible gas or soft-tissue distension along its expected course. The lumen cannot otherwise be assessed.
> 9. Cardiac silhouette: Smooth, mildly broad silhouette with a leftward apex and no focal contour bulge; mild enlargement is equivocal on this VD view, and sternal contact cannot be assessed.
> 10. Great vessels and pulmonary vasculature: Visible pulmonary vessels taper peripherally without convincing arterial or venous enlargement; great-vessel margins are partly obscured.
> 11. Lungs: Well expanded, with a few faint bilateral perihilar bronchial ring shadows of uncertain significance; no visible focal consolidation, discrete nodule or lobar volume loss.
> 12. Incidental findings and devices: Paired slender mineral opacities near the shoulders are consistent with normal feline clavicles; no visible device or foreign body.
> Impression: Equivocal mild cardiac enlargement and minimal nonspecific bronchial prominence. No visible focal pulmonary or pleural abnormality. Nonvisualization on this single VD view does not exclude disease.

**Opus · Q3 · 1 · VD · -**

> Feline thorax, single VD projection, no history. Findings are limited to this one view; anything not seen here is not excluded.
> 
> 1. Technical: The patient is well positioned. The sternum is superimposed on the spine, so there is no marked rotation. Inspiration is adequate, with lungs extending to about the 11th–12th rib level. Exposure is adequate, though the mediastinum is relatively bright. The field of view includes the thoracic inlet to the cranial abdomen. Limitation: with no orthogonal view, nothing can be localized dorsoventrally.
> 
> 2. Thoracic wall and soft tissues: No visible change. There is no swelling or subcutaneous gas. Confidence is moderate, as the forelimb soft tissues overlap the cranial thorax.
> 
> 3. Skeleton: No visible change in the ribs, vertebrae, scapulae or humeri. The sternum is superimposed on the spine and cannot be assessed. There are no fractures or lytic lesions, though subtle rib lesions cannot be excluded on one view.
> 
> 4. Diaphragm and cranial abdomen: No visible change. The cupula is smooth and continuous, and the costophrenic angles are sharp. Liver and gastric opacities are unremarkable, but this region is only partially assessable.
> 
> 5. Pleural space: No visible change. There are no fissure lines, no retraction of the lung margins and no pleural gas. A small effusion cannot be excluded on a single VD view.
> 
> 6. Mediastinum: No visible change in width or position; it is midline. The cranial mediastinum is partly obscured by the spine and sternum. Lymph nodes cannot be assessed.
> 
> 7. Trachea: Only partially assessable, because it is superimposed on the spine in VD. No obvious deviation is seen. The carina and main bronchi are not clearly assessable.
> 
> 8. Esophagus: Not visualized, which is normal. There is no gas dilation, but this does not exclude disease.
> 
> 9. Cardiac silhouette: Normal size, shape and position, with an oval outline lying slightly left of midline. Width is about 2.5–3 intercostal spaces and less than two-thirds of the thoracic width. There is no focal bulge, including at the atria. Confidence is moderate without a lateral view.
> 
> 10. Great vessels: The aorta is not clearly assessable; it is superimposed on the spine and mediastinum. The caudal lobar pulmonary arteries and veins are faintly seen and appear similar in size to the 9th rib at the crossing point. Confidence is low to moderate.
> 
> 11. Lungs: Volume is normal and lucency is overall normal. A mild diffuse bronchial/interstitial pattern is uncertain, particularly in the caudal lung fields, and may be within normal limits for this exposure. No focal mass, nodule or alveolar pattern is seen. Small nodules may be hidden by superimposition.
> 
> 12. Incidental changes and devices: There are thin linear metallic opacities bilaterally at the cervicothoracic region near the shoulders, most consistent with external positioning or monitoring artifacts or a collar wire rather than an internal device. They are not clearly localized. No other devices are seen.
> 
> Impression: No significant thoracic abnormality is identified on this single VD view. A possible mild bronchointerstitial pattern is of uncertain significance. The trachea, aorta, sternum and lymph nodes are only partially assessable. Orthogonal lateral views are recommended to complete the assessment.

**GPT · Q3 · 2 · LL · -**

> 1. Technique: Single left lateral (LL) view, adequately exposed and reasonably well inspired. Mild rotation and shoulder overlap limit cranial thoracic detail. The thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues: Visible soft-tissue contours are smooth, with no focal swelling or subcutaneous gas; the cranial wall is partly obscured by the shoulders.
> 3. Osseous structures: No visible fracture or destructive lesion in the ribs, sternum, thoracic vertebrae or included shoulder girdle; overlapping bones limit detail.
> 4. Diaphragm and cranial abdomen: The diaphragmatic contour is smooth and the visible costophrenic recesses are sharp. No gross abnormality in the limited cranial abdominal field.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, pleural gas, fluid or widened fissures on LL.
> 6. Mediastinum: No gross widening or focal contour bulge on LL. Transverse width and lateral shift are not assessable; individual lymph nodes are not resolved.
> 7. Trachea and bronchi: The tracheal air column follows an expected course and is patent to the carina. No gross narrowing of the visible proximal main bronchi; overlap limits detail.
> 8. Esophagus: Not separately delineated. No visible distension, radiopaque foreign body or adjacent mass effect on LL; the lumen is not assessable.
> 9. Heart: The cardiac silhouette is within expected size limits on LL, with smooth contours, expected position and sternal contact, and separation from the diaphragm. Chamber-specific enlargement is not reliably assessed.
> 10. Vessels: Visible great-vessel contours are unremarkable, and discernible pulmonary vessels taper without gross enlargement. Arteries and veins cannot be compared reliably throughout on LL.
> 11. Lungs: Adequate volume and generally uniform aeration, with mild central bronchovascular markings but no definite bronchial thickening, focal consolidation or discrete nodule. Superimposition limits detection of subtle lesions.
> 12. Incidental findings and devices: No visible radiopaque device or other incidental thoracic finding.
> 
> Impression: No definite thoracic abnormality on this single LL view. Structures not resolved on this projection cannot be considered normal on that basis alone.

**Opus · Q3 · 2 · LL · -**

> Feline thorax, single left lateral (LL) projection; no history. All findings are limited by the single view. Without an orthogonal view, lesions cannot be lateralised and summation cannot be excluded.
> 
> 1. Technical quality: Adequate. Rib heads are superimposed, so rotation is minimal. Inspiration is good: the lung extends caudally to about T12-T13 and there is a clear cardio-diaphragmatic gap. Exposure is adequate. The field includes the thoracic inlet to the cranial abdomen. Forelimbs are not fully extended, so the cranial thorax is partly summated with the shoulder musculature. Mild uncertainty only.
> 
> 2. Thoracic wall and soft tissues: No visible change. Subcutaneous and muscular margins are smooth, with no gas, mass or swelling. Low uncertainty.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible change. Mild ventral spondylosis cannot be excluded in the mid-thoracic spine and should be confirmed. No fracture or lytic lesion is seen. Scapulae and humeri are only partly assessable because of superimposition. Low to moderate uncertainty.
> 
> 4. Diaphragm and cranial abdomen: No visible change. The diaphragmatic contour is smooth and continuous. Costophrenic recesses are lucent. The liver does not appear enlarged. Gastric and intestinal gas is normal. Low uncertainty.
> 
> 5. Pleural space: No visible change. Lung margins reach the chest wall. There are no fissure lines, no retraction and no free gas. Small effusion or small pneumothorax cannot be fully excluded on one view. Low to moderate uncertainty.
> 
> 6. Mediastinum: No visible change on lateral view. Width cannot be assessed without a VD/DV view. No mass is seen in the cranial mediastinum. Sternal and tracheobronchial lymph nodes are not visibly enlarged. Moderate uncertainty because width is not assessable.
> 
> 7. Trachea: No visible change. The course is normal, diverging from the spine, and the lumen is uniform. The carina is at about T5-T6. Main bronchi are not distorted. Dynamic collapse cannot be assessed. Low uncertainty.
> 
> 8. Esophagus: Not visualised. No gas dilation and no radiopaque foreign material are seen. Non-visualisation does not exclude disease. Moderate uncertainty.
> 
> 9. Cardiac silhouette: No visible change. Size and shape are within normal limits for a cat, with sternal contact about 2.5 intercostal spaces and normal cardiac height. The position is normal. Mild ventrodorsal enlargement cannot be excluded without an orthogonal view. Moderate uncertainty.
> 
> 10. Great vessels and pulmonary vessels: No visible change. The aorta and caudal vena cava are normal in size. Cranial lobar artery and vein are comparable in size and taper normally. Low to moderate uncertainty.
> 
> 11. Lungs: Volume is normal. Opacity is within normal limits overall. There is a faint, mild bronchial or bronchointerstitial pattern in the caudodorsal lung field, which is equivocal. No alveolar pattern, nodule or mass is seen. Small or superimposed lesions cannot be excluded. Moderate uncertainty for the subtle bronchial component.
> 
> 12. Incidental findings and devices: No devices. No incidental abnormality is seen in the included abdomen. Low uncertainty.
> 
> IMPRESSION: No definite thoracic abnormality on this single left lateral view. A possible mild bronchial pattern is equivocal; consider it in context, for example feline lower airway disease. Mediastinal width, lateralisation of findings and subtle pleural or pulmonary disease cannot be assessed on one projection. Recommend right lateral and DV/VD views if clinically indicated.

**GPT · Q3 · 2 · VD · -**

> 1. Technique — Single VD view with minimal rotation, adequate inspiration and diagnostic exposure. The entire thorax and part of the cranial abdomen are included; no side marker is visible.
> 2. Thoracic wall and soft tissues — Body wall contours are symmetric, with no visible focal swelling, mass or subcutaneous gas.
> 3. Bones and shoulder girdle — No visible fracture or focal bone lesion in the ribs, vertebrae or included shoulder girdle; the sternum is obscured by spinal superimposition.
> 4. Diaphragm and cranial abdomen — Smooth, continuous visible diaphragmatic margins and sharp costophrenic angles; no gross abnormality in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space — Lung margins reach the chest wall without retraction or widened fissure lines; no visible pneumothorax or pleural effusion.
> 6. Mediastinum and lymph nodes — Mediastinum is near midline without visible widening or contour bulge; lymph nodes are not individually resolved.
> 7. Trachea and main bronchi — The visible tracheal air column is near midline without gross narrowing; the carina and main bronchi are only partly resolved due to superimposition.
> 8. Esophagus — Not separately delineated; no visible gas or soft-tissue distension along its expected course. The wall and lumen are not assessable.
> 9. Cardiac silhouette — Smooth, ovoid and near midline, without convincing enlargement or focal contour bulge; sternal contact and depth are not assessable on VD.
> 10. Great and pulmonary vessels — Visible pulmonary vessels taper without conspicuous enlargement; individual artery–vein pairs and great vessel origins are incompletely resolved.
> 11. Lungs — Well expanded and fairly symmetrically aerated, with mild perihilar bronchovascular markings but no definite abnormal airway pattern, focal consolidation, mass or nodule visible on this view.
> 12. Incidental findings and devices — Paired slender mineral opacities at the thoracic inlet are consistent with feline clavicles; no device is visible.
> Impression — No convincing thoracic abnormality on this single VD projection. Superimposition and nonvisualization do not exclude disease.

**Opus · Q3 · 2 · VD · -**

> 1. Technical quality: VD single projection, forelimbs extended cranially; sternum largely superimposed on spine, mild rotation not excluded but no marked obliquity. Inspiration appears adequate (diaphragm caudal to heart, lungs well aerated). Exposure adequate, slightly limited in cranial mediastinum by superimposition. Field of view includes thoracic inlet to cranial abdomen; caudolateral costophrenic regions included. Single view limits all conclusions.
> 2. Thoracic wall/soft tissues: Symmetric subcutaneous and muscular soft tissues; no visible gas, swelling or mineralisation. No visible change.
> 3. Skeleton: Ribs, visible vertebrae, scapulae, humeri and clavicles (thin linear mineral structures at the inlet, normal feline clavicles) without visible fracture or lysis. Sternum superimposed on spine, not assessable. Spondylosis cannot be assessed on VD alone.
> 4. Diaphragm/cranial abdomen: Diaphragmatic cupola smooth and continuous, costophrenic angles sharp and air-filled. Cranial abdomen: liver/gastric silhouettes without visible abnormality; limited assessment.
> 5. Pleural space: Lung margins reach the chest wall; no visible fissure lines, retraction or pleural fluid/gas. No visible change; small-volume effusion not excluded on single view.
> 6. Mediastinum: Normal width and midline position; cranial mediastinum partly obscured by spine/sternum. Lymph nodes not visualised; assessment limited, nonvisualisation does not exclude enlargement.
> 7. Trachea: Lumen faintly visible, midline to slightly right, superimposed on spine; carina and main bronchi not clearly assessable on this projection.
> 8. Esophagus: Not visualised; no visible gas dilation. Not fully assessable.
> 9. Cardiac silhouette: Oval, smoothly marginated, approximately midline/slightly left, width within expected range for a cat (roughly less than half thoracic width); no focal bulge (e.g. biatrial &#x27;valentine&#x27; shape) evident. No visible change; size assessment limited without lateral view and VHS.
> 10. Great vessels/pulmonary vessels: Aortic arch not distinctly visible; caudal lobar arteries and veins faintly seen crossing the 9th ribs, not visibly enlarged or tortuous. Partially assessable.
> 11. Lungs: Symmetric aeration and volume; faint bronchial and interstitial markings within expected range for a cat, possibly mild bronchial pattern in caudal lobes, equivocal. No focal nodules, masses or alveolar pattern seen. Small lesions superimposed on heart/spine cannot be excluded.
> 12. Incidental/devices: No devices or foreign material. Clavicles noted as normal.
> Impression: No definitive radiographic abnormality on this single VD view. Equivocal mild bronchial markings in caudal lungs, of uncertain significance. Cardiac size, mediastinum, trachea and sternum incompletely assessable; recommend orthogonal (right/left lateral) views for complete evaluation.

**GPT · Q3 · 3 · LL · -**

> 1. Technique — Single left lateral projection with mild rotation (paired ribs slightly offset). Lung inflation and exposure are adequate. The thorax and part of the cranial abdomen are included; shoulder overlap limits the thoracic inlet.
> 2. Thoracic wall and soft tissues — Visible contours are smooth, without focal swelling or subcutaneous gas; the two sides cannot be assessed separately.
> 3. Bones — No visible fracture, destructive lesion, or malalignment of the ribs, sternum, or thoracic vertebrae. The included shoulder girdle is partly obscured by superimposition.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contours are smooth and the projected costophrenic recesses are sharp, with no visible herniation. Mild gastrointestinal gas is present; the abdomen is only partly included.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction, widened fissures, or pleural opacity. No visible pneumothorax or effusion; small volumes may be occult.
> 6. Mediastinum — No visible contour bulge or mass effect on the lateral view. Transverse width and lateral position are not assessable; lymph nodes are not separately resolved.
> 7. Trachea and central bronchi — The tracheal air column is patent and follows the expected course. No gross carinal displacement or mainstem narrowing is visible; bronchial detail is limited by overlap.
> 8. Esophagus — Not separately delineated. No visible gas or fluid distension or adjacent mass effect; the wall and nondistended lumen are not assessable.
> 9. Cardiac silhouette — Smooth, normally positioned, and not visibly enlarged on this lateral view. Sternal contact is not increased, and the caudal cardiac border remains distinct from the diaphragm; transverse dimensions are not assessable.
> 10. Vessels — The visible aortic contour and caudal vena cava are not enlarged. Discernible pulmonary vessels taper without obvious enlargement; paired artery–vein comparisons are limited by overlap.
> 11. Lungs — Adequate volume and generally uniform aeration, with no definite abnormal bronchial pattern, focal consolidation, or discrete nodule. Superimposition limits assessment of subtle or side-specific lesions.
> 12. Incidental findings and devices — No additional incidental finding, radiopaque foreign body, or device is visible.
> Impression — No definite thoracic abnormality visible on this single left lateral projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · -**

> Feline thorax, single left/right lateral (LL) projection; findings limited by single view.
> 
> 1. Technical: Good inspiration (diaphragm caudal to ~T12-13, wide cardiodiaphragmatic gap). Exposure adequate. Mild rotation suggested by slightly non-superimposed rib heads; low impact. Field includes thoracic inlet to cranial abdomen; cranial cervical region and forelimbs partly superimposed. Interpretation: diagnostic. Uncertainty: low.
> 2. Thoracic wall and soft tissues: No visible change; symmetric subcutaneous fat, no gas or mass. Interpretation: normal. Uncertainty: low.
> 3. Skeleton: Ribs, sternebrae and thoracic/lumbar vertebrae show no visible fracture, lysis or proliferation. Mild sternal segment alignment variation, likely normal. Scapulae partly superimposed cranially, incompletely assessable. Interpretation: no visible change. Uncertainty: low-moderate.
> 4. Diaphragm and cranial abdomen: Smooth, well-defined crura and cupula. Liver within costal arch; gastric gas and small intestine and colon content unremarkable. Interpretation: no visible change. Uncertainty: low.
> 5. Pleural space: No fissure lines, no retraction of lung margins, no pleural fluid or free gas seen. Interpretation: no visible change. Small effusion or pneumothorax is not excluded on one view. Uncertainty: low-moderate.
> 6. Mediastinum: Normal width on lateral view, normal position. Cranial mediastinum mildly obscured by superimposition. Sternal and tracheobronchial lymph nodes are not visibly enlarged. Width and shift cannot be fully assessed without a VD/DV view. Interpretation: no visible change. Uncertainty: moderate.
> 7. Trachea: Normal diameter and smooth dorsal-to-ventral course, with no visible narrowing or displacement. Carina at ~T5-6. Main bronchi not separately resolved. Interpretation: no visible change. Uncertainty: low.
> 8. Esophagus: Not visualized; no gas dilation or soft-tissue mass along its course. Interpretation: no visible change. Nonvisualization does not exclude disease. Uncertainty: moderate.
> 9. Cardiac silhouette: Normal size, about 2-2.5 intercostal spaces craniocaudally, with normal shape and contours. Normal sternal contact for a cat; no left atrial bulge or tracheal elevation. Interpretation: no visible change. Mild cardiomyopathy cannot be excluded radiographically. Uncertainty: moderate.
> 10. Great vessels: Aorta normal in course and diameter. Caudal vena cava normal. Cranial lobar artery and vein pair is visible and similar in size, not enlarged. Caudal lobar vessels are not assessable without a DV view. Interpretation: no visible change. Uncertainty: moderate.
> 11. Lungs: Well inflated with normal radiolucency. Mild fine bronchial and interstitial markings, mainly caudodorsal, within normal limits for a cat or at most minimal. No alveolar pattern, nodules or masses identified. Interpretation: no visible change; minimal bronchial pattern equivocal (e.g., early feline lower airway disease cannot be excluded). Small nodules and lesions in the dependent lung may be masked on a single lateral. Uncertainty: moderate.
> 12. Incidental findings and devices: No devices or foreign material. No other incidental changes identified.
> 
> Impression: No significant radiographic thoracic abnormality on this single lateral view. The cardiac silhouette, pleural space and lung fields appear within normal limits; at most a minimal, equivocal bronchial pattern is present. A single projection limits assessment, so an orthogonal (DV/VD) and opposite lateral view are recommended if clinically indicated.

**GPT · Q3 · 3 · VD · -**

> 1. Technique — Single VD view with minimal rotation, adequate inspiration and diagnostic exposure; the entire thorax and part of the cranial abdomen are included. No side marker is visible.
> 2. Thoracic wall and soft tissues — Soft tissues are grossly symmetric, with no visible swelling, mass or subcutaneous gas.
> 3. Osseous structures — No visible focal abnormality of the ribs, thoracic vertebrae or included shoulder girdle; the sternum is obscured by superimposition and not adequately assessed.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic margins and sharp costophrenic angles; no gross abnormality in the limited included cranial abdomen.
> 5. Pleural space — Lung margins extend to the chest wall without retraction, widened fissures or pleural opacity; no visible pneumothorax or effusion.
> 6. Mediastinum — No visible widening, shift or focal contour bulge; individual lymph nodes are not resolved, so mild enlargement cannot be excluded.
> 7. Trachea and main bronchi — Visible tracheal lumen is near midline without obvious narrowing; the carina and proximal main bronchi are partly obscured and not fully assessed.
> 8. Esophagus — Not separately delineated; no visible gas or fluid distention or adjacent mass effect. Nondistending esophageal disease cannot be assessed.
> 9. Cardiac silhouette — Smooth, elongated oval silhouette with the apex slightly left of midline; no convincing enlargement or abnormal lateral chest-wall contact. Sternal contact cannot be assessed on VD.
> 10. Thoracic vessels — Visible pulmonary vessels taper without convincing arterial or venous enlargement; the great vessels are not individually resolved.
> 11. Lungs — Well expanded, with mild diffuse bronchial prominence (scattered thin rings and parallel lines); no visible focal consolidation, nodule or lobar volume loss. The bronchial change is subtle on this single view.
> 12. Incidental findings and devices — Paired slender clavicles are normal feline anatomy; no visible device or foreign material.
> 
> Impression: Mild, nonspecific bronchial prominence. No visible focal pulmonary, pleural or overt cardiac abnormality on this single VD view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · VD · -**

> Feline thorax, single VD projection, no history. Findings are limited to this one view; a lateral view would be needed to confirm or exclude many of them.
> 
> 1. Technical: VD view with forelimbs extended. Sternum is superimposed on the spine, so rotation is minimal. Inspiration appears adequate, with the diaphragm at about T10-T11. Exposure is acceptable for the lungs. The field of view includes the thoracic inlet to the cranial abdomen. A single view limits assessment of every region.
> 
> 2. Thoracic wall/soft tissues: Symmetric, with no visible swelling, gas or mineralisation. No visible change.
> 
> 3. Skeleton: Ribs, vertebrae and shoulder joints appear intact, with no visible fracture or lysis. The sternum is superimposed on the spine and cannot be assessed. Linear metallic densities at the cervicothoracic level are most likely external (collar or positioning material) rather than implants; this is uncertain.
> 
> 4. Diaphragm/cranial abdomen: Smooth, symmetric diaphragmatic cupula. Costophrenic angles are sharp. Visible liver and gastric region are unremarkable. No visible change.
> 
> 5. Pleural space: No fissure lines, no retraction of lung margins and no pleural fluid or gas evident. No visible change. A small volume of fluid cannot be excluded on a single VD view.
> 
> 6. Mediastinum: Normal width and midline position. Cranial mediastinum is not widened. Lymph nodes are not individually seen; this cannot be assessed on this view.
> 
> 7. Trachea: Midline, lumen visible over the spine with no evident narrowing. Carina and main bronchi are poorly seen because of superimposition. Partly assessable only.
> 
> 8. Esophagus: Not visualised. No gas or contrast dilation evident. Not assessable; nonvisualisation is normal and does not exclude disease.
> 
> 9. Cardiac silhouette: Oval, midline to slightly left. Width appears within normal limits relative to the thorax, with no obvious valentine shape or focal bulge. No visible change. Size assessment is limited without a lateral view or VHS.
> 
> 10. Vessels: Aorta is not prominent. Caudal lobar arteries and veins are partly visible and not obviously enlarged. Detailed assessment is limited, so this region is unclear.
> 
> 11. Lungs: Symmetric volume. There is a mild diffuse bronchial-to-unstructured interstitial pattern, mainly in the caudal lung fields, with faint bronchial markings. This may be normal for age or exposure, or mild lower airway disease (e.g. feline asthma); the finding is uncertain. No focal mass, alveolar pattern or consolidation is visible.
> 
> 12. Incidentals/devices: Linear metallic external objects as described in item 3. No medical devices identified.
> 
> Impression: There is no definite major thoracic abnormality on this single VD view. A possible mild diffuse bronchointerstitial pattern is of uncertain significance; consider early lower airway disease versus a normal variant. A lateral (preferably orthogonal pair) view is recommended to assess the heart, trachea, sternum and pleural space and to confirm these findings.

### Case-004

**GPT · Q1 · 1 · LL · -**

> Pleural space: No visible abnormality on the single left lateral view; no widened pleural fissures, peripheral fluid opacity, or lung margin retraction. Trace fluid or gas cannot be reliably assessed on this view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 1 · LL · +**

> Feline thorax, single left/right lateral (LL) projection; no history provided. Pleural space only.
> 
> Pleural fluid: Visible abnormality. A homogeneous soft-tissue opacity fills the ventral and cranioventral thorax. It effaces the cardiac silhouette and the ventral diaphragmatic outline. The lung margins are retracted dorsally, with rounded, scalloped caudoventral lung borders separated from the sternum and diaphragm. Interpretation: most consistent with moderate pleural effusion; the fluid type cannot be determined radiographically. Uncertainty: moderate. A single view cannot confirm whether it is bilateral or symmetric.
> 
> Cranial mediastinum and pleural mass: Unclear. The cranioventral soft-tissue opacity may be fluid alone, or it may mask a cranial mediastinal or pleural mass. Tracheal position is not clearly diagnostic on this view. A mass cannot be excluded.
> 
> Pneumothorax: No visible change. No gas-dense space without lung markings is seen. The cardiac silhouette is not visibly elevated from the sternum, although that sign is limited because the heart is effaced. Uncertainty: low to moderate. A small pneumothorax is not excluded on one projection.
> 
> Pleural fissure lines and thickening: Not assessable. The fluid overlies the region, and the projection is limited.
> 
> Cardiac silhouette (relevant to pleural interpretation): Not assessable. Its margins are effaced by the pleural fluid opacity; this does not mean the heart is normal.
> 
> Impression: Findings are consistent with moderate pleural effusion, with dorsal retraction and rounding of the lung lobes. An underlying cranial mediastinal mass, cardiac disease or other cause cannot be assessed or excluded. No visible pneumothorax. Recommend thoracic ultrasound and thoracocentesis with fluid analysis. Repeat radiographs after drainage, including a DV/VD view, to evaluate the heart, mediastinum and lungs.

**GPT · Q1 · 1 · DV · -**

> Pleural space: No visible abnormality on the single DV view. Costophrenic angles are sharp, with no pleural fissure widening, lung-margin retraction, or peripheral gas without vascular markings. Small volumes of pleural fluid or gas cannot be excluded.
> Impression: No visible pleural effusion or pneumothorax on this projection.

**Opus · Q1 · 1 · DV · +**

> Feline thorax, single DV projection, whole-body image; the cranial thorax is superimposed by the scapulae and forelimb soft tissues. Pleural space: Visible abnormality, suspected. The cranial and mid thorax is diffusely soft-tissue opaque. The cardiac silhouette is not clearly delineated (effaced). Aerated lung is confined to narrow triangular regions paracentral and caudodorsal near the diaphragm. The lung margins appear rounded and possibly retracted from the lateral thoracic wall in the caudal fields. Interpretation: findings are compatible with pleural effusion, most likely bilateral with cranial predominance. A cranial mediastinal mass, possibly with secondary effusion, is a main differential. Superimposed scapular and forelimb soft tissue is a confounder. Uncertainty: moderate. Without a lateral or orthogonal view, effusion cannot be distinguished from a mediastinal mass or reduced inflation. Discrete interlobar fissure lines are not confidently identified. Pneumothorax: no visible change. There is no gas lucency without vascular markings along the thoracic wall and no lung retraction with a free-gas border. Small-volume pneumothorax is not excluded on a single DV view. Lateral and costophrenic regions: caudal recesses partly assessable. The diaphragmatic outline is visible bilaterally. Possible soft tissue between the lung and the caudolateral thoracic wall is unclear. Impression: Diffuse cranial and mid-thoracic soft-tissue opacity with an effaced cardiac silhouette and reduced, retracted aerated lung volume. This is suspicious for pleural effusion, and a cranial mediastinal mass is the main differential. No visible pneumothorax. Assessment is limited by the single projection and superimposition. Recommend orthogonal right and left lateral views and thoracic ultrasound, with thoracocentesis if effusion is confirmed.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible fissural widening, pleural fluid opacity, or lung margin retraction. The pleural space is assessable on this left lateral view, but small volumes of fluid or gas may not be visible.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this single projection.

**Opus · Q1 · 2 · LL · -**

> Pleural space (caudodorsal/caudal thorax): lung margins reach the thoracic wall and diaphragm; no lung retraction, scalloped margins, widened interlobar fissure lines, or free gas seen. Interpretation: no visible change in this region. Uncertainty: low to moderate; a small volume of effusion or pneumothorax cannot be excluded on a single lateral view.
> Pleural space (cardiophrenic/ventral thorax): the cardiophrenic angle is air-filled and the cardiac and diaphragmatic outlines are visible; no ventral fluid opacity or border effacement is evident. Interpretation: no visible change. Uncertainty: moderate.
> Pleural space (cranioventral thorax): the forelimbs and their soft tissues are not pulled cranially and overlap the cranial thorax. This adds soft-tissue opacity to the cranial mediastinal and pleural region. Interpretation: not assessable; the cranial pleural space cannot be reliably evaluated, and a cranial mediastinal or pleural opacity can neither be confirmed nor excluded. Uncertainty: high.
> Impression: no visible pleural effusion or pneumothorax in the assessable caudal and ventral thorax. The cranioventral pleural space is not assessable because of forelimb superimposition. A single lateral projection limits sensitivity. If pleural disease is suspected, an orthogonal view (DV/VD), a repeat lateral with the forelimbs extended cranially, or thoracic ultrasound is recommended.

**GPT · Q1 · 2 · DV · -**

> Pleural space (single DV view): Sharp costophrenic angles, with no visible pleural fissure widening or lung margin retraction. No visible pleural abnormality; small volumes of pleural fluid or gas cannot be reliably assessed on this view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this projection; small volumes are not excluded.

**Opus · Q1 · 2 · DV · -**

> Pleural space: Lung margins reach the thoracic wall bilaterally in the mid and caudal thorax. Costophrenic angles appear sharp, with no visible interlobar fissure lines, lung lobe retraction, rounded lobe margins, scalloping or free gas outlining retracted lungs. Interpretation: no visible pleural effusion or pneumothorax in the mid and caudal thorax; moderate confidence. Cranial thorax: overlap of the scapulae, forelimb soft tissues and spine limits assessment of the cranial pleural space, so it is only partly assessable. Small-volume effusion or pneumothorax cannot be excluded on a single DV projection, and nonvisualization does not exclude disease. Impression: no visible pleural space abnormality on this single DV view. Assessment of the cranial thorax is limited and small-volume pleural fluid or gas cannot be excluded. Orthogonal lateral views would be needed for a complete assessment.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible fissure widening, lung lobe retraction, or pleural gas; the cranioventral pleural margin is partly obscured by the forelimbs, and trace fluid or gas cannot be excluded on this single LL view.
> Impression: No radiographically visible pleural effusion or pneumothorax.

**Opus · Q1 · 3 · LL · +**

> Feline thorax, single left/right lateral (LL) projection; no history. Assessment is limited to the pleural space and to this one view.
> 
> Pleural space – fluid: Visible abnormality. Homogeneous soft-tissue opacity fills the ventral thorax from the thoracic inlet to the diaphragm and effaces the cardiac silhouette and the ventral diaphragmatic outline. Aerated lung is confined dorsally, with rounded, retracted ventral and caudal lobar margins and apparent widened, scalloped interlobar borders. This is most consistent with moderate pleural effusion. Uncertainty is moderate: the fluid type cannot be determined radiographically, and a cranial mediastinal or ventral thoracic mass or consolidated lung could contribute to the opacity.
> 
> Pleural space – gas (pneumothorax): No visible change. There is no free gas lucency without lung markings and no clear separation of the heart from the sternum, although the effaced cardiac silhouette limits this. Uncertainty is moderate, and a small pneumothorax is not excluded on a single lateral view.
> 
> Pleural space – masses and nodules: Unclear. Any pleural or mediastinal mass would be obscured by the ventral fluid opacity, so a mass cannot be assessed. Not seeing one does not exclude one.
> 
> Pleural space – laterality and volume: Not assessable. Side, symmetry and true volume cannot be judged without an orthogonal view (VD/DV).
> 
> Impression: Findings are consistent with moderate pleural effusion, with retraction of the lung lobes and effacement of the cardiac silhouette. An underlying cranial mediastinal mass, cardiac disease or lung pathology cannot be excluded. Recommend an orthogonal view, thoracic ultrasound and thoracocentesis with fluid analysis, then repeat radiographs after drainage.

**GPT · Q1 · 3 · DV · -**

> Pleural space: No visible abnormality on the single DV view. Costophrenic angles are sharp, with no pleural fissure widening or lung retraction. Small volumes of pleural fluid or air cannot be excluded on this projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 3 · DV · +**

> Feline thorax, single DV projection (whole-body study), no history. Interpretation is limited by the single view and by the thorax being only part of the image.
> 
> Pleural space: Soft-tissue opacity appears to lie between the lung margins and the thoracic wall, most marked cranially and laterally. The aerated lung seems to form narrow lucent wedges beside the spine, apparently pulled away from the ribs. The cardiac silhouette and the cranial mediastinal borders are poorly defined or obscured. The caudolateral costophrenic angles appear somewhat blunted. These findings suggest pleural fluid, i.e. pleural effusion, possibly mild to moderate and bilateral. Uncertainty is moderate. Thick soft tissue of the thoracic wall or fat, superimposed forelimb and shoulder soft tissues, positioning or expiration could mimic this pattern. No pneumothorax is evident: lung markings appear to extend toward the periphery caudally, and no free gas lucency is seen. A small pneumothorax cannot be excluded on this view. No pleural mass is identified, but a mass could be hidden within the opacity.
> 
> Cardiac silhouette and mediastinum: Not adequately assessable because the borders are obscured. Size and shape cannot be evaluated, which does not exclude cardiac disease.
> 
> Lungs: The caudal lung fields are lucent with no clear focal pattern. The cranial lung fields cannot be assessed because of the overlying opacity.
> 
> Impression: Suspected bilateral pleural effusion (moderate confidence), with the cardiac silhouette obscured. No evident pneumothorax. Recommend orthogonal lateral views and thoracic ultrasound, with thoracocentesis if clinically indicated, to confirm the effusion and investigate its cause.

**GPT · Q3 · 1 · LL · -**

> 1. Technique — Single left lateral (LL) view includes the thoracic inlet through the diaphragm. Exposure is adequate; mild rotation, modest lung inflation, and shoulder overlap limit cranial thoracic detail.
> 2. Thoracic wall and soft tissues — Visible contours are smooth, without focal swelling or subcutaneous gas; the cranial wall is partly obscured by the shoulders on LL.
> 3. Bones — No visible fracture, aggressive bone lesion, or malalignment of the included ribs, sternum, vertebrae, or shoulder girdle; superimposition limits assessment of individual ribs and shoulders.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contour is continuous where seen, and the visible caudoventral costophrenic recess is sharp. The stomach contains mottled ingesta and gas; the abdomen is only partly included.
> 5. Pleural space — Lung margins are not visibly retracted, and there are no widened fissures or pleural fluid lines. No visible effusion or pneumothorax on LL; small volumes may not be apparent.
> 6. Mediastinum — No focal contour bulge or visible displacement. Transverse width and lateral position cannot be assessed on LL; lymph nodes are not separately delineated.
> 7. Trachea and main bronchi — The tracheal air column follows an expected course without visible focal narrowing. The carina and proximal main bronchi are partly seen; overlap limits detailed assessment.
> 8. Esophagus — Not separately delineated; no visible gas or soft-tissue distension along its expected course. The wall and nondistended lumen are not assessable on LL.
> 9. Cardiac silhouette — Size and shape are within expected limits on LL, without visible displacement or excessive sternal or diaphragmatic contact. Transverse size is not assessable.
> 10. Great and pulmonary vessels — Visible aortic and caudal vena caval contours are not conspicuously enlarged. No obvious enlargement of the visible pulmonary vessels; artery–vein comparison is limited by overlap.
> 11. Lungs — Modest inflation with mild cranial opacity where the shoulders overlap. No convincing bronchial pattern, focal consolidation, or discrete nodule in the evaluable lung; subtle or superimposed lesions cannot be excluded.
> 12. Incidental findings and devices — No radiopaque device or other incidental thoracic finding is visible on this projection.
> Impression: No definite thoracic abnormality on this single LL view. Mild cranial opacity is favored to reflect superimposition and modest inflation. Nonvisualization on one projection does not exclude disease.

**Opus · Q3 · 1 · LL · +**

> Feline thorax, single right/left lateral (LL) projection; no orthogonal view, so lateralisation and some findings are limited.
> 
> 1. Technical: Thorax and most of the abdomen are included; the cranial thoracic inlet and thoracic limbs overlap the cranial thorax. Rib heads look fairly superimposed, so there is no marked rotation. Inspiration is moderate. Exposure is adequate. Ventral thoracic detail is limited by the soft-tissue opacity described below.
> 
> 2. Thoracic wall and soft tissues: No visible change. No subcutaneous gas or mass is seen. Body condition appears moderate.
> 
> 3. Skeleton: No visible change in ribs, vertebrae or included scapulohumeral region. The sternum is partly obscured by overlying limbs and soft tissue; it cannot be fully assessed.
> 
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic outline is visible. The ventral and cupular outline is effaced by intrathoracic fluid or soft-tissue opacity, with a rounded liver/diaphragm contour. The cranial abdomen shows a stomach containing ingesta and gas, a faecal-filled colon, and adequate serosal detail. No visible change otherwise; liver size is uncertain.
> 
> 5. Pleural space: Abnormal. There is homogeneous soft-tissue opacity in the ventral thorax. Lung margins are rounded, scalloped and retracted dorsally and away from the sternum and chest wall, with the aerated lung confined to the dorsocaudal field. This is consistent with moderate pleural effusion (high confidence). Fissure lines are poorly defined.
> 
> 6. Mediastinum: The cranial ventral mediastinum is diffusely soft-tissue opaque with border effacement. A cranial mediastinal mass (e.g. lymphoma or thymoma) cannot be distinguished from effusion on this single view; this is unclear. Sternal and tracheobronchial lymph nodes cannot be assessed.
> 
> 7. Trachea: The trachea is dorsally displaced and runs close to and nearly parallel with the spine. The lumen is patent with no visible narrowing. Carina and main bronchi are poorly seen. The displacement suggests a cranial mediastinal mass or effusion, or possibly cardiomegaly; it is not specific.
> 
> 8. Oesophagus: Not visualised; no dilation is seen. This is limited assessment, not exclusion of disease.
> 
> 9. Cardiac silhouette: Not assessable. Margins are effaced by the pleural or mediastinal opacity, so size and shape cannot be determined. Nonvisualisation does not exclude cardiomegaly or mass.
> 
> 10. Vessels: The caudal vena cava and aorta are partly visible dorsally. Pulmonary arteries and veins cannot be reliably assessed.
> 
> 11. Lungs: Pulmonary volume is reduced from compression and retraction. The aerated dorsocaudal lung shows a mild interstitial/bronchial pattern without definite focal lesion. Ventral lung is not assessable, and partial collapse or masses may be hidden.
> 
> 12. Incidental findings and devices: No devices are seen.
> 
> Impression: Moderate pleural effusion with retracted lung lobes and dorsal tracheal displacement. Cardiac silhouette and cranial mediastinum are obscured, so a cranial mediastinal mass and cardiac disease cannot be excluded. Recommend thoracocentesis with fluid analysis, thoracic ultrasound or echocardiography, and repeat orthogonal views after drainage.

**GPT · Q3 · 1 · DV · -**

> 1. Technique — Single DV projection with mild rotation, adequate lung inflation and diagnostic exposure. The entire thorax is included; wide collimation also includes much of the abdomen and limbs.
> 2. Thoracic wall and soft tissues — No visible focal swelling, subcutaneous gas or chest wall defect on this view.
> 3. Skeleton — No visible fracture or focal osseous lesion in the ribs, thoracic vertebrae or included shoulder girdles. The sternum is superimposed on the spine and not independently assessable.
> 4. Diaphragm and cranial abdomen — Smooth visible diaphragmatic contour and sharp costophrenic angles; no gross abnormality in the included cranial abdomen, which is only summarily assessed.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction, fissure lines or pleural fluid; no visible pneumothorax or effusion.
> 6. Mediastinum — No gross widening, displacement or focal contour bulge after allowing for rotation. Individual lymph nodes are not resolved.
> 7. Trachea and main bronchi — Visible tracheal air column is near midline without obvious narrowing; the carina and main bronchi are incompletely resolved.
> 8. Esophagus — Not separately visualized; no visible gas dilation or paraesophageal mass effect. The esophageal wall and lumen are not assessable.
> 9. Heart — Smooth, ovoid silhouette with a leftward apex and no obvious enlargement or focal bulge on DV. Sternal contact and dorsoventral dimensions are not assessable.
> 10. Vessels — No obvious enlargement of the visible pulmonary vessels or gross great-vessel contour abnormality. Artery-to-vein comparison and individual great-vessel assessment are limited by overlap.
> 11. Lungs — Adequate volume with largely uniform aeration. No convincing diffuse airway pattern, focal consolidation or discrete nodule; subtle lesions may be obscured by superimposition.
> 12. Incidental findings and devices — Linear radiopaque structure with external material at the right distal forelimb, compatible with a peripheral IV catheter. No intrathoracic device visible.
> Impression — No definite cardiopulmonary abnormality on this mildly rotated single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · DV · -**

> Feline thorax, single DV projection, no history; whole-body image. 1. Technical quality: Whole-body collimation with the beam not centred on the thorax. Inspiration appears adequate, with the diaphragm at about the T12–T13 level. Spine and sternum are approximately superimposed, so rotation is at most mild. Thoracic exposure is diagnostic, but the cranial thorax is superimposed by the scapulae and forelimb soft tissues. The thorax is fully included. Single view limits all conclusions. 2. Thoracic wall and soft tissues: Symmetric soft tissues with no visible swelling, gas or mineralisation. Assessable; no visible change. 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs, vertebrae and both scapulae/humeri show no visible fracture or lysis. The sternum is superimposed on the spine and cannot be assessed on DV. No visible change, except sternum not assessable. 4. Diaphragm and cranial abdomen: The diaphragmatic cupula is smoothly marginated and the costophrenic angles are sharp. Gastric and intestinal gas and liver are visible without obvious hepatomegaly. A large homogeneous soft-tissue opacity occupies the mid-abdomen (image-left) and displaces bowel; this is outside the thorax and indeterminate (organomegaly, mass, distended viscus or fluid). Uncertainty is moderate. 5. Pleural space: Lung margins contact the thoracic wall and no fissure lines, retraction or free gas are seen. No visible effusion or pneumothorax, though small volumes cannot be excluded on one view. 6. Mediastinum: Width is narrow and midline. The cranial mediastinum is partly obscured by superimposition, so lymph nodes are not assessable. Otherwise no visible change. 7. Trachea: The trachea is largely superimposed on the spine on DV. Course, lumen and carina are not reliably assessable. 8. Esophagus: Not visible, which is expected. No gas or mass is seen, but this view cannot assess it. 9. Cardiac silhouette: Poorly defined and narrow, largely superimposed on the spine, possibly small. Microcardia is possible (hypovolaemia/dehydration), but positioning and the single projection limit assessment. Low–moderate confidence; size is not reliably assessable. 10. Great vessels and pulmonary vessels: Peripheral pulmonary vessels appear thin. The aorta and caudal vena cava are not clearly delineated. Possible hypovascularity is equivocal. 11. Lungs: Volume is adequate. Lung fields are fairly lucent without focal nodules, alveolar pattern or marked bronchial pattern. The cranial lobes are partially obscured. No visible pulmonary change in the assessable regions. A mild interstitial or subtle bronchial pattern cannot be excluded. 12. Incidental findings and devices: A linear metallic catheter/stylet with bandage and tape is present on the antebrachium of the image-right forelimb (marker &#x27;D&#x27;). An abdominal intestinal gas and faecal pattern is noted. Impression: No definitive thoracic abnormality is seen on this single DV view. The cardiac silhouette is narrow and indistinct with thin pulmonary vessels, possibly reflecting microcardia/hypovolaemia; this is equivocal. The cranial thorax, trachea and sternum are not adequately assessable. An incidental large mid-abdominal soft-tissue opacity warrants dedicated abdominal radiographs or ultrasound. Recommend thorax-centred orthogonal lateral views. Nonvisualisation does not exclude disease.

**GPT · Q3 · 2 · LL · -**

> 1. Technique: Single left lateral (LL) view includes the entire thorax and cranial abdomen. Exposure is diagnostic; mild rotation and forelimb overlap limit the cranial thorax. Lung inflation is fair; exact respiratory phase is uncertain.
> 2. Thoracic wall and soft tissues: Visible soft-tissue contours are smooth, with no focal swelling or subcutaneous gas; cranial detail is limited by shoulder overlap.
> 3. Bones: Included ribs, sternum, vertebrae and shoulder girdles show no visible fracture, displacement or focal bone lesion; overlapping structures limit fine detail.
> 4. Diaphragm and cranial abdomen: Diaphragmatic contour is smooth and the visible caudal costophrenic recesses are sharp. Gas and ingesta are present in the visible gastrointestinal tract; the abdomen is only partly assessed.
> 5. Pleural space: No visible fissure lines, lung-margin retraction or pleural gas/fluid; a small volume cannot be excluded on this view.
> 6. Mediastinum: No focal contour bulge or gross displacement on LL. Transverse width and lateral position are not assessable; lymph nodes are not separately seen.
> 7. Trachea and central bronchi: Tracheal air column is patent and follows the expected course without focal narrowing. The carina is discernible; main bronchi are only partly resolved.
> 8. Esophagus: Not separately visualized; no visible gas or fluid distention or adjacent mass effect. The nondistended esophagus is not assessable.
> 9. Cardiac silhouette: Smooth and ovoid, with no obvious enlargement or displacement and no excessive sternal contact on LL; chamber-specific enlargement is not reliably assessed.
> 10. Vessels: Visible caudal pulmonary vessels are not conspicuously enlarged. Artery–vein comparison and individual great-vessel contours are limited by superimposition.
> 11. Lungs: Fairly expanded, with mild cranioventral opacity in the region of forelimb overlap, possibly summation or dependent atelectasis. No convincing bronchial thickening, focal consolidation or discrete nodule elsewhere; subtle lesions may be obscured on LL.
> 12. Incidental findings and devices: No radiopaque device or foreign body is visible in the included field.
> 
> Impression: Mild nonspecific cranioventral opacity, possibly positional or due to superimposition. No convincing focal pulmonary lesion, pleural abnormality or cardiomegaly on this single view. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · LL · -**

> Feline thorax, single left/right lateral (LL) projection, no history; assessment limited to this view.
> 
> 1. Technical: Moderate inspiration, adequate exposure and no marked rotation; ribs and vertebrae are reasonably superimposed. The field runs from the cervical spine to the lumbar spine and includes most of the abdomen. The forelimbs and triceps musculature are not pulled cranially and overlie the cranial thorax, so cranioventral thorax and cranial mediastinum assessment is limited. Diagnostic but suboptimal.
> 2. Thoracic wall and soft tissues: Smooth contours and normal subcutaneous fat. No visible gas, mass or swelling. No visible change.
> 3. Skeleton: Ribs, sternebrae, cervical, thoracic and lumbar vertebrae, scapula and humerus show no visible lytic, proliferative or displaced lesions. No visible change; subtle rib lesions cannot be excluded on one view.
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is continuous and smoothly convex, with a lung wedge between heart and diaphragm. The costophrenic recesses are aerated dorsally. The stomach contains mixed ingesta and gas; small intestine and colon contain gas and feces. Serosal detail is adequate. No visible change.
> 5. Pleural space: No definite fissure lines, retraction of lung margins or pneumothorax; dorsal lung contacts the thoracic wall. No visible change. A small effusion cannot be excluded cranioventrally because of limb superimposition, and no horizontal-beam or orthogonal view is available.
> 6. Mediastinum: The caudal mediastinum appears unremarkable. The cranial mediastinum is soft-tissue opaque but superimposed by the forelimbs, so width and lymph nodes (sternal, cranial mediastinal) are not reliably assessable. Unclear.
> 7. Trachea: The tracheal lumen is air-filled with a smooth course and normal diameter, diverging ventrally from the spine to the carina. The carina and main bronchi are not clearly resolved. The visible trachea shows no change; the carina is partly not assessable.
> 8. Esophagus: Not seen and no gas-filled dilation visible. No visible change; non-visualization does not exclude disease.
> 9. Cardiac silhouette: The silhouette lies in normal ventral position with moderate sternal contact. Size appears within normal limits subjectively, but its cranial border is obscured by limb superimposition. No measurement (e.g. VHS) is reliable without an orthogonal view. Probably no visible change; uncertain.
> 10. Great vessels and pulmonary vessels: The caudal vena cava and aorta are of normal visible size. Caudal lobar vessels are poorly individually resolved. No visible enlargement, but these structures are only partly assessable.
> 11. Lungs: The lung field is reduced cranioventrally by superimposition; elsewhere volume is adequate. The dorsocaudal lung shows a mild diffuse fine unstructured interstitial or bronchial opacity. This is equivocal and possibly related to inspiration, exposure or summation. No visible focal nodule, mass or alveolar pattern. Low-confidence finding; small lesions and cranioventral lung are not assessable on one view.
> 12. Incidental findings and devices: No devices or foreign material. Abdominal ingesta and feces are incidental.
> 
> Impression: No definite thoracic abnormality on this single lateral view. There is an equivocal mild diffuse interstitial or bronchial lung opacity, of low confidence. The cranioventral thorax, cranial mediastinum, cardiac cranial border, carina and small pleural effusion cannot be adequately assessed because the forelimbs overlie the cranial thorax. Recommend repeat lateral views with the forelimbs drawn cranially plus a ventrodorsal or dorsoventral view; correlate clinically.

**GPT · Q3 · 2 · DV · -**

> 1. Technique — Single DV projection with mild rotation (sternum and spine not fully aligned); lung expansion and exposure are adequate. The entire thorax is included, with a broad field extending into the abdomen and limbs.
> 2. Thoracic wall and soft tissues — No focal swelling or subcutaneous gas is visible along the body wall; subtle lesions may be obscured on this view.
> 3. Bones — No obvious displaced fracture or focal destructive lesion in the ribs, thoracic vertebrae or included shoulder girdles; the sternum is largely superimposed on the spine and is not well assessed.
> 4. Diaphragm and cranial abdomen — Smooth visible diaphragmatic contour and sharp costophrenic angles; no gross abnormality in the included cranial abdomen on this thoracic view.
> 5. Pleura and lung margins — Lung margins extend to the chest wall without visible retraction, pleural fissure lines or fluid; no visible pneumothorax or pleural effusion.
> 6. Mediastinum and lymph nodes — No gross mediastinal widening, shift or focal contour bulge; individual lymph nodes are not separately assessable.
> 7. Trachea and main bronchi — The visible tracheal air column is near midline without obvious focal narrowing; the carina and main bronchi are not reliably assessed through superimposition.
> 8. Esophagus — Not separately visualized; no visible gas or soft-tissue distention along its expected course. Esophageal disease is not excluded.
> 9. Cardiac silhouette — Smooth, elongated silhouette with a leftward apex and no obvious enlargement or focal bulge; sternal contact and dorsoventral depth are not assessable on DV alone.
> 10. Great and pulmonary vessels — Visible pulmonary vessels are not obviously enlarged; individual artery–vein pairs and great-vessel contours are incompletely assessed because of overlap.
> 11. Lungs — Adequately expanded and predominantly lucent, with no convincing bronchial pattern, focal consolidation or discrete nodule; subtle lesions may be obscured on a single projection.
> 12. Incidental findings and devices — Thin linear radiopacity over the distal right forelimb is consistent with a peripheral catheter; no intrathoracic device is visible.
> Impression — No convincing thoracic abnormality on this mildly rotated single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · DV · -**

> Feline thorax, single DV projection (whole-body field). No history. The assessment is limited because orthogonal views are lacking. Interpret side labels with caution: the &#x27;D&#x27; marker is on the image right.
> 1. Technical: Whole-body field, not centered or collimated on the thorax. Rotation is mild to none, as the sternum and spine are largely superimposed. Inspiration appears adequate, with the diaphragm near T12-T13. Exposure is acceptable for bone, but the cranial thorax is partly overlapped by the scapulae and forelimbs, so cranial thoracic assessment is limited.
> 2. Thoracic wall and soft tissues: No visible change. Subcutaneous tissues are thin and symmetric with no gas or mass seen. Uncertainty is low to moderate.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture, lysis or proliferation on this view. Scapulae and humeri are included and unremarkable. Subtle lesions cannot be excluded on a single DV.
> 4. Diaphragm, costophrenic angles and cranial abdomen: The diaphragmatic outline is smooth and continuous, and the costophrenic angles are sharp, so no visible change. In the cranial abdomen, the liver margin is not clearly enlarged. Gas-containing small intestine is present. A large, ill-defined, homogeneous soft-tissue opacity in the left-image mid-abdomen displaces bowel to the opposite side. Its origin (spleen, kidney, other organ or mass) cannot be determined from this image. This is outside the thoracic scope, but abdominal views or ultrasound are recommended.
> 5. Pleural space: No visible pleural fluid, fissure lines, retraction or pneumothorax. Lung margins contact the chest wall. Small-volume effusion cannot be excluded on a DV alone.
> 6. Mediastinum: Width appears within normal limits caudally. The cranial mediastinum is not assessable because of scapular and forelimb superimposition. No lymph nodes are visibly enlarged, but they cannot be fully assessed.
> 7. Trachea: Not reliably assessable on the DV, as it is superimposed on the spine. The carina and main bronchi are not clearly delineated.
> 8. Esophagus: Not visualized, which is expected. No gas dilation is seen. Nonvisualization does not exclude disease.
> 9. Cardiac silhouette: Poorly defined and largely superimposed on the spine and mediastinum. It appears small or narrow, but this is uncertain and the silhouette is not reliably measurable. A small heart (e.g. hypovolemia) is possible, versus a positional or projection effect.
> 10. Great vessels and pulmonary vessels: Caudal lobar arteries and veins are faintly visible and not obviously enlarged. The aorta and caudal vena cava are not assessable. Overall assessment is limited.
> 11. Lungs: Volume appears adequate. Caudal lung fields are relatively lucent with a mild, nonspecific bronchointerstitial pattern in the perihilar and caudal regions. This is of uncertain significance and could be age-related or a mild bronchial pattern. No alveolar pattern, consolidation or discrete nodule is seen. Cranial lobes are not fully assessable, and small nodules cannot be excluded.
> 12. Incidental findings and devices: An IV catheter with tape is present on the forelimb (image right). No other devices are visible.
> Impression: Limited single DV whole-body study. There is no definite thoracic abnormality: no visible pleural effusion, pneumothorax, consolidation or cardiomegaly. A mild, nonspecific bronchointerstitial pattern is seen. The cardiac silhouette is indistinct and possibly small, which is uncertain. The cranial thorax, trachea and mediastinum cannot be adequately assessed. An incidental large mid-abdominal soft-tissue opacity displaces the intestines and warrants abdominal workup. Recommend collimated orthogonal thoracic views (right and left lateral plus VD/DV).

**GPT · Q3 · 3 · LL · -**

> 1. Technique — Single left lateral (LL) projection; the entire thorax is included and exposure is diagnostic. Mild rotation and shoulder superimposition limit the cranial thorax; inspiration is moderate rather than maximal.
> 2. Thoracic wall and soft tissues — No visible focal swelling, subcutaneous gas, or chest-wall defect on the LL view; the two sides overlap.
> 3. Ribs, sternum, spine, and shoulder girdle — No visible fracture, destructive lesion, or malalignment in the included bones; overlap limits assessment of individual ribs and shoulders.
> 4. Diaphragm, costophrenic angles, and cranial abdomen — Diaphragmatic contours are smooth and the visible costophrenic recesses are sharp. The stomach contains mottled ingesta and gas; the abdomen is incompletely assessed.
> 5. Pleural space — Lung margins are not visibly retracted from the chest wall; no widened fissures, pleural fluid, or free pleural gas is visible. Small volumes may not be detectable on this view.
> 6. Mediastinum and lymph nodes — No focal mediastinal bulge or displacement is visible. Transverse width and lateral position cannot be assessed on LL; individual lymph nodes are not resolved.
> 7. Trachea, carina, and main bronchi — The visible tracheal air column follows an expected course without focal narrowing. The carina and main bronchi are only partly resolved because of hilar overlap.
> 8. Esophagus — No visible esophageal distension or displacement of adjacent structures. The nondistended esophagus is not separately delineated, so its wall and lumen cannot be fully assessed.
> 9. Cardiac silhouette — Size and contour are within expected limits on LL, with no obvious displacement or excessive sternal or diaphragmatic contact. Chamber-specific enlargement cannot be reliably assessed.
> 10. Great and pulmonary vessels — No obvious enlargement of the visible aortic contour or pulmonary vessels. Hilar overlap limits separate assessment of individual arteries and veins.
> 11. Lungs — Moderately expanded, with mild cranial opacity in the region of shoulder and soft-tissue overlap. No definite abnormal airway pattern, focal consolidation, or mass is visible; subtle cranioventral or dependent disease cannot be excluded.
> 12. Incidental findings and devices — No radiopaque device, foreign material, or other incidental abnormality is visible in the field.
> 
> Impression: No definite cardiopulmonary abnormality on this single LL view. Superimposition limits assessment of the cranial lungs and hila; nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · +**

> Feline thorax, single left/right lateral (LL) projection; no history; assessment based on this image only.
> 1. Technical: Acceptable exposure. Rotation is mild or not assessable on a single view. Thoracic limbs are not drawn cranially, so the forelimb, scapula and triceps soft tissue overlie the cranial thorax. Inspiration is probably moderate. The field includes the caudal cervical region to the caudal abdomen. Interpretation: diagnostic but limited; cranial thorax assessment is restricted.
> 2. Thoracic wall and soft tissues: No visible change. No subcutaneous gas or wall mass seen. Uncertainty is low, but forelimb superimposition limits the cranioventral wall.
> 3. Skeleton: Ribs, sternebrae, thoracic and lumbar vertebrae and the included scapula and humerus show no visible change. No fracture or lysis is seen. Subtle lesions are not excluded on one view.
> 4. Diaphragm and cranial abdomen: The dorsal crus is visible. The ventral diaphragmatic and cardiac margins are effaced by soft-tissue opacity. The cranial abdomen shows unremarkable liver and gastrointestinal gas and ingesta, with no visible change. The ventral diaphragm is unclear and not assessable.
> 5. Pleural space: Abnormal. A homogeneous soft-tissue/fluid opacity fills the ventral thorax. Lung margins are retracted dorsally and caudally from the sternum. The ventral lung borders are rounded and scalloped, and interlobar fissure-like lines are present. Interpretation: most consistent with moderate pleural effusion. Moderate confidence; a cranial mediastinal mass is not excluded.
> 6. Mediastinum: Width cannot be assessed on a lateral view. The cranial mediastinum is obscured by fluid opacity and limb superimposition. Lymph nodes cannot be assessed. Mass versus fluid is uncertain.
> 7. Trachea: Visible in its caudal portion and appears dorsally positioned, close to the spine. Lumen is gas-filled with no visible narrowing. Carina and main bronchi are poorly seen. Dorsal displacement may reflect effusion or a mediastinal or cardiac mass. Uncertain.
> 8. Esophagus: Not visualized; no gas dilation seen. Not assessable beyond that; nonvisualization does not exclude disease.
> 9. Cardiac silhouette: Margins are effaced by ventral pleural opacity. Size, shape and position cannot be assessed.
> 10. Great vessels and pulmonary vessels: The caudal vena cava and aorta are partially seen and unremarkable. Pulmonary arteries and veins in the caudodorsal lung are not clearly enlarged. Cranial lobar vessels are not assessable.
> 11. Lungs: Aerated lung is limited to the caudodorsal field and is reduced in volume, consistent with pleural fluid compression. The aerated portion shows no visible change, with no focal nodule or airway pattern evident. Ventral and cranial lung is not assessable. Underlying lung disease or a mass cannot be excluded.
> 12. Incidental and devices: No devices. The included abdomen shows normal gas and fecal content.
> Impression: Ventral thoracic soft-tissue/fluid opacity with dorsal lung retraction, scalloped lung margins and effacement of the cardiac and ventral diaphragmatic margins. This is most consistent with moderate pleural effusion; a cranial mediastinal mass is not excluded. The cardiac silhouette and cranial thorax cannot be assessed. Recommend an orthogonal view (VD preferred over DV only if the patient is stable) with forelimbs extended, thoracic ultrasound, and thoracocentesis with fluid analysis; repeat radiographs after drainage.

**GPT · Q3 · 3 · DV · -**

> 1. Technique — Single DV view with mild rotation (sternum and spine slightly offset). Lung inflation and exposure are adequate. The entire thorax is included, with a wider field extending into the abdomen and limbs.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the cranial chest wall is partly obscured by the shoulder girdle.
> 3. Bones — No visible displaced fracture or focal destructive lesion in the ribs, thoracic vertebrae or included shoulder girdle. Sternal alignment is not reliably assessable because of spinal superimposition on the DV view.
> 4. Diaphragm and cranial abdomen — Smooth visible diaphragmatic contour and sharp costophrenic angles. No visible cranial abdominal abnormality in the included field; abdominal assessment is limited.
> 5. Pleural space — Lungs extend to the chest wall without visible retraction, fissure widening or costophrenic blunting. No visible pleural gas or fluid; small volumes may be occult.
> 6. Mediastinum and lymph nodes — No visible mediastinal widening, shift or focal contour bulge after accounting for rotation. Individual lymph nodes are not delineated and cannot be assessed directly.
> 7. Trachea and main bronchi — Visible tracheal air column is near midline without obvious focal narrowing. The carina and main bronchi are incompletely delineated by superimposition.
> 8. Esophagus — Not separately delineated; no visible gas or soft-tissue distension along its expected course. The lumen and wall are not assessable.
> 9. Cardiac silhouette — Smooth, elongated silhouette with a leftward apex and no convincing enlargement or displacement on DV. Sternal and diaphragmatic contact cannot be reliably assessed on this projection.
> 10. Vessels — Visible pulmonary vessels are not overtly enlarged. Artery–vein comparison and assessment of individual great vessels are limited by superimposition.
> 11. Lungs — Adequate volume without visible lobar collapse. Mild central bronchovascular markings without a definite abnormal airway pattern, focal consolidation, nodule or mass; subtle lesions may be obscured on this single view.
> 12. Incidental findings and devices — Linear radiopaque structure over the right distal forelimb is compatible with a peripheral catheter. No intrathoracic device is visible.
> 
> Impression — No definite cardiopulmonary or pleural abnormality on this mildly rotated single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · DV · -**

> Feline thorax, single DV projection, no history; assessment is from this one image only. With no orthogonal view, nothing can be localized dorsoventrally, and a normal-looking area does not exclude disease.
> 
> 1. Technical quality: This is a whole-body DV study, not centred or collimated on the thorax, so thoracic detail is reduced and divergence and parallax are increased. Positioning is mildly oblique: the spine is roughly midline, and the sternum and ribs are only approximately symmetric. Inspiration appears moderate, with lungs extending to about the 10th–11th intercostal space. Exposure is adequate, with vertebrae visible through the mediastinum. The forelimbs are extended cranially. A &#x27;D&#x27; marker lies at image right; side labelling is assumed but not verified. Overall quality is diagnostic but limited.
> 
> 2. Thoracic wall and soft tissues: The axillary and thoracic wall soft tissues are symmetric, with no visible swelling, gas or mineralization. No visible change.
> 
> 3. Skeleton: Ribs, vertebrae and included scapulae, humeri and pelvic limbs show no visible fracture, lysis or proliferation. The sternum is superimposed on the spine and cannot be assessed.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic cupola is smooth and continuous. The costophrenic angles are sharp, with no visible change. In the cranial and mid abdomen at image left, a large homogeneous rounded soft-tissue opacity displaces gas-filled intestine toward image right. Its origin is unclear: possible enlarged spleen or kidney, distended viscus, mass, or fluid-filled uterus. This is outside the thoracic field, is uncertain, and needs dedicated imaging.
> 
> 5. Pleural space: There are no visible fissure lines, retraction of lung margins from the chest wall, or rounding of costophrenic angles. No visible effusion or pneumothorax, though small volumes cannot be excluded on a single DV.
> 
> 6. Mediastinum: Width appears within normal limits and position is midline. Lymph nodes are not visualized; this is not assessable, not proof of normality.
> 
> 7. Trachea and bronchi: Superimposed on the spine in this projection, so course, lumen, carina and main bronchi cannot be assessed.
> 
> 8. Esophagus: Not visualized, with no visible gas or mineral in its expected region. Not assessable.
> 
> 9. Cardiac silhouette: Margins are poorly delineated because of superimposition and the oblique, non-collimated study. Size appears grossly within normal limits to small, with no visible enlargement or abnormal shape. Interpretation is uncertain; this is limited assessment, not confirmed normal.
> 
> 10. Great vessels and pulmonary vasculature: The aorta and caudal vena cava are not clearly defined. Caudal lobar vessels are faintly seen, not enlarged, and taper normally. Assessment is limited.
> 
> 11. Lungs: Volume is symmetric. A mild diffuse unstructured to faint bronchial opacity is present, most evident centrally and perihilar. This is likely due to exposure, superimposition and moderate inspiration; mild bronchial or interstitial disease cannot be excluded. No visible focal nodule, mass or alveolar pattern, though small lesions may be hidden.
> 
> 12. Incidentals and devices: A linear radiopaque structure overlies the left (image right) antebrachium, consistent with an IV catheter. Tape and clips are external.
> 
> IMPRESSION: (1) No definite thoracic abnormality on this single, non-thorax-centred DV view. The heart, trachea, esophagus, sternum and lymph nodes are not adequately assessable, and a mild diffuse lung opacity is equivocal. (2) A large undetermined soft-tissue opacity in the mid-abdomen displaces intestine and is the most notable finding. Recommend collimated right and left lateral thoracic views plus abdominal radiographs and/or ultrasound.

### Case-005

**GPT · Q1 · 1 · LL · -**

> Pleural space: No visible lung lobe retraction, pleural fissure widening, or peripheral gas lucency. The pleural space is assessable on this single left lateral view, but trace fluid or gas may not be visible.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 1 · LL · -**

> Pleural space (LL only): Aerated lung appears to reach the dorsal and caudodorsal thoracic wall and the diaphragmatic crura. Cranioventrally, it appears to reach the sternum. No interlobar fissure lines, lung lobe retraction, rounded lobe margins or scalloping are seen along the cardiac silhouette or sternum. No free gas is seen separating lung from the thoracic wall or elevating the heart from the sternum. The diaphragmatic outline is sharply defined. Interpretation: no visible pleural effusion or pneumothorax. Uncertainty: moderate. A small-volume effusion, mild pneumothorax, pleural thickening or a small pleural mass cannot be excluded on a single lateral projection. Superimposition of ventral soft tissue and the cardiac silhouette limits assessment of the ventral pleural space. An orthogonal VD/DV view would be required for fuller assessment. Impression: no radiographic evidence of pleural space disease on this single LL view. Nonvisualization does not exclude mild or small-volume pleural disease.

**GPT · Q1 · 1 · DV · -**

> Pleural space: No visible abnormality; the lungs extend to the thoracic wall, with sharp costophrenic angles and no widened fissures or lung margin retraction. Small volumes of pleural fluid or air cannot be excluded on this single DV view.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 1 · DV · -**

> Pleural space (DV only): Lung margins extend to the thoracic wall bilaterally. There is no visible lung lobe retraction or rounding, no interlobar fissure lines, and no soft tissue opacity separating lung from ribs. Costophrenic angles appear sharp, and no gas-only region lacking pulmonary vessels is seen peripherally. Interpretation: no visible pleural change in the mid and caudal thorax. Uncertainty: the cranial thorax is partly obscured by superimposed scapulae, forelimb soft tissues and spine, so cranial pleural space assessment is limited and partly not assessable. With a single DV projection, small-volume effusion or small pneumothorax cannot be excluded, because these are better detected on orthogonal or horizontal-beam views. Impression: no radiographic evidence of pleural effusion, pneumothorax or pleural mass on this DV view, with limited assessment of the cranial thorax. A lateral projection is recommended for complete evaluation.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible lung lobe retraction, widened interlobar fissures, or pleural gas or fluid. Trace or focal pleural abnormalities cannot be reliably assessed on this single left lateral view.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 2 · LL · -**

> Pleural space: Aerated lung extends to the dorsal and ventral thoracic wall and into the caudodorsal and ventral costophrenic recesses. The diaphragmatic and cardiac margins are sharp. No interlobar fissure lines, scalloped lung borders, lobar retraction, free gas or pleural mass are seen. Interpretation: no visible change; no radiographic evidence of pleural effusion or pneumothorax. Uncertainty: low for moderate or large effusion or pneumothorax. A small effusion, a minimal pneumothorax or subtle pleural thickening cannot be excluded on a single lateral view; an orthogonal (VD/DV) view would improve assessment. Impression: Pleural space shows no visible abnormality on this single lateral projection. Nonvisualization does not exclude small-volume pleural disease.

**GPT · Q1 · 2 · DV · -**

> Pleural space: No visible abnormality. The lungs extend to the thoracic wall, with sharp costophrenic angles and no pleural fissure widening or lung margin retraction. Small volumes of pleural fluid or air cannot be excluded on this single DV view.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 2 · DV · -**

> Pleural space: Lung margins extend to the thoracic wall bilaterally, with no visible lung lobe retraction, rounded lobe margins, interlobar fissure lines or widened pleural soft-tissue band. Costophrenic angles are sharp, and cardiac and diaphragmatic outlines are preserved. There is no free gas lateral to the lung margins and no pleural mass effect or mediastinal shift. Interpretation: no visible pleural change. Uncertainty: moderate. On a single DV view, small-volume effusion pooling ventrally or a small pneumothorax may not be visible. The absence of these findings does not exclude pleural disease.
> 
> Impression: No radiographic evidence of pleural effusion, pneumothorax or pleural mass on this single DV projection. This assessment is limited by the single view. Orthogonal lateral views, or thoracic ultrasound if clinically indicated, would improve sensitivity.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible lung-lobe retraction, widened pleural fissures, or pleural gas or fluid; no visible pleural abnormality. Trace or loculated gas or fluid cannot be reliably assessed on this single left lateral view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view; small-volume disease is not excluded.

**Opus · Q1 · 3 · LL · -**

> Pleural space (LL only): Lung margins extend to the dorsal thoracic wall, sternum and diaphragm. The cardiac silhouette contacts the sternum without dorsal elevation. No interlobar fissure lines, rounded or retracted lobe margins, scalloping along the sternum, or obscured ventral cardiac/diaphragmatic borders are seen. The diaphragmatic outline is sharp. No free gas dorsal to the lungs or other pneumothorax signs are seen. Interpretation: no visible pleural change. Uncertainty: moderate; a single lateral view is limited, and small-volume effusion, a small or unilateral pneumothorax, or mild pleural thickening may not be visible. An orthogonal (DV/VD) view would be needed for fuller assessment.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this single lateral projection. Small-volume pleural disease is not excluded.

**GPT · Q1 · 3 · DV · -**

> Pleural space: No visible abnormality on the DV view. The costophrenic angles are sharp, with no widened pleural fissures, lung margin retraction, or peripheral gas lucency. Trace pleural fluid or gas cannot be excluded on this single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 3 · DV · -**

> Feline thorax, single DV projection, no history. Assessment is limited to this one view.
> 
> Pleural space, peripheral: The lung margins reach the thoracic wall bilaterally from the mid to caudal thorax, and pulmonary vessels extend toward the periphery. There is no soft-tissue band separating lung from ribs and no peripheral gas region without lung markings. No visible change. Moderate confidence.
> 
> Pleural space, interlobar fissures: No fissure lines or scalloped lung margins are seen. No visible change. Moderate confidence; thin fissure lines may be obscured by superimposed ribs.
> 
> Pleural space, costophrenic recesses: Both angles are sharp and well aerated, with lung reaching the diaphragmatic crura laterally. No visible change. Moderate to high confidence.
> 
> Pleural space, cardiac and diaphragmatic silhouette: The cardiac margins are clearly outlined by aerated lung. The diaphragmatic cupula is crisply defined. There is no border effacement to suggest pleural fluid. No visible change. Moderate confidence.
> 
> Pleural space, cranial thorax: The cranial thorax is superimposed by the scapulae, humeri and cranial ribs, and cranial lung aeration is less clearly displayed. Partially not assessable. Low confidence for small cranial fluid, mass effect or a small pneumothorax.
> 
> Pleural space, gas: No lung retraction, no elevation of the cardiac silhouette and no hyperlucent periphery are seen. No visible change. Moderate confidence. A small pneumothorax cannot be excluded on a DV view alone; horizontal-beam or lateral views would be needed.
> 
> Impression: No radiographic evidence of pleural effusion, pneumothorax or pleural mass on this single DV view. The cranial pleural space is partially not assessable because of superimposition. Small-volume effusion or pneumothorax cannot be excluded, and orthogonal (lateral) projections are recommended for complete assessment.

**GPT · Q3 · 1 · LL · -**

> 1. Technique — Single left lateral projection with mild obliquity (incomplete rib superimposition), adequate inspiration and exposure, and inclusion of the thorax and cranial abdomen; shoulder overlap mildly limits the thoracic inlet.
> 2. Thoracic wall and soft tissues — Smooth visible soft-tissue contours without focal swelling or subcutaneous gas; the two sides are superimposed.
> 3. Bones — No visible fracture or focal bone lesion in the ribs, sternum, thoracic vertebrae or included shoulder girdle; shoulder assessment is limited by overlap and partial inclusion.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp visible costophrenic recesses; mottled ingesta and gas in the stomach. The remainder of the abdomen is not assessed.
> 5. Pleural space — Lung margins lie against the chest wall without visible retraction, fissure lines or dependent fluid opacity; no visible pneumothorax or pleural effusion.
> 6. Mediastinum and lymph nodes — No focal mediastinal bulge or mass effect on the lateral view; transverse width and lateral position are not assessable. No enlarged nodes are outlined; individual nodes are not reliably seen.
> 7. Trachea and main bronchi — Tracheal air column is smooth and patent; the carina and proximal main bronchi show no gross narrowing or displacement where visible.
> 8. Esophagus — Not separately delineated; no visible gas or fluid dilation or adjacent mass effect. The nondistended esophagus cannot be assessed directly.
> 9. Cardiac silhouette — Smooth, ovoid silhouette with expected lateral size, position and sternal contact; transverse size and chamber contours are not reliably assessed on this view.
> 10. Great vessels and pulmonary vasculature — Visible pulmonary vessels taper without gross enlargement or arterial–venous size discrepancy; great-vessel margins are only partly separable from adjacent structures.
> 11. Lungs — Adequately expanded and predominantly aerated, with no convincing bronchial thickening, focal consolidation or discrete nodule; superimposition limits detection of subtle lesions.
> 12. Incidental findings and devices — No additional incidental finding or radiopaque device is visible in the included field.
> Impression — No definite thoracic abnormality on this single left lateral projection. Nonvisualization on one view does not exclude disease.

**Opus · Q3 · 1 · LL · -**

> Feline thorax, single left/right lateral (LL) projection; no history. Findings are limited by the single view.
> 
> 1. Technical: Collimation includes the thoracic inlet to the cranial abdomen, though the cranial thoracic inlet is partly obscured by the forelimbs and scapulae. Rotation is mild at most, judged by nearly superimposed rib heads. Inspiration is deep. Exposure is adequate with mild noise. Diagnostic overall.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and muscular tissues are of uniform soft-tissue opacity with no gas, mineral or mass. No visible change.
> 
> 3. Skeleton: Ribs, sternebrae and thoracic vertebrae show no visible fracture, lysis or proliferation. The cranial vertebrae are partly superimposed by the scapulae, and the linear opacity in the cranial dorsal thorax is consistent with the scapular spine/limb. The cranial thoracic spine is incompletely assessable.
> 
> 4. Diaphragm and cranial abdomen: The diaphragm is caudally positioned at about the T12-T13 level and appears flattened and straightened, with a widened lumbodiaphragmatic recess. This may reflect deep inspiration or pulmonary hyperinflation; uncertainty is moderate. Visible stomach and bowel contain mixed ingesta and gas without visible abnormality. Liver size is not reliably assessable.
> 
> 5. Pleural space: There are no visible fissure lines, retraction of lung margins, pleural fluid or pneumothorax. No visible change. Small-volume effusion cannot be excluded on one view.
> 
> 6. Mediastinum: Width is not assessable on a lateral view. Contours are unremarkable. Sternal and tracheobronchial lymph nodes are not visibly enlarged. Cranial mediastinal masses are partly obscured by the limbs and remain uncertain.
> 
> 7. Trachea: The trachea follows a normal course with a uniform lumen and normal diameter to the carina. Main bronchi are not clearly abnormal. No visible change.
> 
> 8. Esophagus: Not visualized, with no gas or dilation seen. This does not exclude disease.
> 
> 9. Cardiac silhouette: Size appears within normal limits to small-normal, with a normal feline lateral shape and position. Sternal contact is mildly reduced, possibly secondary to lung inflation. No visible enlargement. Mild uncertainty.
> 
> 10. Vessels: The aorta and caudal vena cava are of normal size. Pulmonary arteries and veins appear proportionate and are not enlarged. No visible change, with limited confidence on one view.
> 
> 11. Lungs: Lung volume is increased, with relative hyperlucency, especially caudodorsally. There may be faint bronchial wall thickening in the perihilar/caudodorsal fields; this is equivocal. No alveolar pattern, nodule or mass is seen. Possible lower-airway disease (e.g. feline bronchial disease) versus normal deep inspiration; uncertainty is moderate. Small nodules may be missed without orthogonal views.
> 
> 12. Incidental/devices: No devices or other incidental findings are seen.
> 
> IMPRESSION: Increased lung volume with a caudally displaced, flattened diaphragm and an equivocal mild bronchial pattern. Differentials are pulmonary hyperinflation from lower-airway disease (e.g. feline asthma/bronchitis) or deep inspiration. No visible cardiac, pleural or mediastinal abnormality. Orthogonal (VD/DV) and opposite lateral views and clinical correlation are recommended.

**GPT · Q3 · 1 · DV · -**

> 1. Technique — Single DV view with mild rotation, adequate inspiration and exposure, and coverage from the thoracic inlet through the costophrenic angles; no orthogonal view.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas in the included tissues; subtle lesions may be obscured on DV.
> 3. Bones — No visible displaced fracture of the ribs or included shoulder girdle; mild caudal thoracic vertebral spurring. The sternum is largely superimposed on the spine and not adequately assessed.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp costophrenic angles; mottled gastric contents are partly included, and the remainder of the abdomen is not assessed.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction, widened fissures, or blunting of the costophrenic angles; no visible effusion or pneumothorax on DV.
> 6. Mediastinum — No visible widening, shift, or focal contour bulge; lymph nodes are not separately resolved, so enlargement is not excluded.
> 7. Trachea and main bronchi — The visible tracheal air column is near midline without obvious narrowing; the carina and main bronchi are partly obscured by superimposition and not fully assessed.
> 8. Esophagus — No visible gas or soft-tissue distension along its expected course; the esophagus itself is not delineated, so disease is not excluded.
> 9. Cardiac silhouette — Smooth, ovoid, and near midline with slight leftward apical orientation; no obvious enlargement or abnormal diaphragmatic contact on DV. Sternal contact is not assessable.
> 10. Great vessels and pulmonary vessels — Visible pulmonary vessels taper without obvious enlargement or asymmetry; great-vessel contours and individual arterial and venous calibers are incompletely assessed.
> 11. Lungs — Well expanded with mildly prominent bilateral peribronchial markings, most apparent centrally and caudally; mild bronchial change is possible. No visible focal consolidation or discrete nodule on this view.
> 12. Incidental changes and devices — Mild vertebral spurring as noted above; no visible devices or radiopaque foreign material.
> Impression — Mild, nonspecific bronchial prominence. No visible focal pulmonary opacity, pleural abnormality, or cardiac enlargement on this single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · DV · -**

> Feline thorax, single DV projection, no history. Findings are limited by having only one view; lesions that are not seen are not excluded.
> 
> 1. Technical: The spine is mostly superimposed on the sternum, so rotation is minimal (mild obliquity cannot be excluded). Inspiration is good to possibly increased, with lungs reaching about T12–13. Exposure is adequate and the lungs are penetrated. The field of view covers the caudal cervical region to the cranial abdomen and both lateral body walls. Assessable.
> 
> 2. Thoracic wall and soft tissues: Body wall and subcutaneous tissues are symmetric, with no mass, swelling or gas. No visible change.
> 
> 3. Skeleton: Ribs, the included scapulae and proximal humeri, and the thoracic vertebrae show no visible fracture, lysis or proliferation. The sternum is superimposed on the spine and cannot be assessed on DV. Ribs show no visible change; sternum not assessable.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and continuous. The domes appear somewhat caudal with deep, sharp costophrenic angles, which may mean mild hyperinflation (uncertain, as positional or inspiratory variation is possible). Liver soft tissue is on the right, and gas and mottled content are in the left cranial abdomen (stomach or bowel, likely normal). No visible significant change.
> 
> 5. Pleural space: Lung margins contact the chest wall. There is no retraction, fissure line, free gas or effusion pattern. No visible change; a small effusion or pneumothorax cannot be excluded on one view.
> 
> 6. Mediastinum: Width is within normal limits and the mediastinum is midline. Cranial mediastinal and lymph node detail is obscured by spine superimposition. No visible change, but partly not assessable.
> 
> 7. Trachea: The trachea is superimposed on the spine, so its lumen, the carina and the main bronchi are poorly seen. Not assessable on this view.
> 
> 8. Esophagus: Not visible and not dilated with gas. Not assessable; nonvisualization is expected.
> 
> 9. Cardiac silhouette: The silhouette is near midline with mild left-sided position and an elongated, relatively narrow outline. It is mostly superimposed on the spine, and the right border is smoothly rounded. Size appears within normal to small-normal limits and the shape shows no visible change. Accuracy is limited by superimposition and the absence of a lateral view.
> 
> 10. Vessels: The caudal lobar pulmonary arteries and veins are faintly seen, are not obviously enlarged and look grossly similar in size. Mild undersizing cannot be excluded. The aortic arch is not clearly outlined. Unclear.
> 
> 11. Lungs: Volume appears normal to mildly increased and the lungs are generally hyperlucent. Faint bronchial wall markings (rings and lines) are present in the caudal lung fields, possibly a mild bronchial pattern. Possible differentials include feline lower airway disease or normal age-related change. There is no alveolar pattern, nodule or mass. These findings are uncertain and require a lateral view.
> 
> 12. Incidental and devices: No devices or foreign material.
> 
> IMPRESSION: No definitive thoracic abnormality on this single DV view. Equivocal mild hyperinflation with a possible mild caudal bronchial pattern, which may be compatible with feline lower airway disease; low confidence. Cardiac silhouette appears within normal to small-normal limits. Orthogonal lateral views are recommended. Trachea, esophagus, sternum and cranial mediastinum are not adequately assessable.

**GPT · Q3 · 2 · LL · -**

> 1. Technique (LL): Single left lateral view with mild rotation (paired ribs are not fully superimposed); exposure and lung inflation are adequate. The thorax and cranial abdomen are included, with shoulder overlap at the thoracic inlet.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; the two sides cannot be evaluated separately on this view.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture, destructive lesion or malalignment in the included bones; the shoulders are partly included and superimposed.
> 4. Diaphragm and cranial abdomen: The diaphragm has a smooth, continuous visible contour and the costophrenic recesses are sharp. The stomach contains gas and mottled ingesta; the remainder of the abdomen is only partly included.
> 5. Pleural space: Lung margins are not visibly retracted; no widened fissures, pleural fluid or free pleural gas are visible.
> 6. Mediastinum and lymph nodes: No visible mediastinal contour bulge or mass effect. Transverse width and lateral position are not assessable on LL; lymph nodes are not individually resolved.
> 7. Trachea and main bronchi: The tracheal air column is smooth and patent to the carina, without visible narrowing or displacement; the main bronchi are only partly resolved.
> 8. Esophagus: No visible esophageal gas or soft-tissue distention or adjacent mass effect; the nondistended esophagus is not separately assessable.
> 9. Cardiac silhouette: Smooth, ovoid silhouette without visible enlargement or displacement; sternal contact is not excessive and the caudal cardiac margin remains separate from the diaphragm.
> 10. Great vessels and pulmonary vessels: No visible bulge of the aortic contour or enlargement of the discernible pulmonary vessels; individual arteries and veins are not consistently separable on LL.
> 11. Lungs: Adequate volume with mild perihilar bronchovascular markings and no definite diffuse bronchial thickening, focal consolidation, nodule or mass; superimposition limits detection and localization of subtle lesions.
> 12. Incidental findings and devices: No additional incidental thoracic finding or radiopaque device is visible.
> Impression: No definite thoracic abnormality on this single left lateral view. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · LL · -**

> Feline thorax, single right/left lateral (LL) projection; no history. All conclusions are limited by having only one view; nonvisualization does not exclude disease.
> 1. Technical: Field of view includes the thoracic inlet to the cranial abdomen, with the cranial cervical region only partly included. Exposure is adequate with mild noise. Inspiration is good: lungs extend caudally to approximately T12–T13 and the diaphragm is flat. Rib heads are only mildly offset, so rotation is mild at most. Diagnostic quality is acceptable.
> 2. Thoracic wall and soft tissues: No visible change. Subcutaneous and muscle layers are smooth, with moderate fat. No gas, mass or mineral is seen. Lateral wall symmetry cannot be assessed on one view.
> 3. Skeleton: Ribs, sternebrae and the included scapulae and humeri show no visible fracture or lytic lesion. The mid-thoracic vertebrae look mildly irregular and mottled, likely from scapular and rib superimposition, possibly with mild spondylosis. This is uncertain; an orthogonal view or a different obliquity would help.
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth, continuous and well defined, with no visible change. Costophrenic angles are sharp on this view. The liver silhouette appears within normal limits. Stomach and bowel contain heterogeneous granular ingesta or feces with gas, considered incidental. Falciform and abdominal fat give good serosal detail.
> 5. Pleural space: No visible pleural fluid, retraction, fissure lines or pneumothorax; lung margins contact the chest wall and diaphragm. Small-volume effusion or a unilateral lesion cannot be excluded on one projection.
> 6. Mediastinum: Position appears normal. The cranial mediastinum is soft tissue opacity without obvious mass effect. Sternal and tracheobronchial lymph nodes are not visibly enlarged. Width cannot be assessed on a lateral view.
> 7. Trachea: Smooth, uniform air-filled lumen running parallel to the spine, diverging normally, with no visible narrowing or displacement. The carina and main bronchi are partly obscured by superimposition and only partly assessable.
> 8. Esophagus: Not visualized, with no gas or fluid dilation. This is normal, and nonvisualization does not exclude disease.
> 9. Cardiac silhouette: Normal position with a somewhat horizontal orientation and extended sternal contact, a common normal or aging variant in cats. Size appears within normal limits, at about 2–2.5 intercostal spaces. No chamber enlargement is evident. Atrial size and the cranial cardiac margin, partly blended with cranial mediastinal fat, are only partly assessable. Mild cardiomegaly cannot be excluded without a VD/DV view or echocardiography.
> 10. Vessels: The aorta is visible dorsally with a smooth course; any undulation is within normal variation. The caudal vena cava is well defined and of normal width. Cranial lobar arteries and veins appear proportionate and not distended, but are partly superimposed and only partly assessable.
> 11. Lungs: Volume is good. Overall opacity is within normal limits, with possibly a faint bronchial pattern in the caudodorsal fields. That pattern is equivocal and may be technical or age-related. No alveolar pattern, nodule or mass is seen. Small nodules or lesions masked by superimposition cannot be excluded.
> 12. Incidental findings and devices: No devices or foreign material are seen. There is abundant gastrointestinal ingesta and feces.
> Impression: No definitive thoracic abnormality on this single lateral view. The cardiac silhouette and pulmonary vessels appear within normal limits. A faint bronchial pattern is equivocal. Mild vertebral irregularity is likely superimposition or mild spondylosis. Assessment is limited by the absence of orthogonal views; recommend an orthogonal lateral and a VD/DV view for complete evaluation, plus echocardiography if clinical signs suggest cardiac disease.

**GPT · Q3 · 2 · DV · -**

> 1. Technique — Single DV view with minimal rotation, adequate inspiration and exposure; the entire thorax and part of the cranial abdomen are included. Forelimb overlap limits evaluation of the cranial lung margins.
> 2. Thoracic wall and soft tissues — Soft tissues are symmetric, with no visible focal swelling or subcutaneous gas on this view.
> 3. Bones — No visible acute rib, vertebral or included shoulder girdle lesion; small caudal thoracic vertebral osteophytes appear degenerative. The sternum is obscured by spinal superimposition.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp costophrenic angles; no visible abnormality in the included cranial abdomen, which is only partly shown.
> 5. Pleural space — Lung margins extend to the chest wall without retraction; no visible fissure lines, pleural fluid or pneumothorax on this view.
> 6. Mediastinum — Midline and not visibly widened, with no focal contour bulge. Mediastinal lymph nodes are not separately resolved, so nodal disease cannot be excluded.
> 7. Trachea and bronchi — The visible tracheal air column is near midline without obvious narrowing; the carina and main bronchi are incompletely delineated by superimposition.
> 8. Esophagus — No visible gas or soft-tissue dilation or adjacent displacement; the nondistended esophagus itself is not separately assessable.
> 9. Cardiac silhouette — Smooth, ovoid and near midline, without obvious enlargement or focal bulging. Sternal contact and individual chamber size cannot be reliably assessed on DV alone.
> 10. Vessels — Visible pulmonary vessels taper without obvious arterial or venous enlargement; the great vessels and some hilar segments are not separately resolved.
> 11. Lungs — Adequate, symmetric expansion with mildly prominent bilateral perihilar and caudal bronchial markings; no visible focal consolidation or discrete nodule. Subtle lesions may be obscured on a single view.
> 12. Incidental findings and devices — Mild caudal thoracic vertebral degeneration as noted above; no radiopaque device or foreign body visible in the field.
> Impression — Mild nonspecific bronchial prominence. No visible focal pulmonary opacity, pleural disease or cardiomegaly on this single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · DV · -**

> Feline thorax, single DV projection; no history; image-only assessment. Orientation assumed standard (patient right on image left) because no side marker is visible; the gastric gas on image right supports this.
> 
> 1. Technical quality: Vertebrae are roughly superimposed on the sternum, so rotation is minimal or mild. Inspiration is good, with lungs extending to about T11–T12 and the diaphragmatic domes somewhat flattened. Exposure is adequate. The field includes the thoracic inlet with the shoulders, and the cranial abdomen. Limitation: a single view prevents assessment of ventral and dorsal superimposed structures; nonvisualization does not exclude disease.
> 2. Thoracic wall, soft tissues and subcutis: Body wall soft tissue is moderately abundant (good to overweight body condition). No visible change such as gas, mass or swelling. Moderate confidence.
> 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs are symmetric and intact, with mineralized costal cartilages. Visible humeri, scapulae and vertebrae show no visible change. The sternum is superimposed on the spine and cannot be assessed on DV. Subtle vertebral or sternal lesions cannot be excluded.
> 4. Diaphragm, costophrenic angles and cranial abdomen: Diaphragmatic contour is smooth and continuous. Costophrenic angles are sharp, with no visible change. The gas- and ingesta-filled stomach in the left cranial abdomen is normal in position. The liver is not enlarged on this view. Moderate confidence.
> 5. Pleural space: There is no visible fissure line, pleural fluid, lung retraction or pneumothorax. Lung margins contact the chest wall. Small-volume effusion or pneumothorax cannot be excluded on one view.
> 6. Mediastinum: Width is not widened. The cranial mediastinum is partly obscured by the spine. No mass or lymphadenopathy is visible. Sternal and tracheobronchial nodes are not assessable on DV.
> 7. Trachea, carina and main bronchi: The trachea is midline and superimposed on the spine. Lumen and carina are only partly assessable, with no visible change. Low confidence because of superimposition.
> 8. Esophagus: Not visualized, with no gas or dilation visible. Cannot exclude esophageal disease.
> 9. Cardiac silhouette: Centered, with the apex slightly left. Shape is preserved, with no valentine or elongated morphology. Size appears normal to small relative to thoracic width; this likely reflects deep inspiration and conformation, but small heart or hypovolemia cannot be excluded without a lateral view or clinical correlation. No abnormal contact surfaces are seen.
> 10. Great vessels and pulmonary vessels: Aortic arch and caudal vena cava are not clearly separable from the spine and cardiac silhouette. Caudal lobar arteries and veins are visible, taper normally, and are of similar size, with no visible enlargement. Assessment is limited; mild pulmonary undercirculation cannot be confidently assessed.
> 11. Lungs: Volume is good and inflation is symmetric. A mild diffuse bronchointerstitial opacity is equivocal, within normal limits versus mild and possibly technical or age-related. There is no alveolar pattern, nodule or mass. Lesions hidden by the heart, spine or diaphragm cannot be excluded.
> 12. Incidental findings and devices: No devices or foreign material are seen. Mineralized costal cartilages and good body condition are incidental.
> 
> Impression: No definitive thoracic abnormality on this single DV view. The cardiac silhouette is normal to small, which is equivocal and probably conformational or inspiratory. A mild bronchointerstitial pattern is equivocal. Pleural space, mediastinum and trachea are partially assessable only. Recommend a right lateral (and left lateral) view and clinical correlation before excluding disease.

**GPT · Q3 · 3 · LL · -**

> 1. Technique (LL): Mild rotation with incomplete rib superimposition; adequate inspiration and diagnostic exposure. Entire thorax and part of the cranial abdomen are included; shoulder overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; the shoulders obscure portions of the cranial wall.
> 3. Ribs, sternum, spine and shoulder girdle: No visible fracture, malalignment or focal bone lesion; the included shoulders are partially superimposed.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp visible costophrenic recesses. The partially included stomach contains gas and mottled ingesta; the rest of the abdomen is not assessable.
> 5. Pleural space: No visible fissure lines, lung-margin retraction or pleural gas or fluid; small volumes may be occult on this view.
> 6. Mediastinum: No visible widening, contour bulge or gross displacement on LL. Transverse width and lateral position are not assessable; individual lymph nodes are not distinguished.
> 7. Trachea and bronchi: Tracheal air column is patent without visible focal narrowing or displacement. Carina and proximal main bronchi are partly seen without gross distortion; distal lumina are not assessable.
> 8. Esophagus: Not separately delineated; no visible gas or fluid distension, radiopaque foreign material or adjacent mass effect. The nondistended lumen and wall are not assessable.
> 9. Cardiac silhouette: Smooth, normally positioned silhouette without convincing enlargement; sternal contact is not excessive and the caudal border is largely distinct from the diaphragm. Chamber size is not reliably assessed on LL alone.
> 10. Great and pulmonary vessels: Visible aortic contour, caudal vena cava and pulmonary vessels are not grossly enlarged; superimposition limits separate assessment of some pulmonary arteries and veins.
> 11. Lungs: Adequate volume with slight central bronchial prominence of uncertain significance. No visible focal consolidation, discrete nodule or lobar volume loss; overlap limits detection of subtle lesions.
> 12. Incidental changes and devices: No additional incidental finding or radiopaque device is visible in the included field.
> Impression: Slight central bronchial prominence, equivocal for a mild bronchial pattern. No other convincing thoracic abnormality on this single LL view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · -**

> Feline thorax, single left/right lateral (LL) projection, no history. All findings are limited to one view; lesions may be hidden by superimposition or lack of an orthogonal view, and nonvisualization does not exclude disease.
> 
> 1. Technical: The field includes the caudal cervical region, thoracic inlet, entire thorax and cranial abdomen. Exposure is adequate, with mild noise. Dorsal rib arcs are nearly superimposed, so rotation is minimal. Inspiration is good to deep. The forelimbs are not fully drawn cranially, so the shoulder and brachial musculature overlie the cranial thorax, and the cranioventral thorax is only partly assessable.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and muscular layers are symmetric in thickness and opacity. No gas, mineralization or mass is seen. No visible change; moderate confidence.
> 
> 3. Skeleton: Ribs, sternebrae, thoracic and cranial lumbar vertebrae and the visible scapulae and humeri show no fracture, lysis or proliferation. The long linear opacity cranially is the scapular spine. No visible change. Fine rib or vertebral detail is limited by superimposition, so subtle lesions cannot be excluded.
> 
> 4. Diaphragm and cranial abdomen: The diaphragm is smooth and continuous. It is positioned caudally at about T12–T13 and is somewhat flattened, with a wide, sharp lumbodiaphragmatic recess. Interpretation is deep inspiration versus mild pulmonary hyperinflation; uncertain. The stomach contains mottled ingesta and gas. Liver size appears within normal limits. No free abdominal gas or loss of serosal detail is evident on this view.
> 
> 5. Pleural space: No fissure lines are seen. The lung margins reach the thoracic wall, and there is no retraction or scalloping. There is no pleural gas. No visible pleural effusion or pneumothorax; moderate confidence. Small volumes cannot be excluded on a single lateral.
> 
> 6. Mediastinum: The cranial mediastinum is partly obscured by forelimb superimposition. No mass effect or tracheal displacement is seen. Sternal and tracheobronchial lymph node regions show no visible enlargement. Widening cannot be assessed without a VD/DV view.
> 
> 7. Trachea: The trachea is continuous and of uniform lumen from the neck to the carina. It runs parallel to or diverges slightly from the spine. The carina and main bronchi show no visible compression or elevation. No visible change.
> 
> 8. Esophagus: Not seen, with no gas or fluid dilation. No visible change, but esophageal disease cannot be fully assessed on survey radiographs.
> 
> 9. Cardiac silhouette: The heart is of normal to small-normal size, normal position and smooth contour. Sternal contact is limited, consistent with deep inspiration or hyperinflation. No visible chamber enlargement. Mild changes cannot be excluded without an orthogonal view or echocardiography.
> 
> 10. Vessels: The caudal vena cava is straight and of normal width. The aorta shows no visible abnormality. Cranial lobar pulmonary vessels are only partly assessable because of superimposition. Caudal lobar vessels appear proportionate and tapering. No visible change; low–moderate confidence.
> 
> 11. Lungs: Lung volume is large and the lungs are hyperlucent. A faint, mild bronchial or bronchointerstitial pattern is possible in the caudodorsal lung, considered equivocal. No alveolar pattern, nodule or mass is seen. Interpretation: possible mild hyperinflation with an equivocal bronchial pattern, which could fit lower airway disease such as feline asthma or bronchitis, but the findings are nonspecific and may reflect deep inspiration alone.
> 
> 12. Incidental and devices: No devices or foreign material are seen. No significant incidental findings.
> 
> Impression: No definitive thoracic abnormality is seen on this single lateral view. Equivocal findings are large lung volume with a caudal, flattened diaphragm and a possible mild bronchial pattern, which raise suspicion of lower airway disease but are not diagnostic. The cardiac silhouette and pleural space show no visible change. The cranial thorax and mediastinum are incompletely assessable. An orthogonal view (DV/VD) and the opposite lateral are recommended.

**GPT · Q3 · 3 · DV · -**

> 1. Technique — Single DV view with slight rotation, good lung expansion and adequate exposure; the entire thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues — No visible swelling, asymmetry or subcutaneous gas on DV.
> 3. Bones — No visible acute lesion of the ribs, thoracic vertebrae or included shoulder girdle; the sternum is superimposed on the spine and not independently assessable on DV.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic outline and sharp costophrenic angles; no gross change in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space — Lung margins extend to the chest wall without retraction; no visible fissure widening, pleural fluid or pleural gas on DV.
> 6. Mediastinum — No visible widening, shift or focal contour bulge; individual lymph nodes are not resolved, so enlargement is not excluded.
> 7. Trachea and bronchi — Visible tracheal air column is near midline without obvious narrowing; the carina and main bronchi are incompletely resolved due to superimposition.
> 8. Esophagus — No visible gas or soft-tissue distention or adjacent mass effect; the nondistended esophagus is not separately resolved.
> 9. Cardiac silhouette — Normal apparent size and smooth contour, near midline with slight leftward apical orientation; no abnormal chest-wall or diaphragmatic contact on DV. Sternal contact is not assessable.
> 10. Vessels — Visible pulmonary arteries and veins taper without obvious enlargement or asymmetry; the proximal great vessels are not separately delineated.
> 11. Lungs — Well expanded, with mildly conspicuous bilateral bronchial markings of uncertain significance; no focal consolidation, lobar volume loss or discrete nodule visible on DV.
> 12. Incidental findings and devices — No visible devices or radiopaque foreign material; no side marker is present.
> 
> Impression: Mild nonspecific bronchial prominence. No focal pulmonary opacity, pleural abnormality or cardiac enlargement visible on this single DV view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · DV · -**

> Feline thorax, single DV projection; no history. Findings are limited by the single view, and nonvisualization does not exclude disease. 1. Technical: The field extends from the cervical spine and shoulders to the cranial abdomen. The spine is roughly midline with no marked rotation, though mild obliquity cannot be excluded. Inspiration appears deep and exposure is adequate. The forelimbs are drawn cranially and the scapulae overlap the cranial thorax, which partly obscures the cranial lung fields. 2. Thoracic wall, soft and subcutaneous tissues: Symmetric, with no visible swelling, gas or mineral. No visible change. 3. Ribs, sternum, vertebrae, shoulder girdle: Ribs, humeri, scapulae and visible vertebrae show no visible change. Costal cartilage mineralization is consistent with age-related change. The sternum is superimposed on the spine and cannot be assessed. 4. Diaphragm, costophrenic angles, cranial abdomen: The diaphragm is smooth and symmetric and lies fairly caudal, with sharp costophrenic angles. This may reflect deep inspiration or mild hyperinflation; uncertain on one view. The gastric fundus contains gas and ingesta on the left. The remaining cranial abdomen shows no visible change. 5. Pleural space: Lung margins reach the thoracic wall, with no visible fissure lines, retraction or free gas. No visible change, but small effusion cannot be excluded on a DV view alone. 6. Mediastinum: Normal width and midline position on this view. The cranial mediastinum is partly obscured by spine and scapulae. Lymph nodes cannot be assessed. 7. Trachea, carina, main bronchi: The trachea is mostly superimposed on the spine. Its course appears midline but lumen and carina cannot be assessed adequately. 8. Esophagus: Not visualized, with no gas or dilation seen. Cannot be fully assessed. 9. Cardiac silhouette: Smooth margins, apex directed to the left, and width under about two-thirds of the thoracic width. It appears normal to slightly small and elongated. No visible enlargement, but size assessment is limited because a lateral view is needed. 10. Great vessels and pulmonary vessels: The aorta is not clearly prominent. Caudal lobar arteries and veins are visible and appear similar in size and not enlarged. Hypovolemia is less likely but cannot be excluded. Cranial vessels are obscured. 11. Lungs: Volume is good to slightly increased and lucency is fairly high. A faint bronchial/bronchointerstitial pattern is possible in the caudal lobes; uncertain and possibly within normal limits. No visible focal nodule, mass or alveolar pattern. Cranial lobes are only partially assessable. 12. Incidental changes and devices: No devices. Mineralized costal cartilages. Impression: No definite thoracic abnormality on this single DV view. Possible mild pulmonary hyperinflation and/or a subtle bronchial pattern of uncertain significance; consider lower airway disease such as feline asthma if clinically supported. Cardiac size appears within normal to small limits. Right and left lateral views are recommended for complete assessment.

### Case-006

**GPT · Q1 · 1 · LL · -**

> Pleural space (LL): No visible pleural abnormality; no widened interlobar fissures, lung margin retraction, or peripheral pleural gas lucency. Small amounts of pleural fluid or gas cannot be reliably assessed on this single view.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 1 · LL · -**

> Feline thorax, single right/left lateral (LL) projection, no history. Pleural space: no visible change. The lung margins extend to the dorsal thoracic wall, the spine and the diaphragmatic crura. There are no visible interlobar fissure lines, no scalloped or retracted lung borders, and no rounding of the costophrenic angles. These features argue against moderate to large pleural effusion (moderate confidence). No free gas is seen between the lung and thoracic wall. The cardiac silhouette appears to contact the sternum and is not elevated, and no lung lobe is separated from the thoracic wall, so there is no visible evidence of pneumothorax (moderate confidence). Cranioventral pleural space: unclear. The forelimbs and shoulder soft tissues superimpose on the cranial thorax, which limits assessment of small cranioventral fluid or mass effect. Limitations: with a single lateral view, a small-volume effusion, minimal pneumothorax or pleural thickening cannot be excluded. An orthogonal (DV/VD) view would be needed for better sensitivity. Impression: no visible radiographic evidence of pleural effusion or pneumothorax on this single lateral view. The cranioventral thorax is partly obscured by forelimb superimposition, and small-volume pleural disease is not excluded.

**GPT · Q1 · 1 · VD · -**

> Pleural space: No visible abnormality on the single VD view; the lungs extend to the thoracic wall, with sharp costophrenic angles and no visible lung margin retraction or widened pleural fissures. Small volumes of pleural fluid or gas cannot be reliably assessed on this view alone.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 1 · VD · -**

> Feline thorax, single VD projection; assessment is based on this image only.
> 
> Pleural space, effusion: lung margins reach the thoracic wall on both sides, with no rounded or retracted lobe borders. No interlobar fissure lines are seen, and costophrenic angles are sharp with a clearly outlined diaphragm. Interpretation: no visible change. Uncertainty: low to moderate, because a small volume of fluid may not be detected on a single VD view.
> 
> Pleural space, pneumothorax: no lung margins are visibly retracted from the ribs, and lung markings appear to extend to the periphery. There is no gas lucency between lung and thoracic wall, and the heart is not elevated or displaced. Interpretation: no visible change. Uncertainty: moderate, because a small pneumothorax may not be detected without additional views.
> 
> Pleural space, fissure lines and pleural thickening: no linear soft-tissue opacities are seen between lobes. Interpretation: no visible change. Uncertainty: low to moderate.
> 
> Pleural space, cranial thorax (cranial to about the 4th rib): scapulae, forelimb soft tissues and the spine are superimposed on this region. Interpretation: unclear or partially not assessable. Small fluid volumes, a small pneumothorax or a pleural mass there cannot be excluded.
> 
> Pleural space, extrapleural or pleural masses: no focal soft-tissue opacity is seen along the visible thoracic wall or diaphragm. Interpretation: no visible change in the visualized areas. Uncertainty: moderate, because this is a single projection and some regions are superimposed.
> 
> Impression: no visible pleural abnormality on this VD view, with no radiographic signs of pleural effusion or pneumothorax in the assessable regions. The cranial thorax is only partially assessable because of superimposition. Nonvisualization does not exclude small-volume pleural disease, and orthogonal lateral views would be needed for full assessment.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible abnormality on the single left lateral view; no widened pleural fissures, dependent fluid opacity, or lung margin retraction. Trace fluid or air cannot be reliably assessed on this view and is not excluded.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 2 · LL · -**

> Pleural space (LL only): The lung margins reach the dorsal thoracic wall and the diaphragm. The caudodorsal and caudoventral lung-diaphragm angles appear sharp. Aerated lung reaches the sternum cranioventrally. No interlobar fissure lines, scalloping of lung borders or retraction of lung from the thoracic wall are seen. The cardiac silhouette is not elevated from the sternum, and there is no free gas lucency without vascular markings. Interpretation: no visible pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate. With a single projection, a small-volume effusion, a small or unilateral pneumothorax, or a subtle pleural thickening or mass could be missed, so this finding does not exclude pleural disease. Impression: No visible pleural space abnormality on this single lateral view. Orthogonal (VD/DV) and opposite lateral views would be needed for complete assessment.

**GPT · Q1 · 2 · VD · -**

> Pleural space: No visible abnormality on the VD view. The lungs extend to the thoracic wall, with sharp costophrenic angles and no visible lung retraction or widened pleural fissures. Small volumes of pleural fluid or air cannot be reliably assessed on this single projection.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 2 · VD · -**

> Feline thorax, single VD projection, no history; assessment is based on this image only. No side marker is identified (only a &#x27;2&#x27; label), so left and right are assumed from standard orientation. Collimation includes the full thorax and cranial abdomen. Positioning is acceptably straight.
> 
> Pleural space, free fluid: No visible change. Lung margins reach the thoracic wall on both sides, costophrenic angles are sharp and gas-filled, and there are no interlobar fissure lines, scalloped lung borders or widened soft-tissue band along the ribs. This argues against moderate or large effusion. Small-volume effusion cannot be excluded on a single VD projection; a DV or horizontal-beam view is more sensitive.
> 
> Pleural space, pneumothorax: No visible change. There is no lung-lobe retraction from the thoracic wall, no gas-only band without vessels, and the cardiac silhouette is not elevated from the sternum on this view. Lung fields appear generally lucent with sparse peripheral vascular markings, which is likely related to exposure or inflation. A small pneumothorax cannot be excluded without a lateral or horizontal-beam view.
> 
> Pleural space, thickening and fissure lines: No visible change. No pleural fissure lines are identified in any lung region.
> 
> Pleural space, masses and thoracic wall interface: No visible change. No extrapleural sign or pleural-based soft-tissue mass is seen along the costal margins. Ribs are visible without obvious lysis or fracture. Small or ventrally located lesions are only partially assessable on this view.
> 
> Pleural space, diaphragmatic and cardiophrenic region: Unclear. Diaphragmatic outlines are smooth and well defined. The cardiac silhouette is poorly delineated and largely superimposed on the spine and mediastinum, so the cardiophrenic angles cannot be reliably assessed. A small volume of fluid in this region cannot be confirmed or excluded.
> 
> Impression: No radiographic evidence of pleural effusion, pneumothorax, pleural thickening or pleural mass on this single VD projection. Small-volume effusion or pneumothorax cannot be excluded because of the single view and the poorly delineated cardiac silhouette. Orthogonal lateral views, plus a DV or horizontal-beam view if clinically indicated, are recommended for complete assessment.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible pleural abnormality on the left lateral view; no widened fissures, pleural fluid opacity, or lung margin retraction. Small volumes of pleural fluid or gas cannot be reliably assessed on this single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 3 · LL · -**

> Pleural space (LL only): Lung margins reach the dorsal and ventral thoracic wall and the diaphragm, with a lung-filled caudoventral wedge between the heart and the diaphragm. No interlobar fissure lines, scalloped or retracted lung borders, or rounded lung tips. No ventral fluid opacity silhouetting the cardiac or diaphragmatic borders. No free gas: the heart is not elevated from the sternum, and no gas lucency without vessels separates the lung from the thoracic wall. No pleural mass is identified. Interpretation: no visible pleural change. Uncertainty: moderate. With a single lateral view, small-volume effusion, minimal pneumothorax, and the side of any change cannot be excluded or assessed, and the soft-tissue superimposition of the forelimbs and shoulders cranially limits assessment of the cranial pleural space. Impression: No radiographic evidence of pleural effusion, pneumothorax or pleural mass on this single LL projection. Small-volume pleural disease is not excluded; an orthogonal (DV/VD) view or thoracic ultrasound is recommended if clinically suspected.

**GPT · Q1 · 3 · VD · -**

> Pleural space: No visible abnormality on the VD view; costophrenic angles are sharp, with no widened pleural fissures or lung margin retraction. Small volumes of pleural fluid or air may not be detectable on this single projection.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 3 · VD · -**

> Feline thorax, single VD projection, no history; assessment limited to this image. Positioning is reasonably straight, the thorax is well aerated, and the diaphragmatic cupola is flattened, suggesting a deep inspiration or a large lung volume. Pleural fluid: costophrenic angles appear sharp and lucent, with no interlobar fissure lines, no rounding of lung borders, and no soft-tissue opacity separating the lungs from the thoracic wall. No visible change; small-volume effusion cannot be excluded on a single VD view. Pneumothorax: the peripheral lung fields, especially laterally and caudally, are very lucent with few vascular markings. No retracted lung margin or visceral pleural line is clearly seen, and the cardiac silhouette is poorly defined and not obviously separated from the sternum or midline. Unclear; a mild pneumothorax cannot be confirmed or excluded on this view. Pleural thickening or mass: no focal pleural-based soft-tissue opacity or extrapleural sign is visible along the ribs. No visible change; small or flat lesions may be hidden by overlying ribs and scapulae. Cranial pleural space and mediastinal reflections: partly obscured by superimposed forelimbs, scapulae and spine. Not fully assessable. Impression: no definite pleural effusion or pleural mass is visible. Peripheral hyperlucency with reduced vascular markings and a flattened diaphragm make a mild pneumothorax or hyperinflation possible but unconfirmed. Not seeing these changes does not exclude disease. A horizontal-beam view or orthogonal lateral views, or thoracic ultrasound (e.g., TFAST), are recommended if clinically indicated.

**GPT · Q3 · 1 · LL · -**

> 1. Technique (LL): Diagnostic exposure and adequate inspiration. Mild rotation with incomplete rib superimposition; the full thorax and part of the cranial abdomen are included. Forelimb overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues: Smooth visible contours without focal swelling or subcutaneous gas; bilateral symmetry cannot be assessed on LL.
> 3. Skeleton: No visible fracture or destructive lesion of the ribs, sternum, thoracic vertebrae, or included shoulder girdle; superimposition limits fine osseous detail.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp visible costophrenic recesses; the stomach contains mottled ingesta. The abdomen is only partially included.
> 5. Pleura: Lung margins remain apposed to the chest wall, without visible retraction, widened fissures, or pleural fluid; small volumes of air or fluid may be occult on LL.
> 6. Mediastinum: No focal contour bulge or gross displacement on LL. Transverse width and lateral position are not assessable; lymph nodes are not individually resolved.
> 7. Trachea and main bronchi: The visible tracheal air column is patent without focal narrowing or deviation; the carina and proximal main bronchi are partly obscured by superimposition.
> 8. Esophagus: Not separately delineated; no visible gas or fluid distension, radiopaque foreign body, or adjacent mass effect. The esophageal wall is not assessable.
> 9. Heart: Silhouette is not visibly enlarged or displaced, with smooth contours, limited sternal contact, and separation from the diaphragm. Chamber-specific assessment is limited on LL.
> 10. Vessels: Visible aortic and caudal vena caval contours are not widened; visible pulmonary vessels taper without gross enlargement. Artery–vein comparison is limited by overlap.
> 11. Lungs: Adequate volume with mildly conspicuous perihilar bronchial markings, equivocal for mild bronchial thickening. No visible focal consolidation, discrete nodule, or mass; superimposition limits localization and detection of small lesions.
> 12. Incidental findings and devices: No radiopaque device or additional incidental finding is visible in the included field.
> Impression: Equivocal mild perihilar bronchial prominence; no other convincing thoracic abnormality on this single LL view. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · LL · -**

> Feline thorax, single right/left lateral (LL) projection; no orthogonal view, so lesion side and depth cannot be determined. 1. Technical: Adequate exposure and inspiration, with the diaphragm at about T12–13 and a large caudodorsal lung field. Mild obliquity is possible because the rib heads are not perfectly superimposed. The marked spinal flexion and the forelimbs/scapulae superimposed over the cranial thorax reduce assessment of the cranioventral thorax. The thoracic inlet is included, and the caudal field includes the cranial abdomen. 2. Thoracic wall/soft tissues: No visible swelling, gas or mineralization; no visible change. Fat cover appears moderate. 3. Bones: Ribs, sternebrae and vertebrae have no visible lysis, fracture or proliferation. The cervicothoracic curvature is most likely positional. The shoulder girdle is superimposed and only partly assessable. 4. Diaphragm/cranial abdomen: The diaphragmatic outline is smooth and continuous; no visible change. The liver margin is not clearly enlarged. The stomach contains mottled ingesta and the colon contains feces, both considered normal content. 5. Pleura: No visible pleural fluid, retraction or pneumothorax, and no visible fissure lines. The cranioventral pleural space is not fully assessable because of superimposition; small effusion cannot be excluded on one view. 6. Mediastinum: The caudal mediastinum is unremarkable. The cranial mediastinum and sternal lymph node region are poorly assessable due to limb superimposition; mass or lymphadenopathy is not excluded. 7. Trachea: The tracheal lumen is visible and of uniform diameter with no visible narrowing. Its course is partly influenced by neck/spine flexion. The carina and main bronchi are faintly seen; no visible change. 8. Esophagus: Not visualized and no gas dilation seen; nonvisualization does not exclude disease. 9. Cardiac silhouette: Located in the ventral mid-thorax with sternal contact, of approximately normal size and shape. The margins are partly indistinct cranially, so there is mild uncertainty about subtle enlargement. 10. Vessels: The caudal vena cava and aorta are visible and unremarkable. The caudal lobar arteries and veins appear proportionate where visible, though assessment is limited on a single lateral view. 11. Lungs: Good aeration. A mild bronchial/interstitial marking is suspected in the caudodorsal lung; it is equivocal and could be age-related, related to exposure, or reflect mild lower airway disease (e.g., feline asthma/bronchitis). No visible alveolar pattern, mass or nodule. The cranioventral lung is not fully assessable, and small nodules can be hidden by superimposition. 12. Incidental/devices: No devices; no other incidental findings. IMPRESSION: No definite thoracic abnormality on this single lateral view. Possible mild bronchial pattern (low confidence). Cranial thorax, cranial mediastinum and pleural space are limited by superimposition. Recommend an orthogonal (VD/DV) and opposite lateral view if clinically indicated.

**GPT · Q3 · 1 · VD · -**

> 1. Technique (VD only): Entire thorax and part of the cranial abdomen are included. Lung inflation and exposure are adequate; mild obliquity and forelimb overlap limit cranial thoracic detail.
> 2. Thoracic wall and soft tissues: No visible focal swelling, asymmetry, or subcutaneous gas on this view.
> 3. Skeleton: Mild lateral curvature of the thoracic spine may be positional. No visible displaced fracture or focal bone lesion in the included ribs, vertebrae, or shoulder girdle; the sternum is largely superimposed and not reliably assessed.
> 4. Diaphragm and cranial abdomen: Diaphragmatic contour is smooth and costophrenic angles are sharp. Mottled gas and soft-tissue opacity in the stomach is consistent with ingesta; the remainder of the abdomen is incompletely assessed.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction or widened fissures; no visible pleural effusion or pneumothorax.
> 6. Mediastinum: No visible widening, displacement, or focal contour bulge. Thoracic lymph nodes are not individually delineated and cannot be directly assessed.
> 7. Trachea and central bronchi: The visible tracheal air column is near midline without obvious focal narrowing; the carina and main bronchi are partly obscured and not fully assessed.
> 8. Esophagus: Not separately delineated; no visible gas or soft-tissue opacity suggests gross dilation. The lumen and wall are not assessable.
> 9. Cardiac silhouette: Slender, smooth silhouette with a leftward apex and no overt enlargement on VD. Sternal contact is not assessable on this projection.
> 10. Vessels: Visible pulmonary vessels taper without overt enlargement; artery-to-vein comparison and great-vessel contours are limited by superimposition.
> 11. Lungs: Adequate volume with generally uniform aeration. No convincing bronchial pattern, focal consolidation, or discrete nodule; the cranial lungs are partly obscured by the forelimbs.
> 12. Incidental findings and devices: External radiographic marker present; no visible implanted device or radiopaque foreign body.
> Impression: No overt cardiopulmonary abnormality on this single VD projection. Superimposition limits assessment of the cranial thorax and central airways; nonvisualization does not exclude disease.

**Opus · Q3 · 1 · VD · -**

> Feline thorax, single VD projection; no history. Assessment is limited to this one view. Image orientation is assumed standard: patient right on image left, with a &#x27;2&#x27; marker on image right. Laterality cannot be confirmed.
> 
> 1. Technical quality: Thoracic inlet to cranial abdomen is included and the forelimbs are drawn cranially. The spine is near midline with at most mild rotation, as the sternum is largely superimposed. Inspiration is deep. Exposure is adequate for bone and slightly dark for lung, so fine interstitial detail is limited. Diagnostic, with moderate limitation from the single view.
> 
> 2. Thoracic wall and soft tissues: No visible change. Symmetric soft tissues; no swelling or gas. Low uncertainty.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible change. Ribs are symmetric with no fracture or lysis. Spine and sternum overlap, which limits sternebral assessment. Scapulae and humeri are unremarkable. Low to moderate uncertainty.
> 
> 4. Diaphragm and cranial abdomen: Visible abnormality. The diaphragm is caudally positioned and flattened, with wide, sharp costophrenic angles. This fits marked inspiration or pulmonary hyperinflation. A gas- and ingesta-filled stomach lies on image right, with liver opacity on image left; no visible change there. Moderate uncertainty.
> 
> 5. Pleural space: No visible change. Lung margins reach the chest wall, with no fissure lines, retraction or pleural fluid or gas. Small volumes cannot be excluded on one view. Low to moderate uncertainty.
> 
> 6. Mediastinum: Narrow and midline. Cranial mediastinal width is within normal limits. Lymph nodes cannot be assessed on VD; nonvisualization does not exclude enlargement.
> 
> 7. Trachea, carina and main bronchi: Not assessable. The trachea is superimposed on the spine.
> 
> 8. Esophagus and adjacent structures: Not assessable. No visible dilation or gas.
> 
> 9. Cardiac silhouette: Unclear, possibly abnormal. The silhouette is poorly delineated, narrow and largely superimposed on the spine. It appears subjectively small with little lateral contact with the lungs. Interpretation: relative microcardia, which may reflect hypovolemia or dehydration, or an apparent small heart from hyperinflation and deep inspiration. Size cannot be measured reliably on this view. Moderate to high uncertainty.
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar vessels appear thin where visible. This is possibly consistent with hypovolemia but subjective and limited by exposure. Aorta and main pulmonary artery are not assessable. Moderate uncertainty.
> 
> 11. Lungs: Volume is increased and lungs are hyperlucent. Faint bronchial markings in the caudal lung fields are equivocal, with no definite bronchial pattern. No alveolar pattern, no focal nodule or mass and no consolidation are visible. Small lesions or subtle bronchial disease cannot be excluded. Moderate uncertainty.
> 
> 12. Incidental changes and devices: No devices. Marker &#x27;2&#x27; noted. No other incidental changes.
> 
> Impression: (1) Hyperinflated, hyperlucent lungs with a flattened, caudally displaced diaphragm. Differentials are deep inspiration and air trapping, as in feline lower airway disease or asthma; there is no definite bronchial pattern. (2) Small, poorly delineated cardiac silhouette with thin pulmonary vessels. Possible hypovolemia or dehydration versus an artifact of hyperinflation. (3) No pleural effusion, pneumothorax, mass or alveolar disease is visible. Recommend a lateral view (ideally both laterals) and clinical correlation, including hydration status and respiratory signs.

**GPT · Q3 · 2 · LL · -**

> 1. Technique: Single reported left lateral (LL) view; mild rotation (rib heads not fully superimposed), adequate lung inflation and exposure. The thorax and cranial abdomen are included; shoulder overlap limits the thoracic inlet.
> 2. Thoracic wall and soft tissues: No visible focal swelling, subcutaneous gas, or soft-tissue mass; the shoulders are superimposed on the cranial thorax.
> 3. Bones: No visible fracture, destructive lesion, or malalignment of the ribs, sternum, thoracic vertebrae, or included shoulder girdle; overlap limits assessment of the shoulders and cranial ribs.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp visible costophrenic recesses; the stomach contains mottled ingesta. The abdomen is only partly included.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, widened fissures, or pleural fluid; small volumes of pleural gas or fluid may be occult on this view.
> 6. Mediastinum: No visible focal contour bulge or displacement. Transverse width and lateral position are not assessable; lymph nodes are not separately seen.
> 7. Trachea and bronchi: Tracheal course and caliber are maintained where visible; the carina and proximal main bronchi show no gross narrowing. Distal branches are not individually assessed.
> 8. Esophagus: Not separately seen; no visible gas or soft-tissue distension along its expected course. The wall and nondistended lumen are not assessable.
> 9. Cardiac silhouette: No visible enlargement or contour distortion; position and sternal contact are within expected limits on the lateral view. Transverse size and chamber-specific enlargement are not reliably assessed.
> 10. Vessels: No visible enlargement of the aortic silhouette or identifiable pulmonary vessels; hilar overlap limits separate assessment of arteries and veins.
> 11. Lungs: Adequate volume and generally uniform aeration, with no convincing bronchial thickening, focal consolidation, or discrete nodule. Superimposition limits detection and localization of subtle lesions.
> 12. Incidental findings and devices: No additional incidental change, implant, tube, or radiopaque foreign body is visible in the included field.
> Impression: No convincing thoracic abnormality on this single lateral projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · LL · -**

> Feline thorax, single right/left lateral (LL) projection; no history. A single view limits assessment of laterality, pleural margins and small lesions.
> 1. Technical: The thoracic inlet to mid-abdomen is included. Mild rotation is possible; it cannot be confirmed without an orthogonal view. Inspiration is moderate to good, with dorsocaudal lung well aerated. Exposure is adequate. The forelimbs are not drawn cranially, so the scapulae, humeri and triceps mass overlie the cranial thorax. The cranioventral thorax is therefore only partially assessable.
> 2. Thoracic wall and soft tissues: No visible change in contour, emphysema or mass. Moderate subcutaneous and intra-abdominal fat. Low uncertainty.
> 3. Skeleton: Ribs, sternebrae, vertebrae and the included shoulder girdle show no visible fracture or lytic or productive lesion. The mild thoracic spinal curvature is likely positional. Detail is reduced where the shoulders superimpose.
> 4. Diaphragm and cranial abdomen: Diaphragmatic outline is smooth and continuous, with no visible change. The stomach contains granular ingesta, and the colon contains formed feces. The liver is not clearly enlarged. Costophrenic recesses are only partly assessable on a lateral view.
> 5. Pleural space: No visible pleural fluid, fissure lines, retraction of lung margins or pneumothorax. Small-volume effusion cannot be excluded, particularly in the obscured cranioventral thorax.
> 6. Mediastinum: Width cannot be assessed on a lateral view. There is no visible mass dorsal to the trachea. Sternal and tracheobronchial lymph nodes show no visible enlargement. The cranial mediastinum is partly obscured by forelimb superimposition and is not fully assessable.
> 7. Trachea: The course is normal and diverges from the spine. The lumen is uniform, with no visible narrowing. The carina and main bronchi are visible without displacement. Low uncertainty.
> 8. Esophagus: Not visualized, with no gas or fluid dilation. This is a normal appearance; nonvisualization does not exclude disease.
> 9. Cardiac silhouette: Ventral mid-thorax in normal position. Size appears within normal limits subjectively, with no visible change. Margins are somewhat indistinct cranially because of superimposition. Sternal contact is not increased. Moderate uncertainty.
> 10. Vessels: The aorta and caudal vena cava show no visible change. Caudal lobar arteries and veins are visible and grossly proportionate. Cranial lobar vessels are not assessable because of superimposition.
> 11. Lungs: Volume is adequate. A possible mild bronchial pattern is present in the caudodorsal lung; this is equivocal and may reflect normal ageing or exposure. There is no visible alveolar pattern or nodule. Small nodules and cranioventral lesions cannot be excluded because of a single view and superimposition.
> 12. Incidental and devices: No devices. Normal abdominal content as above.
> Impression: No definitive thoracic abnormality on this single lateral view. Possible mild bronchial pattern; equivocal, and clinically relevant only with signs such as feline lower airway disease. The cranioventral thorax and cranial mediastinum are not fully assessable because the forelimbs are not extended. Recommend a repeat lateral with forelimbs pulled cranially, the opposite lateral and a VD/DV view if clinically indicated.

**GPT · Q3 · 2 · VD · -**

> 1. Technique (single VD): Mild rotation and lateral spinal curvature; lung inflation and exposure are adequate. The entire thorax and part of the cranial abdomen are included, with mild forelimb overlap cranially.
> 2. Thoracic wall and soft tissues: No visible focal swelling, subcutaneous gas, or chest wall defect on VD; subtle lesions may be obscured by superimposition.
> 3. Bones: Mild lateral thoracic spinal curvature may be positional; no visible displaced fracture or aggressive lesion in the ribs, vertebrae, or included shoulder girdle. The sternum is superimposed and not reliably assessed.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic margins and sharp costophrenic angles; no visible herniation. Mottled ingesta in the stomach; the remainder of the abdomen is only partly included.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, fissure widening, or pleural opacity; no visible pneumothorax or effusion on VD.
> 6. Mediastinum: No visible widening, focal contour bulge, or convincing shift. Lymph nodes are not separately resolved, so mild enlargement cannot be assessed.
> 7. Trachea and bronchi: The visible tracheal air column has no obvious deviation or focal narrowing. The carina and main bronchi are partly obscured and not fully assessable.
> 8. Esophagus: Not separately delineated; no visible gas or soft-tissue distension along its expected course. The esophageal wall and lumen are not adequately assessed.
> 9. Cardiac silhouette: Smooth, elongated silhouette with the apex left of midline; no convincing enlargement or focal bulge on VD. Sternal contact and individual chamber size are not reliably assessed.
> 10. Vessels: No obvious great-vessel contour enlargement or dilation of the visible pulmonary vessels; separate arterial and venous calibers are not reliably assessed throughout.
> 11. Lungs: Adequate volume with mild perihilar bronchovascular prominence, equivocal for a mild bronchial pattern on VD. No visible focal consolidation, lobar volume loss, or discrete nodule.
> 12. Incidental findings and devices: No visible implanted device or radiopaque foreign body; the external side marker is an image annotation.
> Impression: No convincing acute thoracic abnormality on this single VD view. Mild perihilar bronchovascular prominence is nonspecific. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · VD · -**

> Feline thorax, single VD projection, no history; assessment limited to this image.
> 
> 1. Technical quality: Adequate exposure. Forelimbs extended cranially; field includes caudal cervical region to mid-abdomen, lateral thoracic walls included. Spinous processes and sternum largely superimposed, so rotation is minimal to mild. Inspiration appears good: diaphragm caudal, lungs well aerated. No laterality marker identified apart from the numeral &#x27;2&#x27;, so side assignment is assumed by convention (left on image right). Mild uncertainty.
> 
> 2. Thoracic wall/soft tissues: Symmetric soft tissues; no visible swelling, gas or mineralization. No visible change.
> 
> 3. Ribs, sternum, vertebrae, shoulder girdle: Ribs symmetric and intact as visualized, with no displaced fracture or lysis seen. Vertebrae are superimposed on the sternum and mediastinum, so subtle vertebral and sternal lesions are not assessable on VD. Humeri and scapulae appear unremarkable. No visible change, with limited assessment of the sternum and spine.
> 
> 4. Diaphragm and cranial abdomen: Diaphragmatic cupula smooth and continuous with sharp costophrenic angles bilaterally. Gas- and ingesta-filled stomach is in the left cranial abdomen; liver silhouette is within normal limits for VD. No visible change.
> 
> 5. Pleural space: Lung margins reach the thoracic wall. No visible fissure lines, retraction or free gas. No visible change. Small-volume effusion cannot be fully excluded on a single VD.
> 
> 6. Mediastinum: Cranial mediastinum is not widened beyond the superimposed spine and is midline. Lymph nodes (sternal, tracheobronchial) are not assessable on VD. No visible change, with limited assessment.
> 
> 7. Trachea: Largely superimposed on the vertebrae; it appears midline where seen, but lumen, carina and main bronchi are not reliably assessable. Unclear.
> 
> 8. Esophagus: Not visualized; no gas dilation evident. Nonvisualization is normal but does not exclude disease.
> 
> 9. Cardiac silhouette: Appears relatively small and narrow, centred or slightly left, with an elongated shape, and is largely superimposed on the spine. Its borders are partly indistinct, so size is unclear. No clear enlargement and no visible change. Possible normal variant or reduced volume; uncertainty is moderate, and a lateral view is needed.
> 
> 10. Great vessels and pulmonary vessels: Aortic arch is not clearly bulging. Caudal lobar arteries and veins are faintly visible and not visibly enlarged. Vessel diameter assessment is limited; no visible change.
> 
> 11. Lungs: Well inflated and symmetric, with no visible alveolar or nodular pattern or focal mass. Mild interstitial/bronchial markings near the right caudal hilar region are probably within normal limits, with mild uncertainty. No visible change otherwise.
> 
> 12. Incidental/devices: No devices. Numeral &#x27;2&#x27; marker present. Nothing else noted.
> 
> Impression: No visible thoracic abnormality on this single VD projection. Assessment of the cardiac size, mediastinal lymph nodes, trachea and spine is limited by superimposition. Orthogonal lateral views (right and left) are recommended before excluding thoracic disease.

**GPT · Q3 · 3 · LL · -**

> 1. Technique — Single left lateral (LL) view. The thorax is included from inlet to diaphragm; exposure and inflation are adequate. Mild obliquity and shoulder superimposition limit cranial thoracic detail.
> 2. Thoracic wall and soft tissues — No visible focal swelling, mass, or subcutaneous gas; left–right localization is limited on this view.
> 3. Skeleton — No visible displaced fracture or focal destructive lesion in the ribs, sternum, vertebrae, or included shoulder girdle; overlapping structures limit detail.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contour is smooth and the projected costophrenic recesses are sharp. The stomach contains mottled ingesta; the remainder of the abdomen is incompletely included.
> 5. Pleural space — Lung margins are not visibly retracted; no widened fissures or pleural gas or fluid are evident. Trace fluid cannot be excluded.
> 6. Mediastinum — No focal contour bulge or displacement is evident on LL. Transverse width and lateral position are not assessable; lymph nodes are not separately resolved.
> 7. Trachea and bronchi — The tracheal air column follows the expected course without visible focal narrowing. The carina and main bronchi are only partly resolved, limiting assessment of their caliber.
> 8. Esophagus — No visible gas or fluid distention or adjacent mass effect. The nondistended esophagus is not separately resolved and cannot be assessed directly.
> 9. Cardiac silhouette — Size, shape, and position are within expected lateral limits, with no obvious increase in sternal contact. Chamber-specific enlargement cannot be assessed reliably on LL alone.
> 10. Great and pulmonary vessels — No gross great-vessel contour enlargement or pulmonary vascular distention is visible; overlap limits separate assessment of arteries and veins.
> 11. Lungs — Lung volume is adequate, with mild perihilar bronchial prominence. No focal consolidation, discrete nodule, or lobar collapse is visible; dependent and superimposed lung regions are less well assessed.
> 12. Incidental findings and devices — No radiopaque device or other incidental thoracic finding is visible in the included field.
> Impression — Mild nonspecific perihilar bronchial prominence. No focal pulmonary, pleural, or cardiac abnormality is evident on this single LL view. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · -**

> Feline thorax, single right/left lateral (LL) projection; no history. Findings are limited by the single view: lateralisation, pleural detail, mediastinal width and small lesions cannot be fully assessed.
> 
> 1. Technical: Diagnostic. Rib heads and costochondral junctions are roughly superimposed, so rotation appears mild at most. Inspiration is good to deep: the diaphragm is caudal at about T11-T12 and caudodorsal lung is large. Exposure is adequate. The cranial thorax is relatively underpenetrated where the forelimb and shoulder musculature overlap. The field of view includes the caudal cervical region and cranial abdomen. Certainty is moderate.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and intra-abdominal fat is abundant, consistent with overconditioning or obesity. No visible gas, mass or wall defect. Certainty is moderate.
> 
> 3. Skeleton: Ribs, sternebrae, thoracic vertebrae and the included scapula and humerus show no visible fracture, lysis or aggressive change. Fine lesions in the cranial thorax cannot be excluded because of superimposition. Certainty is moderate.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and continuous. It is caudally positioned and possibly mildly flattened, which may reflect deep inspiration or hyperinflation. The costophrenic recesses are aerated. Liver size cannot be fully judged. The stomach and colon contain ingesta and faeces, with no visible abnormality. Certainty is moderate.
> 
> 5. Pleura: No visible pleural fissure lines, retraction of lung margins or pleural gas. Lung extends to the chest wall and sternum caudoventrally. Small-volume effusion cannot be excluded on a single view. Certainty is moderate.
> 
> 6. Mediastinum: No visible mass or widening in this plane. The cranial mediastinum is partly obscured by soft tissue and fat. Sternal and tracheobronchial lymph nodes are not visibly enlarged. Width cannot be assessed without a VD/DV view. Certainty is low to moderate.
> 
> 7. Trachea: Normal dorsal course with a uniform lumen and no visible narrowing. The carina and principal bronchi region show no visible change. Certainty is moderate.
> 
> 8. Oesophagus: Not visualised, with no gas or dilation. This is a normal finding, but nonvisualisation does not exclude disease.
> 
> 9. Cardiac silhouette: Size and shape appear within normal limits to small-normal. Sternal contact is normal. Borders are partly blurred by fat and summation. Mild cardiomegaly or chamber-specific change cannot be excluded on a lateral view alone. Certainty is moderate.
> 
> 10. Vessels: The caudal vena cava and aorta show no visible change. Lobar pulmonary arteries and veins are not clearly enlarged in the cranial lobes. The caudal lobar vessels are not fully assessable without a DV/VD view. Certainty is low to moderate.
> 
> 11. Lungs: Volume is increased or well inflated. There is a mild diffuse bronchial pattern with prominent bronchial walls, most evident in the caudodorsal lung. No alveolar pattern, nodules or masses are visible. Possible mild hyperinflation is uncertain because it may simply reflect inspiratory depth. Certainty is moderate.
> 
> 12. Incidental and devices: No devices. Obesity is noted.
> 
> Impression: Mild bronchial pattern with well-inflated, possibly hyperinflated lungs and a caudally positioned diaphragm. This raises suspicion of lower airway disease, such as feline asthma or chronic bronchitis, though it may partly reflect normal variation, obesity or deep inspiration. No visible pleural, cardiac or mediastinal abnormality. The single view limits the assessment, so an orthogonal VD/DV and the opposite lateral are recommended, with clinical correlation.

**GPT · Q3 · 3 · VD · -**

> 1. Technique (single VD): Full thorax and cranial abdomen included; lung inflation and exposure are adequate. Mild obliquity and spinal curvature limit assessment of symmetry.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; deep soft tissues are partly superimposed.
> 3. Skeletal structures: Lateral thoracic spinal curvature may be positional or structural. No visible displaced rib fracture or gross shoulder girdle lesion; sternum is poorly assessed in VD.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic outline and sharp costophrenic angles. The partly included stomach contains mottled ingesta; the remainder of the abdomen is not assessed.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, fissural thickening, pleural gas or fluid; small volumes may be occult on VD.
> 6. Mediastinum: No visible widening, shift or focal contour bulge. Individual lymph nodes are not resolved, so mild enlargement cannot be assessed.
> 7. Trachea and main bronchi: Visible tracheal air column shows no gross deviation or focal narrowing; the carina and main bronchi are incompletely resolved.
> 8. Esophagus: Not separately delineated. No visible gas or soft-tissue distention along its expected course; the lumen and wall are not assessable.
> 9. Cardiac silhouette: Smooth, elongated silhouette with the apex slightly left of midline and no convincing enlargement. Sternal contact and chamber-specific contours are not reliably assessed on VD.
> 10. Great and pulmonary vessels: Visible pulmonary vessels taper without obvious enlargement; arterial–venous comparison and great-vessel contours are limited by superimposition.
> 11. Lungs: Adequate volume with mild perihilar bronchovascular prominence of uncertain significance. No convincing diffuse bronchial thickening, focal consolidation or discrete nodule; subtle lesions may be obscured on a single view.
> 12. Incidental findings and devices: No other visible incidental abnormality or implanted device; external radiographic marker present.
> 
> Impression: No convincing cardiopulmonary abnormality on this single VD projection. Thoracic spinal curvature may be positional or structural. Nonvisualization on this view does not exclude disease.

**Opus · Q3 · 3 · VD · -**

> Feline thorax, single VD projection, no history. Image laterality is assumed to be the standard orientation (patient right on image left); no confirmed L/R marker is visible (only the marker &#x27;2&#x27;).
> 1. Technical: Evidence: the field covers the caudal cervical region to the mid-cranial abdomen; the forelimbs are drawn cranially; the sternum is largely superimposed on the spine, with mild uncertain rotation. The lung fields are dark and the caudal thorax is large. Interpretation: diagnostic but limited. Inspiration appears deep, possibly hyperinflated. Exposure is adequate to slightly high for lung, with low soft-tissue contrast. The cranial thorax is partly obscured by scapulae and humeri. Uncertainty: moderate.
> 2. Thoracic wall and soft tissues: Evidence: symmetric soft tissues; no visible gas, mass or swelling. Interpretation: no visible change. Uncertainty: low.
> 3. Bones: Evidence: ribs, visible vertebrae and the included shoulder girdle and humeri show no visible fracture, lysis or proliferation. The sternum is superimposed on the spine and the cervicothoracic vertebrae on the limbs. Interpretation: no visible change for ribs, vertebrae and shoulder girdle; sternum not assessable. Uncertainty: moderate.
> 4. Diaphragm and cranial abdomen: Evidence: the diaphragmatic outline is smooth and continuous and appears caudally positioned and somewhat flattened. Costophrenic angles are sharp and deep. The stomach is left-sided with granular, food-like content, and the liver is not enlarged. Interpretation: caudal, flattened diaphragm, possibly from deep inspiration or hyperinflation. Abdomen shows no visible change. Uncertainty: moderate.
> 5. Pleural space: Evidence: lung margins contact the chest wall; no fissure lines, retraction or pleural fluid opacity. Interpretation: no visible change; a small volume of fluid or air is not excluded on a single VD. Uncertainty: low to moderate.
> 6. Mediastinum: Evidence: the cranial mediastinum is narrow and superimposed on the spine; no widening or shift. Interpretation: no visible change; lymph nodes cannot be assessed. Uncertainty: moderate.
> 7. Trachea, carina and bronchi: Evidence: superimposed on the spine. Interpretation: not assessable on this projection. Uncertainty: high.
> 8. Esophagus: Evidence: no gas or dilation seen. Interpretation: no visible change but largely not assessable. Uncertainty: high.
> 9. Cardiac silhouette: Evidence: poorly defined and narrow, largely superimposed on the spine, with low contrast to lung. Interpretation: size and shape cannot be reliably assessed. It may be small, for example from hypovolemia or deep inspiration, or simply obscured by technique. Uncertainty: high.
> 10. Vessels: Evidence: pulmonary vessels are thin and difficult to trace; the aorta and caudal vena cava are not clearly defined. Interpretation: vessels may be small, but size is not reliably assessable. Uncertainty: high.
> 11. Lungs: Evidence: large, hyperlucent lung fields; no alveolar opacity, nodule or mass; at most a faint, equivocal interstitial or bronchial marking caudally on the right. Interpretation: increased lung volume and lucency. Differentials are deep inspiration, overexposure, hyperinflation (such as feline lower airway disease) or hypovolemia. No focal lesion is seen, but nonvisualization does not exclude small nodules or disease hidden behind superimposed structures. Uncertainty: moderate to high.
> 12. Incidental findings and devices: no devices; no incidental change seen.
> IMPRESSION: Single VD view with limited assessment. Lungs appear large and hyperlucent with a caudal, flattened diaphragm. This may be technical or reflect hyperinflation (consider lower airway disease) or hypovolemia; correlate clinically. The cardiac silhouette and pulmonary vessels are poorly defined and possibly small, so they cannot be reliably assessed. No pleural effusion, pneumothorax, focal pulmonary lesion or skeletal lesion is visible. Recommend orthogonal right and left lateral views and correlation with hydration and respiratory status.

### Case-007

**GPT · Q1 · 1 · LL · -**

> Pleural space: No visible lung margin retraction, widened pleural fissures, or dependent fluid opacity on this left lateral view. The pleural space is assessable for gross change, but small volumes of gas or fluid may not be visible on a single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view.

**Opus · Q1 · 1 · LL · ?**

> Pleural space (LL only): No visible pleural fissure lines, no scalloping of ventral lung margins, and no retraction of lung borders from the dorsal thoracic wall or diaphragm in the mid and caudal thorax. Interpretation: no visible change of effusion there; uncertainty moderate, because small-volume effusion can be occult on a single lateral view. Pneumothorax: The cardiac silhouette appears in contact with the sternum. No gas-opaque space separates the lungs from the thoracic wall or diaphragm, and pulmonary markings extend to the periphery. Interpretation: no visible change; uncertainty moderate, as small or dorsal pneumothorax may not be seen without additional views. Cranial thorax, cranioventral pleural space: Superimposed forelimb and shoulder soft tissue, with limited contrast, obscures this region. Interpretation: unclear or only partially assessable; a cranial mediastinal or pleural process or small effusion cannot be excluded here. Pleural mass or thickening: none identified; nonvisualization does not exclude it. Incidental: The stomach is markedly distended with ingesta, causing mild cranial displacement of the diaphragm. This is not a pleural finding. Impression: No visible radiographic evidence of pleural effusion or pneumothorax in the assessable mid and caudal thorax. The cranioventral thorax is only partially assessable. Single-projection limitations apply; orthogonal (VD/DV) and opposite lateral views are recommended if pleural disease is clinically suspected.

**GPT · Q1 · 1 · VD · -**

> Pleural space: No visible pleural abnormality on the VD view; the costophrenic angles are sharp, with no widened pleural fissures, lung margin retraction, or peripheral pleural gas. Small volumes of fluid or air cannot be excluded on a single projection.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 1 · VD · -**

> Pleural space (VD only): No visible change. The lung margins reach the thoracic wall bilaterally, and no interlobar fissure lines, lung lobe retraction, rounded lobe margins or scalloping of the cardiac or diaphragmatic borders are seen. The costophrenic angles appear sharp. There is no free gas lateral to the lungs, and pulmonary markings extend to the periphery. Interpretation: no radiographic evidence of pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate. The cranial thorax is partly obscured by forelimb and soft-tissue superimposition, the patient is rotated and the spine is curved, and only one projection is available. A small volume of pleural fluid or gas, or a small pleural lesion, cannot be excluded. Not visualizing these does not exclude disease. Impression: No visible pleural space abnormality on this single, rotated VD projection. Orthogonal lateral views, ideally both laterals, are needed to assess the pleural space more fully. Thoracic ultrasound can be used if pleural disease is suspected clinically.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible pleural abnormality on the single left lateral view; no lung lobe retraction, widened pleural fissures, or dependent pleural soft-tissue opacity. Small volumes of pleural fluid or gas cannot be reliably assessed on this view.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 2 · LL · -**

> Pleural space: Caudodorsal and caudoventral lung margins extend to the thoracic wall and diaphragm. No interlobar fissure lines, no retraction or scalloping of lung borders, no free gas (pneumothorax) and no cardiac elevation are seen. The cardiac and diaphragmatic outlines remain partly discernible. Interpretation: no visible pleural change in the caudal thorax. Uncertainty: moderate. The cranial and cranioventral thorax is partly obscured by superimposed thoracic limbs and soft tissue, so that region is only partially assessable. A small-volume effusion or minimal pneumothorax cannot be excluded on a single lateral projection without an orthogonal view. Incidental extrathoracic finding: the stomach is markedly distended with ingesta. Impression: no radiographic evidence of pleural effusion or pneumothorax in the assessable regions. The cranioventral thorax is limited by superimposition, and nonvisualization does not exclude subtle pleural disease. An orthogonal view (VD/DV) is recommended if clinically indicated.

**GPT · Q1 · 2 · VD · -**

> Pleural space: No visible abnormality on this VD view. The lungs extend to the thoracic wall and the costophrenic angles are sharp, without fissure widening or lung margin retraction. Trace pleural fluid or air cannot be reliably assessed on this single projection.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 2 · VD · -**

> Pleural space: Aerated lung margins reach the thoracic wall bilaterally from mid to caudal thorax. No interlobar fissure lines, no lung lobe retraction or rounded lobe margins, and the costophrenic angles appear sharp. No free gas lateral to the lungs. Interpretation: no visible pleural change. Uncertainty: assessment is limited by rotation and spinal curvature, superimposition of the forelimbs and soft tissue over the cranial thorax (cranial pleural space partly not assessable), and the single VD view. A small effusion, especially in the cranial or dependent ventral space, or a small pneumothorax cannot be excluded.
> Incidental, outside the requested region: the abdomen is markedly distended, with a large food-filled stomach and well-filled bowel. The diaphragm appears intact, and the pleural evaluation is not otherwise compromised.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this rotated single VD view. The cranial pleural space is only partly assessable. Small-volume pleural disease is not excluded; orthogonal lateral views are recommended if clinically indicated.

**GPT · Q1 · 3 · LL · -**

> Pleural space (LL): No visible lung margin retraction, widened interlobar fissures, or dependent pleural opacity to suggest pneumothorax or effusion. The pleural space is assessable for gross changes, but small or localized abnormalities cannot be excluded on this single view.
> Impression: No radiographically visible pleural abnormality.

**Opus · Q1 · 3 · LL · -**

> Pleural space: Dorsal and caudoventral lung margins reach the thoracic wall, diaphragm and sternum, with no visible pleural fissure lines, scalloping, retraction or rounding of lung margins, and no free gas or cardiac elevation from the sternum. This suggests no visible pleural effusion or pneumothorax; confidence is moderate. Cranioventral thorax: Not fully assessable because the forelimbs and soft tissue are superimposed and the region is cranial to the main lung field, so small-volume effusion or mass effect cannot be excluded. Technique: A single lateral projection of a whole-body image with collimation not centred on the thorax limits sensitivity for small-volume fluid or gas. Incidental: The stomach is markedly distended with ingesta, displacing the diaphragm cranially. This is likely postprandial and does not affect pleural interpretation except by mildly reducing thoracic volume. Impression: No visible pleural effusion or pneumothorax on this single lateral view. The cranioventral pleural space is only partially assessable. Small-volume pleural disease is not excluded; orthogonal or opposite lateral views, or thoracic ultrasound, would be needed if clinically suspected.

**GPT · Q1 · 3 · VD · -**

> Pleural space: No visible lung margin retraction, pleural fissure widening, or costophrenic blunting. The pleural space is assessable on this VD view, but small amounts of pleural fluid or air cannot be excluded on a single projection.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 3 · VD · -**

> Pleural space: Lung margins appear to reach the thoracic wall bilaterally. No visible interlobar fissure lines, rounding or retraction of lung lobe margins, or soft-tissue opacity widening the pleural space. The costophrenic angles appear sharp. No free gas or retracted lung margins suggest pneumothorax. Interpretation: no visible pleural change. Uncertainty: moderate. This is a single VD whole-body projection with spinal curvature and rotation, and the cranial thorax is partly superimposed by soft tissue and the thoracic limbs. A small effusion, which pools dorsally on a VD and is less conspicuous, or a small pneumothorax cannot be excluded. Nonvisualization does not exclude pleural disease. Incidental: the abdomen is markedly distended and the diaphragmatic contour is intact on this view; this is outside the requested region and not further assessed. Impression: No radiographic evidence of pleural effusion or pneumothorax on this single rotated VD view. Small-volume pleural disease is not excluded; an orthogonal lateral and/or DV view or thoracic ultrasound is recommended if clinically indicated.

**GPT · Q3 · 1 · LL · -**

> 1. Technique — Single left lateral projection. Mild rotation with incomplete rib superimposition; exposure is adequate. Lung inflation is moderate, not clearly at peak inspiration. The full thorax is included, but the shoulders overlap the thoracic inlet.
> 2. Thoracic wall and soft tissues — Visible soft tissues are smooth, without focal swelling or subcutaneous gas; the two sides are superimposed.
> 3. Ribs, sternum, vertebrae and shoulder girdle — Visible bones show no displaced fracture or focal destructive change; shoulder overlap limits assessment of fine detail.
> 4. Diaphragm, costophrenic angles and cranial abdomen — The visible diaphragmatic contour is smooth and the caudodorsal costophrenic recess is sharp; the two recesses cannot be assessed separately. The stomach is distended with mottled ingesta and a small amount of gas.
> 5. Pleural space and lung margins — No visible fissure widening, lung retraction, or pleural gas or fluid on this view.
> 6. Mediastinum and lymph nodes — No visible focal mediastinal contour bulge or mass effect. Transverse width and lateral shift cannot be assessed; lymph nodes are not individually resolved.
> 7. Trachea, carina and main bronchi — The visible tracheal lumen is patent without focal narrowing or displacement; the carina and main bronchi are partly obscured by hilar superimposition.
> 8. Esophagus — Not separately delineated; no visible distension or radiopaque foreign material along its expected course. The wall and lumen are not assessable.
> 9. Cardiac silhouette — Smooth and within expected size and position on this lateral view, without visibly excessive sternal contact; chamber-specific enlargement cannot be assessed reliably.
> 10. Great vessels and pulmonary vessels — No gross enlargement of the visible aortic contour or pulmonary vessels; individual artery–vein pairs are not consistently separable.
> 11. Lungs — Moderate inflation with mild ventral opacity in the region of shoulder overlap, which may reflect superimposition or dependent change. No convincing diffuse airway pattern, focal consolidation, or discrete nodule is visible.
> 12. Incidental changes and devices — Ingesta-filled gastric distension as noted above; no devices are visible in the field.
> Impression — No definite cardiopulmonary abnormality on this single left lateral view. Gastric distension with ingesta. Superimposed or nonvisualized structures cannot be cleared of disease.

**Opus · Q3 · 1 · LL · -**

> Feline thorax, single left/right lateral projection (side not marked); no history. 1. Technical: Whole-body lateral, collimated to the body rather than the thorax. The thoracic field is included but off-centred. The forelimbs are not fully extended, so the shoulder and brachial soft tissues overlap the cranial thorax. Rotation appears mild to absent, with rib heads and the spine roughly superimposed. Inspiration appears adequate, with the caudodorsal lung well aerated. Exposure is acceptable for the lungs. Quality is limited for the cranial thorax and cardiac assessment, and no orthogonal view was provided. 2. Thoracic wall and soft tissues: No visible change. Subcutaneous fat is moderate and no gas or mass is seen. 3. Skeleton: Ribs, sternebrae, thoracolumbar vertebrae and included scapulae and humeri show no visible change, with no fracture or lysis seen. The cranial ribs and shoulder region are partly obscured by limb superimposition. 4. Diaphragm and cranial abdomen: The diaphragmatic outline is visible and continuous ventrally. The stomach is markedly distended with heterogeneous granular soft-tissue and mineral-like content, most consistent with a large volume of ingesta. It contacts the diaphragm and extends caudal to the costal arch. Colon contains formed faeces and gas. Significance is uncertain: likely a recent large meal, but gastric outflow delay cannot be excluded. 5. Pleural space: No visible change. There is no pleural fluid, retraction of lung margins or pneumothorax. The ventral cranial thorax is partly obscured, so small volumes cannot be excluded. 6. Mediastinum: The cranial mediastinum is not adequately assessable because of forelimb overlap. Width and position cannot be assessed on a lateral view alone. No obvious mass is seen. Sternal and tracheobronchial lymph nodes show no visible enlargement, with limited confidence. 7. Trachea: The visible intrathoracic course is continuous with a uniform gas lumen and no visible narrowing. Carina and main bronchi are only partly defined; uncertain. 8. Oesophagus: Not visualised, consistent with normal. Nonvisualisation does not exclude disease, and there is no gas or soft-tissue dilation. 9. Cardiac silhouette: Margins are incompletely defined because of soft-tissue superimposition and positioning. There is no obvious cardiomegaly and sternal contact appears normal. Size and shape are not reliably assessable; uncertain. 10. Vessels: The caudal vena cava and caudal lobar vessels appear proportionate where seen. The aorta is not well delineated. Cranial lobar vessels are not assessable. 11. Lungs: Volume appears adequate. Caudodorsal lung shows mild bronchial and interstitial markings, likely within normal limits for a cat or mildly prominent; low confidence. No alveolar pattern, nodule or mass is seen in the visible lung. The cranioventral lung is not assessable, and small nodules or mild disease are not excluded on a single view. 12. Incidental findings and devices: No devices. There is a marked gastric ingesta load. Impression: No definite thoracic abnormality is identified on this single, suboptimally positioned lateral view. Cranial thorax, mediastinum and cardiac silhouette are only partially assessable. Possible mild bronchial markings are of uncertain significance. The marked gastric distension with ingesta is the main finding and needs clinical correlation. Recommend thorax-centred right and left laterals plus a DV/VD view with forelimbs extended.

**GPT · Q3 · 1 · VD · -**

> 1. Technique: Single VD projection with mild rotation and lateral body curvature. Lung inflation and exposure are adequate for survey; the entire thorax is included, with a wide field extending through the pelvis. No side marker is visible.
> 2. Thoracic wall and soft tissues: No focal swelling or subcutaneous gas is visible; ventral soft tissues are partly superimposed on the thorax.
> 3. Bones: No gross fracture or destructive change in the visible ribs, vertebrae or included shoulder girdle. Lateral thoracolumbar curvature may be positional; the sternum is poorly assessed on VD.
> 4. Diaphragm and cranial abdomen: Diaphragmatic margins are smooth and the costophrenic angles are sharp. The stomach contains mottled ingesta and a small amount of gas; other cranial abdominal detail is limited.
> 5. Pleural space: Lungs extend to the chest wall without visible retraction, widened fissures or pleural fluid opacity. No visible pneumothorax or effusion on VD.
> 6. Mediastinum: No gross widening, shift or focal contour bulge. Individual lymph nodes are not resolved and cannot be assessed.
> 7. Trachea and main bronchi: The visible tracheal air column shows no gross deviation or narrowing; the carina and proximal main bronchi are not well resolved through superimposition.
> 8. Esophagus: No visible gas or fluid distension or adjacent mass effect. The nondistended esophagus is not separately assessable.
> 9. Cardiac silhouette: Smooth, elongate and near midline, without overt enlargement on VD. Sternal contact and chamber-specific size are not reliably assessed on this view.
> 10. Vessels: Visible pulmonary vessels taper without gross arterial or venous enlargement; great-vessel contours and some hilar branches are obscured by superimposition.
> 11. Lungs: Adequately expanded, with mild cranial and perihilar haze where soft tissues overlap. No convincing bronchial thickening, focal consolidation or discrete nodule; subtle disease may be obscured on a single projection.
> 12. Incidental findings and devices: No radiopaque foreign body, implant or support device is visible.
> Impression: No definite cardiopulmonary or pleural abnormality on this single VD projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · VD · -**

> Feline thorax, single VD projection (whole-body study; thorax not centred). Assessment limited to this view.
> 
> 1. Technical quality: Marked rotation and lateral curvature of the spine (likely positional), with sternum not superimposed on the vertebrae. Inspiration appears adequate to deep and exposure is acceptable for lung. Collimation includes the whole body, with the thorax off-centre and the cranial thorax and thoracic inlet partly obscured by the forelimbs. This is a suboptimal thoracic study; moderate limitation.
> 
> 2. Thoracic wall/soft tissues: No visible change. Subcutaneous fat is adequate, with no emphysema or mass seen. Moderate confidence.
> 
> 3. Ribs, sternum, vertebrae, shoulder girdle: The curvature of the vertebral column is most consistent with positioning. No visible fracture, lysis or proliferation. Sternum not assessable owing to rotation. Shoulders are partly included and show no visible change. Moderate confidence; congenital or vertebral anomaly not excluded on one view.
> 
> 4. Diaphragm, costophrenic angles, cranial abdomen: Diaphragmatic outline is smooth and continuous, and costophrenic angles are sharp, with no visible change. The cranial abdomen shows a markedly distended left-sided stomach containing granular, food-like material, and the abdomen overall is distended. Interpretation is a large meal versus gastric distension; clinical correlation is needed. Moderate confidence.
> 
> 5. Pleural space: No visible change. No pleural fissure lines, retraction or free gas is seen, and lung margins contact the thoracic wall. A small effusion cannot be excluded on a single VD view.
> 
> 6. Mediastinum: Width and contours are unclear and not reliably assessable owing to rotation. No gross mass or shift is evident beyond positional effect. Lymph nodes are not visualised, which does not exclude enlargement. Low confidence.
> 
> 7. Trachea, carina, main bronchi: Not assessable, as they are superimposed on the spine and the inlet is obscured. Not visualised does not mean normal.
> 
> 8. Esophagus: Not visualised; no dilation evident. Not assessable on this view.
> 
> 9. Cardiac silhouette: The heart appears relatively narrow and partly superimposed on the spine. Size and shape are not reliably assessable because of rotation and deep inspiration. No obvious cardiomegaly is seen. Low-to-moderate confidence; a small heart (e.g. hypovolaemia) cannot be distinguished from positional effect.
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar vessels are faintly visible and not obviously enlarged. Aorta, cranial vessels and veins are not assessable. Low confidence.
> 
> 11. Lungs: Well aerated with no visible change. No focal nodule, alveolar or marked bronchial pattern is seen in the visible fields. The cranial fields are partly obscured, so small lesions are not excluded. Moderate confidence.
> 
> 12. Incidental findings/devices: There are no devices. Incidental findings are abdominal distension with a large food-filled stomach and gas- and faeces-filled colon. Abdominal detail is otherwise outside the thoracic scope.
> 
> IMPRESSION: Technically limited, rotated whole-body VD. No visible pleural, pulmonary or diaphragmatic abnormality in the assessable regions. Cardiac, mediastinal, tracheal and oesophageal assessment is unreliable or not possible. There is a markedly distended food-filled stomach and abdominal distension. Recommend a repeated, well-positioned and collimated thoracic series (right and left lateral plus straight VD/DV) before excluding thoracic disease.

**GPT · Q3 · 2 · LL · -**

> 1. Technique — Single left lateral (LL) view. Rib heads are incompletely superimposed, indicating mild rotation. Inspiration and exposure are adequate for survey. The full thorax is included in a wide field; shoulder overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues — Visible contours are smooth, with no focal swelling or subcutaneous gas; cranial detail is limited by shoulder overlap.
> 3. Skeleton — No displaced fracture or focal destructive lesion is visible in the ribs, sternum, thoracic vertebrae or included shoulder girdle; superimposition limits assessment for subtle lesions.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contour is smooth and the visible costophrenic recess is sharp. The stomach is distended with mottled ingesta and a small gas cap; abdominal assessment is limited on this view.
> 5. Pleural space — Lung margins are not retracted and no fissure lines are visible. No visible pleural fluid or pneumothorax on LL.
> 6. Mediastinum — No focal contour bulge or gross displacement on LL. Transverse width and lateral position cannot be assessed; lymph nodes are not individually resolved and enlargement cannot be excluded.
> 7. Trachea and main bronchi — The gas-filled trachea follows an expected course without focal narrowing. The carina is visible, but the main bronchi are only partly traceable because of overlap.
> 8. Esophagus — Not separately delineated. No visible gas dilation or radiopaque foreign body along its expected course; the esophageal wall cannot be assessed.
> 9. Cardiac silhouette — Expected size, contour and position on LL, with ventral sternal contact and a visible gap from the diaphragm. Chamber-specific enlargement cannot be assessed reliably.
> 10. Great and pulmonary vessels — The visible aortic contour and pulmonary vessels are not overtly enlarged; superimposition limits separate assessment of pulmonary arteries and veins.
> 11. Lungs — Volume is adequate. Mild cranial ventral haze is in a region of shoulder overlap and may be positional. No convincing bronchial pattern, focal consolidation or discrete nodule is visible; subtle lesions may be obscured on this single view.
> 12. Incidental findings and devices — No radiopaque device or additional incidental thoracic finding is visible.
> 
> Impression: No convincing cardiopulmonary abnormality on this single LL projection. Ingesta-distended stomach. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · LL · ?**

> Feline thorax, single right/left lateral (LL) projection, no history; assessment limited to this image.
> 
> 1. Technical quality: Whole-body lateral centred on the abdomen, not a dedicated thoracic study. Forelimbs are not drawn forward, so shoulder and brachial soft tissues overlie the cranial thorax. Mild rotation cannot be excluded because rib heads are not fully superimposed. Probable expiratory or poorly inflated thorax with small lung area. Exposure is adequate for the abdomen; the thorax is mildly overexposed dorsally and underpenetrated cranioventrally. The cranial thorax is only partly assessable.
> 2. Thoracic wall and soft tissues: No visible swelling, gas or mineral in the visible wall. Moderate uncertainty because of limb superimposition cranially.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture, lysis or proliferation. Sternebrae appear aligned. Thoracolumbar curvature is most likely positional. Shoulders are superimposed on the cranial thorax and only partly assessable.
> 4. Diaphragm and cranial abdomen: The stomach is markedly distended with granular, mottled ingesta and its broad convexity abuts the diaphragm. The diaphragm appears cranially displaced, reducing thoracic volume. The diaphragmatic line is continuous where visible. Colon contains mineral-opaque faeces. Interpretation: marked gastric distension, likely recent large meal; gastric outflow obstruction cannot be excluded on one view. Moderate uncertainty.
> 5. Pleural space: No clear fissure lines or retraction of lung margins dorsally. The cranioventral thorax is soft-tissue opaque and partly obscured, so small-volume pleural effusion cannot be assessed or excluded there.
> 6. Mediastinum: Not adequately assessable on this single lateral, given cranial superimposition. No obvious dorsal or sternal lymph node mass is seen. Width and position cannot be judged without a VD/DV view.
> 7. Trachea, carina and main bronchi: Only partly visible. No obvious displacement or narrowing where seen. The cranial cervical-thoracic segment and the carina are poorly defined. Low confidence.
> 8. Oesophagus: No visible gas, fluid or mineral dilation in the visible thorax. The cranial portion is not assessable. Nonvisualization does not exclude disease.
> 9. Cardiac silhouette: The margins are poorly defined because of the cranial soft-tissue superimposition and the small thoracic volume. Size and shape cannot be reliably assessed, and no reliable vertebral heart score is possible. Neither enlargement nor normality can be confirmed.
> 10. Great vessels and pulmonary vessels: The aorta and caudal vena cava are only partly visible. Caudal lobar vessels look subjectively unremarkable in the dorsocaudal lung. Cranial lobar vessels are not assessable.
> 11. Lungs: Aerated lung is visible mainly dorsocaudally. A mild diffuse unstructured or bronchial pattern is suspected but most likely reflects expiration and exposure. No definite focal nodule or mass is seen. The cranioventral lung is poorly aerated or obscured, so consolidation, atelectasis or effusion there cannot be distinguished. Moderate-to-high uncertainty.
> 12. Incidental changes and devices: No devices or foreign material are seen. Faecal content is normal-appearing. The visible pelvis and hindlimbs are unremarkable.
> 
> Impression: Non-diagnostic thoracic study, being a single whole-body lateral with forelimbs superimposed and reduced inflation. The main visible finding is marked food-filled gastric distension, which displaces the diaphragm cranially and reduces thoracic volume. No definite thoracic abnormality is identified in the assessable dorsocaudal lung. The cardiac silhouette, mediastinum, cranial thorax and ventral pleural space are not reliably assessable, and disease there is not excluded. Recommend a dedicated three-view thorax (both laterals plus VD/DV) with forelimbs extended at peak inspiration, and clinical correlation regarding the gastric distension.

**GPT · Q3 · 2 · VD · -**

> 1. Technique: Single VD projection with mild rotation and lateral spinal curvature; lung inflation and exposure are adequate for survey. The entire thorax is included, with wide collimation extending through the pelvis.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; superimposition limits assessment of the ventral wall.
> 3. Osseous structures: Lateral thoracolumbar curvature may be positional. No displaced fracture or focal bone destruction is visible in the ribs, vertebrae, or included shoulder girdle; the sternum is obscured by spinal superimposition.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp costophrenic angles, without visible herniation. The stomach contains mottled ingesta and a small amount of gas; abdominal assessment is limited to this survey view.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, fissural lines, or pleural fluid. Small pleural collections may be occult on this VD view.
> 6. Mediastinum: No gross widening, shift, or focal contour bulge. Individual lymph nodes are not resolved, so mild enlargement cannot be assessed.
> 7. Trachea and main bronchi: The visible tracheal air column is near midline without gross narrowing; the carina and main bronchi are not adequately resolved.
> 8. Esophagus: No visible esophageal gas distention or adjacent mass effect. The esophagus is not separately delineated, precluding assessment of its wall and caliber.
> 9. Cardiac silhouette: Centrally positioned and ovoid, without gross enlargement or focal contour bulge. Sternal contact and chamber-specific enlargement cannot be reliably assessed on VD alone.
> 10. Vessels: Visible pulmonary vessels taper peripherally without gross enlargement. Great-vessel contours and individual pulmonary artery–vein pairs are incompletely resolved.
> 11. Lungs: Adequate inflation and generally even aeration, without a conspicuous bronchial pattern, focal consolidation, or visible nodule. Subtle disease may be obscured by superimposition.
> 12. Incidental findings and devices: No radiopaque device or foreign body is visible in the included field.
> Impression: No gross cardiopulmonary or pleural abnormality visible on this single VD projection. Subtle thoracic disease is not excluded.

**Opus · Q3 · 2 · VD · -**

> Feline thorax, single VD projection; the image is a whole-body view that also includes the abdomen and pelvis. Without an orthogonal lateral view, assessment is limited throughout.
> 
> 1. Technical quality: Visible: marked rotation and lateral spinal curvature through the thoracolumbar region, and the sternum is not superimposed on the spine. The scapulae and forelimb soft tissues overlie the cranial thorax. Inspiration appears adequate, with lungs extending to about T11-12, and exposure is acceptable. Interpretation: this is a whole-body view, so thoracic collimation is suboptimal. Uncertainty: the curvature is most likely positional. Rotation makes the mediastinum and heart unreliable to assess.
> 
> 2. Thoracic wall and soft tissues: No visible change; the wall is symmetric for the degree of rotation and has no gas or mass. The abdominal wall is markedly distended. Uncertainty: low for the thorax.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture or lytic or productive lesion. The vertebral curvature is consistent with positioning rather than true scoliosis, but this is not certain. The sternum is not assessable because of rotation and superimposition. The shoulders are only partly included.
> 
> 4. Diaphragm and cranial abdomen: Both diaphragmatic crura are smooth and continuous, and the costophrenic angles are sharp. The stomach on the left is markedly distended with granular, food-like content, and there is feces-filled colon. The abdomen is large overall; differentials are recent meal and/or obesity, and gastric distension of other cause cannot be excluded. Peritoneal detail appears adequate. Uncertainty: moderate.
> 
> 5. Pleural space: No visible pleural fluid, fissure lines or retraction of lung margins; lung margins contact the thoracic wall bilaterally. Pneumothorax is not identified, but small volumes cannot be excluded on a single VD.
> 
> 6. Mediastinum: Not reliably assessable. Width is distorted by rotation and superimposition on the spine. No obvious mass is identified, and lymph nodes are not visualized. Nonvisualization does not exclude disease.
> 
> 7. Trachea: Only partially seen; it is superimposed on the spine and cranial structures. The carina and main bronchi are not assessable.
> 
> 8. Esophagus: Not visualized and no gas-dilated esophagus is seen. This is not assessable for subtle disease.
> 
> 9. Cardiac silhouette: Visible but rotated, appearing narrow and elongated and largely superimposed on the spine. No overt enlargement is evident. Size and shape are not reliably assessable on this projection (moderate-high uncertainty).
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar vessels are faintly visible and not obviously enlarged. The aorta, main pulmonary artery and veins are not reliably assessable because of rotation.
> 
> 11. Lungs: Volume is adequate and lungs appear relatively lucent. Mild bronchial or interstitial markings are noted caudally, within or near normal limits for the technique. No focal nodule, mass or alveolar pattern is visible. Uncertainty: moderate, because a single view and superimposition limit detection of small lesions.
> 
> 12. Incidental findings and devices: No devices are seen. Incidental findings are the marked gastric food distension, fecal colon and large abdominal girth.
> 
> Impression: The study is technically limited, being a rotated whole-body VD only. No overt pleural, pulmonary or diaphragmatic abnormality is visible. Cardiac silhouette and mediastinum cannot be reliably assessed. A markedly food-distended stomach and large abdomen are noted, likely prandial and/or related to body condition, with clinical correlation advised. Recommend repeat, well-positioned, collimated thoracic radiographs, including right and left laterals plus a straight VD or DV.

**GPT · Q3 · 3 · LL · -**

> 1. Technique (LL): Single left lateral projection includes the entire thorax and abdomen. Mild rotation and shoulder overlap limit the cranial thorax; exposure is adequate. Lung inflation is moderate, with inspiratory phase uncertain.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; superimposition limits side-to-side assessment.
> 3. Bones: No visible displaced fracture or focal destructive lesion in the ribs, sternum, thoracic vertebrae or included shoulder girdle; overlapping structures limit detection of subtle lesions.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contour is smooth and the caudoventral costophrenic recess is sharp; the opposite recess is not separately assessable. The stomach is distended with mottled ingesta and some gas.
> 5. Pleural space: No visible fissure lines, lung-margin retraction or pleural opacity separating lung from chest wall; small-volume fluid or gas may be occult on this view.
> 6. Mediastinum: No visible focal contour bulge or dorsoventral displacement; transverse width and lateral position are not assessable. Lymph nodes are not separately resolved.
> 7. Trachea and main bronchi: The visible tracheal air column follows an expected course without focal narrowing; the carina and individual main bronchi are incompletely delineated by overlap.
> 8. Esophagus: Not separately visualized. No visible gas or fluid distension or adjacent mass effect; the esophageal wall is not assessable.
> 9. Heart: Cardiac silhouette is in the expected ventral position, with no obvious enlargement, contour distortion or excessive sternal contact; transverse size and individual chambers are not assessable.
> 10. Vessels: Visible caudal pulmonary vessels taper without obvious enlargement; artery–vein comparison and great-vessel margins are limited by superimposition.
> 11. Lungs: Moderate aeration with mild ventral opacity, likely from superimposition or dependent change. No convincing bronchial thickening, focal consolidation, nodule or mass; subtle or overlapping lesions may be occult.
> 12. Incidental findings and devices: Ingesta-filled gastric distension as above; no radiopaque device is visible.
> Impression: No definite thoracic abnormality on this single left lateral projection. Ingesta-filled gastric distension. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · x**

> Feline thorax, single right/left lateral (LL) projection; no history; this assessment is limited to this one image. 1. Technical: Whole-body lateral, not thorax-collimated or centered. Forelimbs are not drawn cranially, so the scapulae, humeri and triceps mass overlie the cranial thorax. Rotation is mild at most, judged by superimposed rib heads. Inspiration is moderate; caudodorsal lung is aerated. Exposure is adequate for the caudal thorax but the cranial thorax is underpenetrated. Cranial thorax is only partially assessable; moderate uncertainty. 2. Thoracic wall/soft tissues: No visible change in contour, swelling, gas or mineral; low-moderate certainty. Ventral cranial soft tissue is obscured by limb superimposition. 3. Skeleton: Thoracic vertebrae, ribs and sternebrae show no visible change in alignment, lysis or fracture; moderate certainty. Shoulder girdle is included but superimposed and only partially assessable. Mild kyphotic posture is likely positional. 4. Diaphragm/cranial abdomen: Diaphragmatic outline is visible caudodorsally. The stomach is markedly distended with granular/mottled ingesta and abuts and displaces the diaphragm cranially, reducing caudal thoracic volume. This is most consistent with a recent large meal; gastric distension from another cause cannot be excluded. Moderate fecal and gas content is present in the colon. Costophrenic recesses are not assessable on a single lateral. 5. Pleural space: No visible pleural fissure lines, retraction or gas in the visible caudal thorax. The ventral and cranial pleural space is not assessable because of superimposition and soft-tissue opacity; small effusion cannot be excluded. 6. Mediastinum: Cranial mediastinum is not assessable owing to forelimb overlap. Width and position cannot be judged on a lateral alone. Sternal and tracheobronchial lymph nodes are not assessable. 7. Trachea: Course is only partially traceable. Lumen, carina and main bronchi are not reliably assessable; low certainty. 8. Esophagus: Not visualized; no gas-dilated esophagus is seen. Nonvisualization is normal but does not exclude disease. 9. Cardiac silhouette: Margins are poorly delineated because of the cranioventral overlap and soft-tissue opacity. Size, shape and sternal contact are not assessable; enlargement or effusion cannot be confirmed or excluded. 10. Vessels: Caudal lobar vessels appear grossly proportionate; low certainty. Aorta, caudal vena cava, and cranial lobar and hilar vessels are not assessable. 11. Lungs: Caudodorsal lung has a mild bronchial/interstitial pattern, likely within normal limits for exposure and inspiration; possible mild bronchial pattern, low certainty. No visible focal nodule or consolidation in the assessable caudodorsal field. Cranial and ventral lung fields are not assessable. 12. Incidental/devices: No devices. Marked gastric ingesta and colonic feces are noted. Impression: Nondiagnostic-quality thoracic study (single uncollimated lateral, forelimbs superimposed, cranial thorax underexposed). Marked food-filled gastric distension displaces the diaphragm cranially. No definite abnormality in the assessable caudodorsal thorax. Heart, cranial mediastinum, trachea, and cranial/ventral lung and pleura are not assessable, and disease there is not excluded. Recommend repeating right and left laterals plus a VD/DV, collimated to the thorax with forelimbs extended cranially, ideally after fasting.

**GPT · Q3 · 3 · VD · -**

> 1. Technique (VD): Single wide-field exposure includes the entire thorax, abdomen and pelvis. Mild rotation and lateral body curvature are present; lung inflation and exposure are adequate for survey assessment.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas in the included tissues; deeper soft tissues are limited by superimposition on VD.
> 3. Osseous structures: Smooth thoracolumbar lateral curvature may be positional. No visible displaced fracture or focal destructive lesion in the ribs, vertebrae or included shoulder girdle; sternum is not separately assessable on VD.
> 4. Diaphragm and cranial abdomen: Diaphragmatic contour is smooth where visible, with sharp costophrenic angles and no visible herniation. The stomach contains mottled ingesta and a small gas cap.
> 5. Pleural space: Lung margins extend to the chest wall without visible retraction, widened fissures or pleural fluid opacity; small pleural collections are not excluded on VD.
> 6. Mediastinum: No convincing widening, shift or focal contour bulge on VD. Individual lymph nodes are not delineated and cannot be assessed.
> 7. Trachea and major bronchi: Visible tracheal air column is near midline without gross narrowing; the carina and main bronchial lumina are not reliably resolved.
> 8. Esophagus: No visible esophageal gas distension or adjacent focal soft-tissue bulge; the nondistended esophagus is not separately assessable.
> 9. Cardiac silhouette: Elongated, near-midline silhouette with slight leftward apical orientation and no convincing enlargement or focal contour bulge on VD. Sternal contact and dorsoventral dimensions are not assessable.
> 10. Great and pulmonary vessels: Visible peripheral pulmonary vessels taper without obvious enlargement; individual artery–vein comparisons and great vessel contours are limited by superimposition.
> 11. Lungs: Fairly symmetric inflation and aeration, without visible focal consolidation, discrete nodule or convincing diffuse bronchial or interstitial pattern. Subtle or superimposed lesions may be occult on one view.
> 12. Incidental findings and devices: Mild lumbar vertebral endplate spurring; no radiopaque device or foreign material visible.
> 
> Impression: No convincing cardiopulmonary or pleural abnormality on this single VD projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · VD · -**

> Feline thorax, single VD projection (whole-body field), no history; assessment limited to this one image.
> 
> 1. Technical quality: Thorax, abdomen and pelvis are included, with the thoracic inlet at the cranial edge. Marked curvature of the thoracolumbar spine and asymmetric sternum/spine superimposition indicate obliquity and rotation. Inspiration appears adequate, with the diaphragm at about T10-T11 and lucent lungs. Exposure is acceptable. The cranial thorax is partly obscured by superimposed forelimb soft tissue. Overall diagnostic quality is moderate. Rotation limits assessment of cardiac and mediastinal position.
> 
> 2. Thoracic wall and soft tissues: No visible change. No visible swelling, gas or mineralization. The cranial region is incompletely assessable because of forelimb superimposition.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture or lytic or proliferative lesion. The lateral curvature of the thoracolumbar spine is most likely positional; true scoliosis cannot be excluded on one view. Sternebrae are not assessable because they are superimposed on the spine. Scapulae are only partly included and not fully assessable.
> 
> 4. Diaphragm and cranial abdomen: Diaphragmatic outline is smooth and continuous. Costophrenic angles are sharp. The stomach is markedly distended with granular ingesta and displaces bowel caudally and to the right. This most likely reflects a recent large meal; gastric outflow delay cannot be excluded without history or follow-up. The abdomen is generally distended. The colon contains feces. Abdominal detail is otherwise not evaluated in depth.
> 
> 5. Pleural space: No visible change. No visible fissure lines, lung-margin retraction or pleural fluid. No visible pneumothorax, though a small volume cannot be excluded on a single VD view.
> 
> 6. Mediastinum: Width appears within normal limits. Position and contours are unclear because of rotation. No visible lymphadenomegaly, but sternal and cranial mediastinal nodes cannot be assessed on VD alone.
> 
> 7. Trachea, carina and main bronchi: Trachea is superimposed on the spine and only partly visible. The visible lumen appears normal. Carina and main bronchi are not reliably assessable.
> 
> 8. Esophagus: No visible gas or fluid dilation. Otherwise not assessable on survey VD.
> 
> 9. Cardiac silhouette: Largely superimposed on the spine, with mild asymmetry attributed to rotation. Size appears within normal limits or small-normal. Shape cannot be reliably assessed. Contact surfaces are not evaluable on VD. Uncertainty is moderate.
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar vessels are faintly visible and not enlarged. Aorta and pulmonary arteries are not clearly assessable because of superimposition.
> 
> 11. Lungs: Volume appears adequate and symmetric. There is no visible alveolar or interstitial infiltrate and no visible nodule or mass. Bronchial markings appear mildly prominent at most, which may be within normal limits. Focal lesions, especially in superimposed or cranial regions, cannot be excluded on a single projection.
> 
> 12. Incidental findings and devices: No devices. Large gastric food content and abdominal distension, as above. Hindlimbs and pelvis show no visible change.
> 
> Impression: No visible thoracic abnormality on this rotated single VD view. Cardiac and mediastinal assessment is limited. Marked gastric distension with ingesta is most likely postprandial. Spinal curvature is probably positional. Orthogonal right and left lateral views are recommended because a single view does not exclude thoracic disease.

### Case-008

**GPT · Q1 · 1 · LL · +**

> Pleural space: Ventral soft-tissue opacity partially effaces the cardiac and diaphragmatic margins, with apparent retraction of the ventral lung margins, favoring pleural effusion. No free pleural gas is visible. The side and volume of fluid cannot be reliably assessed on this single LL view; nonvisualization does not exclude a small pneumothorax.
> Impression: Suspected pleural effusion.

**Opus · Q1 · 1 · LL · +**

> Feline thorax, single left/right lateral (LL) view, no history; assessment limited to this one projection.
> 
> Pleural space: There is diffuse soft-tissue/fluid opacity throughout the ventral two-thirds of the thorax. The cardiac silhouette and diaphragmatic outline are effaced. Aerated lung is retracted dorsally from the sternum and diaphragm, with rounded, scalloped ventral lung margins. The aerated caudodorsal lung forms a wedge-shaped lucency separated from the thoracic wall. Interpretation: moderate to marked pleural effusion; high confidence. The nature of the fluid (transudate, exudate, chylous, haemorrhagic) cannot be determined radiographically.
> 
> Pneumothorax: No free gas is seen separating lung from the thoracic wall or spine. Low-volume pneumothorax cannot be fully excluded on a single view.
> 
> Pleural/mediastinal masses: Not assessable. The trachea is elevated dorsally and runs nearly parallel to the spine, which may reflect the effusion or a cranial mediastinal mass. A mass, including thymic lymphoma, cannot be distinguished from or excluded within the fluid opacity.
> 
> Cardiac silhouette and ventral lung: Not assessable because they are masked by the fluid. Nonvisualization does not exclude cardiomegaly, pulmonary disease or a mass.
> 
> Impression: Moderate to marked bilateral pleural effusion with dorsal lung retraction and tracheal elevation. Underlying cause is undetermined; differentials include congestive heart failure (cardiomyopathy), pyothorax, chylothorax, FIP, neoplasia such as a mediastinal mass, and haemothorax. Recommend thoracocentesis, which is both therapeutic and diagnostic with fluid analysis. Follow with repeat orthogonal views after drainage and echocardiography and/or thoracic ultrasound to evaluate the heart and cranial mediastinum.

**GPT · Q1 · 1 · DV · -**

> Pleural space (DV): No visible lung-lobe retraction, widened pleural fissures, or peripheral band of pleural gas or fluid. The pleural space is assessable for gross changes, but small collections may not be visible on this single view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view; small volumes are not excluded.

**Opus · Q1 · 1 · DV · +**

> Feline thorax, single DV projection. Pleural space: bilateral diffuse soft-tissue opacity across both hemithoraces, more than expected for the pulmonary parenchyma. Several thin, curvilinear soft-tissue to fluid-opaque lines cross the mid and caudal lung fields, most evident in the left hemithorax. These are consistent with widened interlobar fissures. Lung margins appear separated from the thoracic wall, especially caudolaterally. The cardiac silhouette and both diaphragmatic cupulae are effaced and cannot be clearly identified. Interpretation: findings are most consistent with bilateral pleural effusion, likely moderate. The amount is uncertain on a single DV view. Uncertainty: moderate. Positioning, body condition, mild rotation and exposure may contribute, and no orthogonal or horizontal-beam view is available. Pneumothorax: no visible free gas or retracted lung edge with gas lateral to it. Small volumes cannot be excluded on this view. Pleural masses or thickening: not assessable, because the fluid opacity may hide them. Nonvisualization does not exclude disease. Impression: bilateral pleural effusion is likely, based on fissure lines, retracted lung margins and effacement of the cardiac and diaphragmatic outlines. The underlying cause cannot be assessed, and cardiac and mediastinal structures are obscured. Recommend a lateral projection, thoracic ultrasound and thoracocentesis with fluid analysis if clinically appropriate.

**GPT · Q1 · 2 · LL · +**

> Pleural space (LL): Ventral soft-tissue opacity with retraction of the aerated lung margins and partial obscuration of the cardiac silhouette favors pleural fluid. No pleural gas is visible; fluid volume and laterality cannot be reliably assessed on this single view.
> Impression: Probable pleural effusion. No visible pneumothorax, although a small volume of pleural gas is not excluded.

**Opus · Q1 · 2 · LL · +**

> Pleural space: Diffuse homogeneous soft-tissue/fluid opacity fills the ventral thorax, completely effacing the cardiac silhouette and the ventral diaphragmatic outline. Aerated lung lobes are retracted dorsally and away from the sternum, with rounded, scalloped ventral margins, most evident in the caudodorsal lobe. The trachea appears dorsally displaced. Interpretation: moderate to marked bilateral free pleural effusion; high confidence. Uncertainty: the fluid type cannot be determined radiographically (transudate, exudate/pyothorax, chylothorax, hemorrhage or neoplastic). Underlying cardiomegaly, a cranial mediastinal or intrathoracic mass, or a diaphragmatic hernia is masked by the fluid and is not assessable; non-visualization does not exclude these. No pneumothorax is visible: there is no free gas separating the lung from the thoracic wall. Pleural thickening or nodules are not assessable because of the effusion. Impression: moderate to marked pleural effusion with dorsal lung retraction, obscuring the heart and ventral thoracic structures. Recommend thoracocentesis, which is therapeutic and allows fluid analysis, followed by repeat orthogonal radiographs (VD/DV) and/or thoracic ultrasound or echocardiography to evaluate the heart, mediastinum and diaphragm.

**GPT · Q1 · 2 · DV · -**

> Pleural space: On this single DV view, no definite lung-lobe retraction, widened pleural fissures, peripheral fluid opacity, or pleural air is visible. Limited soft-tissue detail prevents reliable assessment for small pleural collections.
> Impression: No definite pleural effusion or pneumothorax visible; small amounts of fluid or air are not excluded.

**Opus · Q1 · 2 · DV · +**

> Feline thorax, single DV projection, no history; interpretation limited by the single view. Pleural space: There is diffusely increased soft tissue opacity throughout both hemithoraces. Multiple thin curvilinear radiopaque lines run across both caudal hemithoraces, more numerous on the left, consistent with widened interlobar fissure lines. Lung lobe margins appear rounded and retracted from the costal wall, with a soft tissue opaque band between the lung and the ribs, most evident caudolaterally. The cardiac silhouette and diaphragmatic outline are effaced. Interpretation: visible abnormality, consistent with moderate to marked bilateral pleural effusion. The degree of certainty is moderate to high given the fissure lines and lobar retraction. The fluid type cannot be determined. Any concurrent mediastinal or cranial thoracic mass, cardiomegaly or pulmonary disease is not assessable because the fluid causes silhouetting. No pneumothorax is visible, but it cannot be fully excluded on a single DV view. Impression: Findings are most consistent with bilateral pleural effusion that obscures the cardiac silhouette and the diaphragm. Underlying cardiac, mediastinal or pulmonary disease cannot be assessed. Recommend thoracocentesis with fluid analysis, then repeat orthogonal radiographs and/or ultrasound.

**GPT · Q1 · 3 · LL · +**

> Pleural space: Ventral soft-tissue opacity partially obscures the cardiac silhouette and reduces the aerated lung volume ventrally, favoring pleural effusion. No pleural gas is visible; small volumes cannot be excluded on this single left lateral view.
> Impression: Suspected pleural effusion.

**Opus · Q1 · 3 · LL · +**

> Pleural space: Diffuse homogeneous soft-tissue/fluid opacity fills the ventral and cranioventral thorax. Aerated lung is limited to a small dorsocaudal triangle with retracted, rounded lobar margins separated from the thoracic wall. The cardiac silhouette and ventral diaphragmatic outline are effaced, and the trachea appears dorsally displaced and lies close to the spine. Interpretation: visible abnormality consistent with moderate to marked pleural effusion and secondary lung lobe retraction. Uncertainty: the fluid type (transudate, exudate, chylous, haemorrhagic) cannot be determined radiographically. An underlying cranial mediastinal mass, cardiomegaly or pleural mass is masked and cannot be assessed or excluded. No free gas suggesting pneumothorax is visible, but a single lateral view limits assessment. Impression: moderate to marked pleural effusion with dorsal lung retraction, effacing the heart and ventral structures. The heart, cranial mediastinum and ventral lung are not assessable on this image, and their nonvisualization does not exclude disease. Recommend thoracocentesis (therapeutic and diagnostic, with fluid analysis), then repeat orthogonal radiographs and/or ultrasound to look for an underlying cause such as a cranial mediastinal mass or cardiac disease.

**GPT · Q1 · 3 · DV · +**

> Pleural space: Bilateral peripheral soft-tissue opacity and poor definition of the cardiac silhouette suggest pleural fluid. No definite peripheral gas pocket is visible; small amounts of pleural gas or fluid cannot be excluded on this single DV view.
> Impression: Suspected bilateral pleural effusion; volume uncertain.

**Opus · Q1 · 3 · DV · +**

> Feline thorax, single DV projection, no history; this assessment uses this image only. Pleural space, fluid: visible change. There is diffuse increased soft-tissue opacity in both hemithoraces. Multiple thin curvilinear interlobar fissure lines are seen, most evident in the left caudal and mid hemithorax, with some on the right. The cardiac silhouette and diaphragmatic outline are largely effaced. Interpretation: bilateral pleural effusion, probably moderate. Uncertainty: moderate; pleural thickening or fibrosis could produce fissure lines, and a single view limits volume estimation. Pleural space, free gas: no visible change. No gas lucency is seen between the lungs and the thoracic wall, and no lung retraction with a gas-outlined margin is seen. Interpretation: no visible evidence of pneumothorax; this does not exclude a small pneumothorax on a single DV view. Pleural or mediastinal masses and the lung lobes adjacent to the fluid: not assessable. The superimposed fluid opacity obscures these regions, so nonvisualization does not exclude disease. Impression: findings are consistent with bilateral pleural effusion (fissure lines, effaced cardiac and diaphragmatic borders). No pneumothorax is visible. Underlying cardiac, mediastinal or pulmonary disease cannot be assessed. Recommend thoracic ultrasound and, if indicated, thoracocentesis with fluid analysis. Repeat orthogonal views after drainage.

**GPT · Q3 · 1 · LL · ?**

> 1. Technique — Single left lateral (LL) view includes the thoracic inlet through the diaphragm and part of the cranial abdomen. Mild rotation (rib heads not fully superimposed), modest lung inflation and image grain limit fine detail.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the cranial wall is partly obscured by shoulder superimposition.
> 3. Bones — No visible displaced fracture or aggressive bone lesion in the ribs, sternum, vertebrae or included shoulder girdle; overlap limits assessment of subtle lesions.
> 4. Diaphragm and cranial abdomen — Dorsal diaphragmatic contour is continuous; ventral contour and costophrenic recesses are indistinct. No visible abnormality in the small included portion of the cranial abdomen.
> 5. Pleural space — No definite fissure lines, lung-margin retraction or pleural gas. Ventral soft-tissue opacity is nonspecific; a small effusion cannot be excluded.
> 6. Mediastinum — No obvious focal mediastinal bulge or tracheal displacement. Transverse width and position cannot be assessed on LL; lymph nodes are not separately visible.
> 7. Trachea and bronchi — Visible tracheal lumen is patent without focal narrowing. The carina and main bronchi are only partly resolved.
> 8. Esophagus — Not separately visible; no visible gas dilation or radiopaque foreign body. The esophageal wall is not assessable.
> 9. Heart — Visible cardiac contour is rounded and ventrally positioned. The caudoventral margin blends with adjacent opacity, limiting assessment of size, shape and sternal contact.
> 10. Vessels — No gross enlargement of the visible dorsal aortic contour. Pulmonary arteries and veins are incompletely resolved and cannot be reliably compared.
> 11. Lungs — Modest inflation with mild hazy opacity greatest ventrally and mild bronchointerstitial prominence. No discrete mass or definite lobar consolidation is visible; low inflation and dependent atelectasis may contribute.
> 12. Incidental findings and devices — No device or other definite incidental finding visible within the field.
> 
> Impression — Mild nonspecific pulmonary opacity on a modestly inflated single LL view, possibly accentuated by dependent atelectasis. Ventral superimposition limits assessment of cardiac size and small-volume pleural fluid. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · LL · +**

> Feline thorax, single right/left lateral (LL) projection, no history; assessment limited by lack of orthogonal view. 1. Technical: Diagnostic exposure. Mild rotation is suggested by unsuperimposed rib heads and costochondral junctions. Inspiration is probably reduced because the dorsal lung field is small, though this is hard to judge with intrathoracic fluid. The field includes the thoracic inlet to the cranial abdomen; the cranial cervical region is not included. 2. Thoracic wall/soft tissues: No visible change; subcutaneous tissues are symmetric with no gas or mass. Moderate confidence. 3. Bones: Ribs, sternebrae, thoracic vertebrae and the included scapulae/humerus show no visible fracture, lysis or proliferation. Mild spondylotic change cannot be excluded at this exposure. Moderate confidence. 4. Diaphragm/cranial abdomen: The diaphragmatic outline is effaced ventrally and only partly seen dorsally, so it is not assessable. Costophrenic angles are rounded or obscured. The cranial abdomen shows normal-appearing gas in small intestine and colon; liver margins are not clearly assessable. 5. Pleural space: Visible abnormality. Diffuse homogeneous soft-tissue/fluid opacity fills the ventral and mid thorax. Lung lobes are retracted dorsally with rounded, scalloped margins and widened interlobar fissure lines, and aerated lung is separated from the sternum and chest wall. Interpretation: moderate to marked pleural effusion; high confidence. Fluid type cannot be determined. Pleural mass or other underlying disease cannot be excluded. 6. Mediastinum: Not assessable. The cranial mediastinum is obscured by fluid, and cranial mediastinal widening or mass (e.g. lymphoma/thymoma) cannot be excluded. Sternal and tracheobronchial lymph nodes are not assessable. 7. Trachea: Visible abnormality. The trachea is dorsally displaced and lies near-parallel to the spine. This may reflect effusion or a cranial mediastinal/cardiac mass; cause uncertain. The lumen appears patent without visible collapse. Carina and main bronchi are only partially seen and not fully assessable. 8. Esophagus: No gas-dilated esophagus is visible, but the esophagus is otherwise not assessable. 9. Cardiac silhouette: Not assessable. The silhouette is effaced by pleural fluid, so size, shape and sternal contact cannot be judged. Cardiomegaly is not excluded and is relevant to the cause of effusion (cardiomyopathy/CHF). 10. Vessels: Not assessable. The aorta, caudal vena cava and pulmonary arteries/veins are effaced; only faint dorsal vessels are visible. Venous congestion cannot be excluded. 11. Lungs: Pulmonary volume is reduced by compression. The dorsocaudal aerated lung shows mildly increased opacity, most likely from partial atelectasis. Ventral lung is not assessable. No focal lesion is seen in the visible lung, but nonvisualization does not exclude nodules, masses or pneumonia. Low-moderate confidence. 12. Incidental/devices: No devices or foreign material. Impression: Moderate to marked pleural effusion with dorsal lung retraction, compressive atelectasis and dorsal tracheal displacement. The cardiac silhouette, mediastinum and vessels cannot be assessed. Main differentials are cardiogenic effusion (CHF/cardiomyopathy), neoplastic effusion (e.g. mediastinal lymphoma), pyothorax, chylothorax and FIP. Recommend thoracocentesis with fluid analysis, then repeat orthogonal radiographs (DV/VD) after drainage, plus echocardiography and/or thoracic ultrasound.

**GPT · Q3 · 1 · DV · -**

> 1. Technique — Single DV view with mild rotation and grossly adequate lung inflation. The thorax and a small portion of cranial abdomen are included. Marked grain and poor soft-tissue contrast limit assessment.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas along the included chest wall; subtle lesions are not assessable.
> 3. Bones — No visible displaced fracture or gross malalignment of the ribs, vertebrae or included shoulder girdle. The sternum is superimposed on the spine and not separately assessable.
> 4. Diaphragm and cranial abdomen — Diaphragmatic margins and costophrenic angles are poorly defined on this DV view; the limited cranial abdomen shows no gross abnormality.
> 5. Pleural space — No definite lung-margin retraction, widened fissure or peripheral pleural gas line; small effusions or pneumothorax cannot be excluded.
> 6. Mediastinum and lymph nodes — No gross widening or shift is visible; mediastinal contours are indistinct, and individual lymph nodes are not assessable.
> 7. Trachea and bronchi — No gross tracheal deviation is visible; the lumen, carina and main bronchi are not consistently resolved.
> 8. Esophagus — No visible gas-distended esophagus or focal paraesophageal opacity; the nondistended esophagus is not assessable.
> 9. Cardiac silhouette — No gross displacement is visible, but the margins are too indistinct to reliably assess size, shape or contact with the sternum and diaphragm.
> 10. Vessels — A few branching hilar markings are visible, but the great vessels and individual pulmonary arteries and veins are not adequately resolved for caliber assessment.
> 11. Lungs — Lung fields are grossly expanded. Mild diffuse haziness is nonspecific given the image quality; no discrete mass, lobar consolidation or definite bronchial pattern is visible.
> 12. Incidental findings and devices — No device or other incidental finding is visible within the field.
> 
> Impression — Technically limited single DV study. No definite focal pulmonary lesion or large pleural gas or fluid collection is visible. Cardiac size and pulmonary vascular caliber are indeterminate; nonvisualization does not exclude disease.

**Opus · Q3 · 1 · DV · +**

> Feline thorax, single DV projection, no history. Assessment is limited to this one view; nonvisualization does not exclude disease.
> 
> 1. Technical: Thoracic inlet to cranial abdomen is included. The spine and sternum are superimposed, so there is no marked rotation. The image is grainy and noisy with moderate overall exposure. Inspiratory depth cannot be judged reliably because the diaphragm is not outlined. Diagnostic but limited.
> 
> 2. Thoracic wall and soft tissues: Symmetric, with no visible swelling, gas or mineralization. No visible change.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs, vertebrae, scapulae and humeri show no visible fracture or lysis. The sternum is superimposed on the spine and not assessable.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic cupula and costophrenic angles are not visualized; they are border-effaced by soft tissue opacity. A gas-filled stomach is in the expected left cranial abdomen. Interpretation: border effacement is most consistent with pleural fluid; a diaphragmatic hernia or mass is less likely but not excluded. Moderate uncertainty.
> 
> 5. Pleural space: Diffusely increased soft tissue opacity occupies the pleural space. Thin curvilinear soft tissue and fissure-like lines run along the inner rib margins, most evident on the left and caudally, suggesting lung lobes retracted from the thoracic wall. Interpretation: pleural effusion, likely moderate to marked. Moderate confidence on this single view.
> 
> 6. Mediastinum: The cranial mediastinum is widened and opaque between the scapulae. Margins are not separable from the surrounding fluid. Lymph nodes are not assessable. A cranial mediastinal mass cannot be excluded. Unclear.
> 
> 7. Trachea, carina and main bronchi: Only faintly seen, midline. Lumen, carina and main bronchi are not assessable.
> 
> 8. Esophagus: Not visualized; not assessable. No gas dilation is seen.
> 
> 9. Cardiac silhouette: Not identifiable. Its borders are effaced by pleural opacity, so size, shape and position cannot be assessed. Pericardial disease or cardiomegaly is not excluded.
> 
> 10. Great vessels and pulmonary vessels: Aorta, caudal vena cava and pulmonary arteries and veins are not assessable.
> 
> 11. Lungs: Pulmonary volume appears reduced and there is diffusely increased opacity, attributed mainly to superimposed pleural fluid and lobar retraction. Parenchymal patterns and focal lesions cannot be assessed and are not excluded.
> 
> 12. Incidental findings and devices: No devices. No other incidental findings.
> 
> Impression: Diffuse thoracic soft tissue opacity with fissure lines, retracted lung margins, and border effacement of the cardiac silhouette and diaphragm, most consistent with moderate to marked bilateral pleural effusion. The heart, cranial mediastinum (mass not excluded), vasculature and lung parenchyma cannot be assessed. Recommend thoracic ultrasound, thoracocentesis with fluid analysis, and repeat radiographs (orthogonal lateral views) after drainage.

**GPT · Q3 · 2 · LL · -**

> 1. Technique (LL): Single left lateral view with mild rotation (paired ribs offset), low lung inflation and a grainy, mildly underpenetrated image; the thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues: No visible focal swelling, soft-tissue mass or subcutaneous gas on this view.
> 3. Bones: No visible displaced fracture or focal bone destruction in the ribs, sternum, vertebrae or included shoulder girdle; the shoulders are partly superimposed.
> 4. Diaphragm and cranial abdomen: The diaphragm is cranially domed and partly silhouetted ventrally; the dorsal costophrenic recess remains aerated. No gross abnormality is visible in the limited cranial abdomen.
> 5. Pleural space: No definite fissure lines, lung-margin retraction or peripheral pleural gas; no overt effusion or pneumothorax, but small volumes cannot be excluded.
> 6. Mediastinum: No discrete contour bulge or mass is visible; transverse width and lateral shift are not assessable on LL. Lymph nodes are not separately resolved.
> 7. Trachea and bronchi: The visible tracheal lumen is patent without abrupt narrowing or deviation; the carina and main bronchi are poorly resolved.
> 8. Esophagus: No visible gas or fluid distension or displacement of adjacent structures; the nondistended esophagus itself is not delineated.
> 9. Cardiac silhouette: Broad ventral silhouette with substantial sternal contact and a partly obscured caudoventral border; mild enlargement is possible, but low inflation and rotation limit size, shape and contact assessment.
> 10. Vessels: No gross great-vessel contour abnormality is visible; pulmonary arteries and veins are too poorly separated to compare caliber reliably.
> 11. Lungs: Low volume with hazy, predominantly ventral soft-tissue opacity and mildly prominent bronchointerstitial markings; underinflation and dependent atelectasis may contribute. No discrete mass or definite lobar consolidation is visible.
> 12. Incidental findings and devices: Costal cartilage mineralization is visible; no implanted device or radiopaque foreign body is seen.
> 
> Impression: Low-volume, mildly rotated LL view with nonspecific ventral pulmonary opacity and an apparently broad cardiac silhouette. Underinflation and dependent atelectasis may account for some of these findings; mild cardiomegaly or underlying pulmonary disease cannot be excluded. Nonvisualization on this single projection does not exclude disease.

**Opus · Q3 · 2 · LL · +**

> Feline thorax, single right/left lateral (LL) view; no history. A single projection limits localisation and assessment of laterality.
> 
> 1. Technical: Mild rotation is likely, as rib heads are not superimposed. Thoracic limbs are not fully extended, so the scapulae, humeri and cervical soft tissues overlie the cranial thorax. Inspiratory effort is moderate. Exposure is adequate. The field of view includes the thoracic inlet to the cranial abdomen. Overall the study is diagnostic but limited for the cranial thorax.
> 
> 2. Thoracic wall and soft tissues: No visible change. Wall contour is smooth with no gas or mass. Confidence is moderate.
> 
> 3. Ribs, sternum, vertebrae, shoulder girdle: No visible change. No fracture or lysis is seen. Mild ventral spondylosis cannot be excluded. Superimposition of the shoulder limits assessment of the cranial ribs.
> 
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic outline is partly visible. The ventral cupula is effaced by ventral thoracic fluid opacity, so it is not assessable. The liver and gas-containing stomach and bowel are unremarkable as far as visible. Diaphragmatic hernia cannot be excluded on this view.
> 
> 5. Pleural space: Abnormal. There is a diffuse, homogeneous soft-tissue/fluid opacity throughout the ventral thorax. Aerated lung lobes are retracted dorsally and caudodorsally away from the sternum, with rounded lobe margins and widened interlobar fissure lines. This is consistent with moderate to severe pleural effusion. The fluid type cannot be determined. Confidence is high.
> 
> 6. Mediastinum: Not assessable. The cranioventral mediastinum is obscured by fluid. A cranial mediastinal mass (e.g. lymphoma, thymoma) cannot be excluded and is suspected given dorsal tracheal elevation. Lymph nodes are not assessable.
> 
> 7. Trachea: Abnormal or uncertain. The trachea is displaced dorsally and runs close to and parallel with the spine. This may be due to effusion, an underlying mediastinal mass or cardiomegaly. The lumen appears patent. The carina and main bronchi are poorly defined.
> 
> 8. Oesophagus: No visible gas distension. The oesophagus is otherwise not assessable.
> 
> 9. Cardiac silhouette: Not assessable. Silhouette sign with pleural fluid. Size, shape and position cannot be determined, and cardiomegaly cannot be excluded.
> 
> 10. Great vessels and pulmonary vessels: Not assessable owing to effusion. Only a few dorsal vessels are visible, and they show no obvious enlargement.
> 
> 11. Lungs: Volume is reduced because of compression and retraction. The visible dorsal aerated lung shows no definite focal lesion. Ventral lung opacity cannot be distinguished from atelectasis or fluid, so it is not assessable. Pneumonia, neoplasia or oedema in the obscured regions are not excluded.
> 
> 12. Incidental findings and devices: No devices are seen.
> 
> Impression: Moderate to severe pleural effusion with dorsal lung retraction and dorsal tracheal displacement. The cardiac silhouette and cranial mediastinum are obscured. Main differentials are a cranial mediastinal mass (e.g. lymphoma), cardiac disease (CHF), pyothorax/chylothorax or FIP. Recommend thoracocentesis with fluid analysis, then repeat orthogonal views (DV/VD and opposite lateral) and thoracic/cardiac ultrasound.

**GPT · Q3 · 2 · DV · -**

> 1. Technique (single DV): Ribs are nearly symmetric, with no substantial rotation. The thorax and a small portion of cranial abdomen are included. Graininess and poor soft-tissue contrast limit assessment; inspiratory phase is uncertain.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; subtle soft-tissue changes are not assessable.
> 3. Bones: No visible displaced fracture or gross malalignment of the ribs, thoracic vertebrae, or included shoulder girdle. The sternum is obscured by vertebral superimposition.
> 4. Diaphragm and cranial abdomen: The diaphragmatic contour and costophrenic angles are poorly defined and not reliably assessable. A small gas lucency projects over the included cranial abdomen, which is otherwise incompletely assessed.
> 5. Pleura: No definite lung-margin retraction, widened fissure, or peripheral pleural lucency. Poorly defined lung–chest wall interfaces limit detection of small effusions or pneumothorax.
> 6. Mediastinum: No gross widening or shift is visible. Mediastinal contours are indistinct, and lymph nodes are not separately resolved.
> 7. Trachea and bronchi: No gross deviation of the visible tracheal air column. Tracheal caliber, carina, and main bronchi are not reliably assessed.
> 8. Esophagus: No visible gas distention or radiopaque foreign body along the expected course. The esophagus and adjacent soft-tissue interfaces are not separately resolved.
> 9. Heart: Cardiac margins are too indistinct to assess silhouette size, shape, position, or contact with the sternum and diaphragm.
> 10. Vessels: Great-vessel contours and pulmonary arterial and venous margins are not sufficiently resolved to assess caliber or distinguish arteries from veins.
> 11. Lungs: No discrete focal consolidation or mass is visible in the aerated portions. Graininess and superimposition limit assessment of lung volume, diffuse opacity, and bronchial markings.
> 12. Incidental findings and devices: No radiopaque device or definite incidental abnormality is visible in the included field.
> Impression: Technically limited single DV view. No definite focal pulmonary or gross pleural abnormality is visible. Cardiac size and pulmonary vascular caliber are indeterminate. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · DV · +**

> Feline thorax, single DV projection, no history. Findings are limited to this one view; anything not seen cannot be excluded. Image left is assumed to be patient right, which fits the gastric gas on the image right (patient left).
> 
> 1. Technical quality: Mild, non-diagnostic positional variation; the spine is near-midline with slight curvature. The thoracic inlet to the cranial abdomen is included. Exposure gives good bone detail, but the image is grainy with low soft-tissue contrast. The inspiratory phase cannot be judged reliably on one DV view, and the lungs look poorly inflated or poorly aerated. Interpretation is limited and uncertainty is moderate.
> 
> 2. Thoracic wall and soft tissues: Soft tissues are symmetric with no visible swelling, gas or mineralisation. No visible change; low uncertainty.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs, thoracic vertebrae, scapulae and humeri show no visible fracture or lysis. The sternum is superimposed on the spine and cannot be assessed on DV. No visible change elsewhere.
> 
> 4. Diaphragm, costophrenic angles and cranial abdomen: The diaphragmatic cupula and costophrenic angles are not clearly delineated and look partly effaced. There is a gas-filled stomach on the left caudally. Diaphragm not assessable; border effacement is abnormal. Moderate uncertainty.
> 
> 5. Pleural space: There is diffuse soft-tissue opacity across the thorax. Several thin curvilinear opaque lines cross the mid-to-caudal fields bilaterally, compatible with widened interlobar fissures. Lung margins appear separated from the thoracic wall in places, giving a suspected scalloped and retracted appearance. Interpretation: likely pleural effusion, moderate to marked. Moderate uncertainty: skin folds or summation could mimic fissure lines, and a lateral view is needed.
> 
> 6. Mediastinum: Midline position looks preserved, with no visible shift. Width and contours, including the cranial mediastinum between the scapulae, are obscured by superimposed fluid opacity. Lymph nodes are not assessable.
> 
> 7. Trachea and bronchi: The tracheal lumen is faintly visible over the spine and is midline. The carina and main bronchi cannot be resolved. Not assessable beyond its position.
> 
> 8. Esophagus: Not visualised, which is normal. No gas-dilated esophagus is seen. Limited assessment.
> 
> 9. Cardiac silhouette: The borders are effaced and no measurable outline is seen. Size, shape and position are not assessable. This effacement supports pleural fluid; an underlying cardiomegaly cannot be excluded.
> 
> 10. Great vessels and pulmonary vessels: The aorta, caudal vena cava and pulmonary arteries and veins are not distinguishable. Not assessable.
> 
> 11. Lungs: Aerated lung volume appears reduced, with generally increased opacity. Air bronchograms are not convincingly seen, and no discrete mass or nodule is identified. Concurrent pulmonary disease (pneumonia, oedema, neoplasia) or a mass is masked and cannot be excluded. High uncertainty.
> 
> 12. Incidental findings and devices: No devices. Moderate gastric gas is noted, of unclear significance.
> 
> Impression: Diffuse thoracic soft-tissue opacity with effacement of the cardiac and diaphragmatic borders, plus probable interlobar fissure lines and lung retraction. This is most consistent with moderate to marked bilateral pleural effusion. The heart, mediastinum and underlying lung cannot be assessed. Underexposure or summation is a less likely explanation.
> 
> Recommend:
> - Orthogonal lateral views, ideally both laterals.
> - Thoracic and point-of-care ultrasound.
> - Therapeutic and diagnostic thoracocentesis with fluid analysis.
> - Repeat radiographs after drainage, followed by echocardiography if indicated.

**GPT · Q3 · 3 · LL · -**

> 1. Technique (LL): Mild rotation (paired ribs not fully superimposed), modest lung inflation and grainy exposure; thorax and part of the cranial abdomen are included. Shoulder overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas on this lateral view.
> 3. Bones: No visible displaced fracture or destructive lesion in the ribs, sternum, vertebrae or included shoulder girdle; shoulder overlap limits detail.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contour is smooth, without obvious displacement or costophrenic blunting; the ventral angle is partly obscured by superimposition. No gross abnormality in the included cranial abdomen.
> 5. Pleural space: No visible widened fissures, retracted lung margins or pleural gas line; small volumes of fluid or gas cannot be excluded on this view.
> 6. Mediastinum: No discrete mass contour on the lateral view; transverse width and lateral position are not assessable. No enlarged nodes are identified, but individual nodes are not resolved.
> 7. Trachea and bronchi: Tracheal air column is continuous without obvious narrowing or displacement; carina and main bronchi are only partly resolved.
> 8. Esophagus: Not separately delineated; no visible gas distension or radiopaque foreign body along its expected course. The wall is not assessable.
> 9. Heart: Silhouette is mildly broad with appreciable sternal contact and a partly indistinct caudoventral margin; mild enlargement is possible, but low inflation and obliquity limit size and contour assessment.
> 10. Vessels: No gross enlargement of the visible great vessels or pulmonary vessels; individual pulmonary artery–vein pairs are not consistently separable.
> 11. Lungs: Modest inflation with mild diffuse bronchointerstitial opacity, accentuated centrally and ventrally; low inflation and dependent atelectasis may contribute. No discrete mass or lobar consolidation is visible.
> 12. Incidental findings and devices: No visible device or other definite incidental finding in the included field.
> 
> Impression: Mild nonspecific bronchointerstitial opacity on a modestly inflated LL view. Borderline cardiac prominence; true enlargement is uncertain. No overt pleural effusion or pneumothorax. Nonvisualization on this single projection does not exclude disease.

**Opus · Q3 · 3 · LL · +**

> Feline thorax, single right/left lateral (LL) projection; no history. Findings are based on this one image only.
> 
> 1. Technical: Diagnostic exposure; rotation is mildly uncertain because rib heads are only slightly offset. Inspiration appears fair. The field includes the thoracic inlet to the cranial abdomen. Assessment is limited by a single view.
> 2. Thoracic wall and soft tissues: No visible change. No subcutaneous emphysema or mass is evident.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible change. No fracture or lytic or productive lesion is evident. The scapulae and humerus are superimposed cranially, which limits assessment there.
> 4. Diaphragm and cranial abdomen: The ventral diaphragmatic outline is effaced by fluid opacity; the dorsal crura are partly seen. The costophrenic angles are not assessable on this view. The cranial abdomen shows liver and gas-containing bowel without visible change; serosal detail is fair.
> 5. Pleural space: Abnormal. There is widespread homogeneous soft-tissue/fluid opacity ventrally. The lung lobes are retracted dorsally with rounded, scalloped margins and are separated from the sternum and chest wall. Interlobar fissure lines are present. These findings are consistent with moderate to marked pleural effusion; confidence is high.
> 6. Mediastinum: Not assessable. The cranial ventral mediastinum is obscured by fluid opacity. A cranial mediastinal mass or lymphadenopathy, such as sternal or cranial mediastinal nodes, cannot be excluded and is suspected given the dorsal tracheal displacement.
> 7. Trachea: Abnormal course. The trachea is dorsally displaced and lies nearly parallel to and close to the spine. The lumen appears patent. The carina and main bronchi are poorly delineated. This may be due to the effusion and/or a cranial mediastinal mass; uncertainty is moderate.
> 8. Esophagus: Not visible and not assessable. There is no gas dilation.
> 9. Cardiac silhouette: Not assessable. It is completely effaced by pleural fluid, so size, shape and contact surfaces cannot be evaluated. Cardiomegaly is not excluded.
> 10. Great vessels and pulmonary vessels: The aorta and caudal vena cava are not clearly delineated. The dorsocaudal pulmonary vessels are only partly seen, and their size cannot be reliably assessed.
> 11. Lungs: Volume is reduced from passive compression and retraction. The aerated dorsocaudal lung shows a mild interstitial/bronchial opacity that is probably compressive, but uncertain. Ventral lung is not assessable. No focal nodule is visible in the aerated lung, but small lesions cannot be excluded.
> 12. Incidental findings and devices: No devices. No other incidental change is visible.
> 
> Impression: Moderate to marked bilateral pleural effusion with dorsal retraction of the lungs. The trachea is dorsally displaced, raising concern for a concurrent cranial mediastinal mass, for example lymphoma or thymoma, versus displacement from effusion alone. The cardiac silhouette and mediastinum cannot be assessed, so cardiac disease such as congestive heart failure or cardiomyopathy is not excluded. Recommend thoracocentesis with fluid analysis, then repeat orthogonal views (VD/DV and opposite lateral). Echocardiography and thoracic ultrasound or CT are also advised.

**GPT · Q3 · 3 · DV · -**

> 1. Technique — Single DV projection with mild rotation and marked image grain/poor soft-tissue contrast. Thoracic inlet through the caudal rib cage is included; the caudal diaphragmatic margins are poorly defined, so inspiratory phase is uncertain. Cranial abdominal coverage is limited.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; subtle soft-tissue changes are not assessable on this DV view.
> 3. Skeleton — No visible displaced fracture or gross malalignment of the included ribs, vertebrae, or shoulder girdle. The sternum is superimposed on the spine and not separately assessable.
> 4. Diaphragm and cranial abdomen — Diaphragmatic contour and costophrenic angles are poorly delineated. A small gas lucency is visible in the included cranial abdomen; no gross abnormality is evident in the limited field.
> 5. Pleural space — No definite lung-margin retraction, widened fissures, or peripheral pleural gas. Small effusion or pneumothorax cannot be excluded on this low-contrast view.
> 6. Mediastinum — The central silhouette shows no gross widening or shift, but its margins are indistinct. Individual lymph nodes are not resolved.
> 7. Trachea and bronchi — The visible tracheal air column is near midline without gross deviation. Its full lumen, carina, and main bronchi are not reliably resolved.
> 8. Esophagus — No visible gas or material outlines a dilated esophagus. The esophageal wall and adjacent soft tissues are not separately assessable.
> 9. Cardiac silhouette — Cardiac margins cannot be reliably separated from adjacent opacity; size, shape, exact position, and contact surfaces are indeterminate.
> 10. Vessels — Great-vessel contours and paired pulmonary arteries and veins are not sufficiently defined to assess caliber.
> 11. Lungs — Diffuse hazy opacity is most apparent centrally, with poor definition of bronchovascular markings. Technique may contribute; lung volume and airway pattern are indeterminate. No discrete focal lesion is resolved.
> 12. Incidental findings and devices — No radiopaque device or foreign body is visible; no additional incidental change is identified in the included field.
> Impression — Technically limited single DV view with nonspecific pulmonary haze and an indeterminate cardiac silhouette. No gross pleural abnormality is visible. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · DV · +**

> Feline thorax, single DV projection, no history; orthogonal views are lacking, so findings are provisional. 1. Technical: Positioning is near-symmetric with spinous processes largely over the vertebral bodies and minimal rotation. Inspiratory depth cannot be reliably judged because the diaphragm is not seen. Exposure is adequate for bone but the image is grainy (noisy). Field of view runs from the caudal cervical spine and shoulders to the cranial abdomen; the thoracic inlet is included. 2. Thoracic wall/soft tissues: No visible change; symmetric subcutaneous and muscle tissues. 3. Bones: No visible change in the ribs, thoracic vertebrae, scapulae or humeri. The sternum is not assessable (superimposed on the spine in DV). 4. Diaphragm/cranial abdomen: The diaphragmatic outline and costophrenic angles are effaced and not assessable. A gas-filled stomach is visible in the left cranial abdomen, which supports normal left-sided gastric position. 5. Pleural space: Visible abnormality. Diffuse soft-tissue opacity widens the space between the lung margins and the thoracic wall, worst caudally. Thin curvilinear lines in both caudal hemithoraces suggest fissure lines and rounded, retracted lung borders. This is most consistent with pleural effusion; moderate certainty on a single view. 6. Mediastinum: Width and contours are not assessable because they are obscured by fluid opacity. A cranial mediastinal mass or lymphadenopathy cannot be excluded. 7. Trachea: Not assessable; the lumen and carina are superimposed on the spine and not clearly seen. 8. Esophagus: Not visualized; no gas dilation seen, but it is not assessable. 9. Cardiac silhouette: Not assessable; borders are effaced by the surrounding opacity, so size, shape and position cannot be judged. 10. Great vessels/pulmonary vessels: Not assessable; they are obscured. 11. Lungs: Aerated lung volume appears reduced and retracted dorsally and medially. The underlying parenchyma is obscured by superimposed pleural opacity. A pulmonary pattern or focal lesion cannot be assessed or excluded. 12. Incidental/devices: None identified. IMPRESSION: Diffuse bilateral soft-tissue opacity effacing the cardiac silhouette and diaphragm, with probable fissure lines and lung retraction, most consistent with moderate-to-marked bilateral pleural effusion. Differentials for the fluid include cardiogenic effusion (e.g., cardiomyopathy), pyothorax, chylothorax and neoplastic effusion (e.g., mediastinal lymphoma). Heart, mediastinum and lung parenchyma are not assessable, and nonvisualization does not exclude disease. Recommend thoracic point-of-care ultrasound and therapeutic/diagnostic thoracocentesis with fluid analysis, followed by repeat orthogonal radiographs and echocardiography.

### Case-009

**GPT · Q1 · 1 · LL · -**

> Pleural space (LL): No visible lung lobe retraction, widened pleural fissures, or peripheral gas lucency. The pleural space is assessable overall, but small or localized collections cannot be excluded on this single view.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 1 · LL · ?**

> Pleural space (LL only): Dorsocaudal lung fields are aerated with pulmonary markings reaching the thoracic wall. The cardiac silhouette is not elevated from the sternum, and no free gas line is seen, so there is no visible pneumothorax. Moderate confidence, because a small pneumothorax can be missed on a single view. Cranioventral thorax: there is soft tissue opacity cranial and ventral to the heart, and the ventral cardiac margin is partly blurred. No definite interlobar fissure lines, scalloped lung margins or lung lobe retraction from the sternum are seen. This is unclear: it may be mediastinal fat or superimposed forelimb soft tissue, but a small-volume pleural effusion or cranial mediastinal or pleural mass cannot be excluded. Low to moderate confidence. Diaphragmatic and costophrenic region: the diaphragmatic contour is visible and the caudodorsal recess is aerated, with no visible fluid. Moderate confidence. Single projection: lateralization and small volumes cannot be assessed, and nonvisualization does not exclude pleural disease. Impression: No visible pneumothorax. Equivocal cranioventral soft tissue opacity with no definite signs of pleural effusion (no fissure lines or lobe retraction); a small effusion or cranial mediastinal or pleural lesion cannot be excluded. Recommend orthogonal views (VD/DV) and/or thoracic ultrasound.

**GPT · Q1 · 1 · VD · -**

> Pleural space: The lung margins extend to the chest wall and the costophrenic angles are sharp, with no visible fissure widening or lung retraction. No pleural abnormality is visible; small volumes of pleural fluid or air cannot be reliably assessed on this single VD view.
> Impression: No visible pleural effusion or pneumothorax; trace disease is not excluded.

**Opus · Q1 · 1 · VD · ?**

> Pleural space (caudal and mid thorax): Aerated lung appears to reach the lateral thoracic wall, and the costophrenic recesses look lucent and sharp. No visible fissure lines, retraction of lung borders, rounding of lung margins or free gas lateral to the lung edge. Interpretation: no visible pleural effusion or pneumothorax in this region. Uncertainty: moderate.
> Pleural space (cranial thorax): Superimposition of the scapulae, forelimb soft tissue and spine obscures this region. The cranial mediastinal and cardiac margins are poorly defined, which may reflect exposure or positioning. Interpretation: not reliably assessable. Uncertainty: high; small-volume cranial effusion or a mass effect cannot be excluded.
> General limitation: In VD recumbency, small fluid volumes pool dorsally along the spine and are poorly detected. A small pneumothorax is also hard to see on a single view. Nonvisualization does not exclude pleural disease.
> Impression: No visible pleural effusion or pneumothorax in the mid and caudal thorax. The cranial thorax cannot be assessed because of superimposition and indistinct margins. A single VD projection is insensitive for small effusions. Orthogonal views (lateral, ideally DV) and/or thoracic ultrasound are recommended if clinically indicated.

**GPT · Q1 · 2 · LL · -**

> Pleural space: No visible lung-lobe retraction, widened pleural fissures, or dependent fluid opacity. No visible pleural abnormality; trace air or fluid cannot be excluded on this single left lateral view.
> Impression: No visible pleural effusion or pneumothorax.

**Opus · Q1 · 2 · LL · -**

> Pleural space – effusion: No definite visible change. The caudoventral lung tip extends toward the sternodiaphragmatic angle, and no clear interlobar fissure lines, scalloping of ventral lung margins or rounded lung retraction are identified. The ventral thorax and cardiac borders are partly obscured by overlying soft tissue and forelimb superimposition, so a small-volume effusion cannot be excluded. Uncertainty: moderate.
> Pleural space – pneumothorax: No visible change. The cardiac silhouette appears to keep sternal contact, with no gas-only zone separating the lung margins from the thoracic wall or diaphragm. A small pneumothorax may not be visible on a single lateral view. Uncertainty: low to moderate.
> Pleural space – masses or thickening: No definite visible change. No discrete pleural-based soft tissue opacity or pleural fissure thickening is seen. The cranioventral thorax is only partially assessable because of soft tissue summation. Uncertainty: moderate.
> Limitations: Single lateral projection, no history and limb superimposition cranially. Nonvisualization does not exclude disease.
> Impression: No definite radiographic evidence of pleural effusion, pneumothorax or pleural mass on this single lateral view. Small-volume effusion or pneumothorax cannot be excluded. Orthogonal (DV/VD) and opposite lateral views, or thoracic ultrasound, are recommended if pleural disease is clinically suspected.

**GPT · Q1 · 2 · VD · -**

> Pleural space: No visible pleural abnormality on this VD view. The costophrenic angles are sharp, with no widened pleural fissures or lung margin retraction. Trace fluid or air cannot be reliably assessed on a single projection.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view; small volumes are not excluded.

**Opus · Q1 · 2 · VD · -**

> Pleural space, caudal and mid thorax: Aerated lung appears to reach the thoracic wall bilaterally, without visible soft-tissue opacity separating lung from ribs. Costophrenic angles look sharp, no interlobar fissure lines are seen, and the diaphragmatic outline is smooth. Interpretation: no visible change; no radiographic sign of pleural effusion, pneumothorax or pleural mass. Uncertainty: moderate, because a small effusion or minimal pneumothorax can be missed on a single VD view.
> Pleural space, cranial thorax: The cranial thorax is superimposed by the scapulae, forelimb musculature and spine, and has overall soft-tissue opacity. Interpretation: cannot be assessed; I cannot judge whether a small cranial effusion or mass is present. Uncertainty: high.
> Pleural space, cardiac and mediastinal borders: The cardiac silhouette is indistinct, mostly because the spine overlies it and the exposure is limited. No border effacement suggesting fluid is clearly identified. Interpretation: unclear. Uncertainty: moderate to high.
> Impression: No visible pleural abnormality in the assessable mid and caudal thorax. The cranial pleural space cannot be assessed. Nonvisualization does not exclude small-volume pleural fluid, gas or a mass. An orthogonal lateral view, or a horizontal-beam view or ultrasound if clinically indicated, would help clarify.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible abnormality on the single left lateral view: no widened pleural fissures, lung margin retraction, or peripheral pleural gas lucency. Small or localized collections are not reliably assessed on this view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 3 · LL · +**

> Feline thorax, single left/right lateral (LL) projection, no history. Assessment is limited to this one image.
> 
> Pleural space: Abnormal. A soft-tissue/fluid opacity fills the ventral thorax and effaces the ventral cardiac silhouette and the ventral diaphragmatic outline. Ventral lung lobe margins appear rounded and scalloped, retracted dorsally from the sternum, with possible interlobar fissure lines. The dorsocaudal lung remains aerated. Interpretation: most consistent with mild to moderate pleural effusion. Uncertainty: moderate. A cranial mediastinal mass or cardiomegaly could add to the ventral opacity and cannot be excluded on one view.
> 
> Pneumothorax: No visible evidence. The cardiac silhouette does not appear separated from the sternum by gas, and no free gas or lung edges are seen outside lung tissue. A small pneumothorax cannot be excluded on a single lateral view.
> 
> Cardiac silhouette: Not assessable. Its borders are obscured by the ventral opacity, so size and shape cannot be judged.
> 
> Mediastinum: Unclear. The trachea appears somewhat dorsally positioned, which may reflect fluid or a mass effect. Cranial mediastinal width cannot be judged on this view.
> 
> Visible lung: No definite change in the aerated dorsocaudal lung fields. The ventral lung is not assessable because of superimposed opacity.
> 
> Impression: Findings suggest pleural effusion, with moderate confidence. Cardiac size and the cranial mediastinum cannot be assessed. Recommend orthogonal views (DV or VD, ideally both laterals) and thoracic ultrasound. If effusion is confirmed, thoracocentesis is indicated for diagnosis and therapy, with repeat radiographs afterwards to evaluate the heart, mediastinum and lungs.

**GPT · Q1 · 3 · VD · -**

> Pleural space: No visible abnormality; the costophrenic angles are sharp, with no widened pleural fissures, lung margin retraction, or peripheral gas lucency. Trace fluid or gas cannot be reliably assessed on this single VD view.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 3 · VD · ?**

> Pleural space – caudal/lateral: lung margins appear to contact the thoracic wall and diaphragm; costophrenic angles look sharp, no interlobar fissure lines, no rounding or retraction of lung lobes, no peripheral gas lucency lacking vascular markings. Interpretation: no visible change. Uncertainty: moderate; small-volume effusion or small pneumothorax may not be visible on a single VD view. Pleural space – cranial thorax: homogeneous soft-tissue opacity, superimposed scapulae and forelimb soft tissues; cardiac and cranial mediastinal margins indistinct. Interpretation: unclear / only partially assessable. Mild cranial pleural fluid, mediastinal fat or a mass cannot be distinguished or excluded. Pleural space – pleural thickening or masses: none clearly identified. Interpretation: no visible change. Uncertainty: moderate, limited by single projection. Impression: no definite radiographic evidence of pleural effusion, pneumothorax or pleural mass on this VD view. The cranial thorax is only partially assessable, and a small volume of pleural fluid or gas cannot be excluded. Nonvisualization does not exclude disease. Orthogonal lateral views are recommended; thoracic ultrasound is recommended if clinically indicated.

**GPT · Q3 · 1 · LL · -**

> 1. Technique: Single left lateral projection (LL); mild rotation with incomplete rib superimposition, adequate inspiration and exposure, and coverage from the thoracic inlet through the cranial abdomen. Shoulder overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues: Smooth visible contours without focal swelling or subcutaneous gas; the cranial wall is partly obscured by the forelimbs.
> 3. Bones: No visible fracture, malalignment, or destructive lesion in the ribs, sternum, vertebrae, or included shoulder girdle; superimposition limits fine detail.
> 4. Diaphragm and cranial abdomen: Smooth diaphragmatic contour and sharp visible costophrenic recesses; a small gastric gas pocket is present without gross abnormality in the included cranial abdomen. The remainder of the abdomen is not assessed.
> 5. Pleura: No visible fissure lines, lung-margin retraction, or separation from the chest wall to suggest effusion or pneumothorax; small volumes may be occult on LL.
> 6. Mediastinum: No focal mediastinal bulge or gross widening on LL; transverse width and lateral displacement are not assessable. Lymph nodes are not individually resolved.
> 7. Trachea and main bronchi: The tracheal air column is patent without obvious narrowing or displacement; the carina and proximal main bronchi are partly seen, with no gross distortion.
> 8. Esophagus: Not separately visible; no gas or soft-tissue distension along its expected course. The nondistended esophagus is not assessable.
> 9. Heart: Cardiac silhouette is within expected size and shape on LL, with no obvious displacement or excessive sternal contact; transverse contours are not assessable.
> 10. Vessels: Visible aortic and pulmonary vascular contours are not overtly enlarged; individual pulmonary arteries and veins are incompletely separated on LL.
> 11. Lungs: Adequate aeration with mild central bronchovascular markings; no convincing bronchial pattern, focal consolidation, or discrete nodule. Superimposition limits detection of subtle or small lesions.
> 12. Incidental findings and devices: No visible device, radiopaque foreign body, or other definite incidental finding on this view.
> Impression: No convincing thoracic abnormality on this single LL projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · LL · -**

> Feline thorax, single left/right lateral (LL) projection; no history; no orthogonal view.
> 
> 1. Technical: Mild to moderate inspiration and acceptable exposure. There is no marked rotation; rib heads are roughly superimposed. Thoracic inlet to cranial abdomen is included. Forelimbs are not fully drawn cranially and overlap the cranial thorax. A single view limits lateralisation and mass assessment, with moderate uncertainty overall.
> 2. Thoracic wall and soft tissues: Ample subcutaneous and intra-abdominal fat. No visible swelling, gas or mineralisation. No visible change.
> 3. Bones: Sternebrae, ribs and included shoulder girdle show no visible change. There is mild thoracolumbar kyphotic curvature. Possible mild ventral spondylosis in the mid–caudal thoracic spine is uncertain and of low clinical significance. Subtle lesions are not excluded.
> 4. Diaphragm and cranial abdomen: Diaphragmatic outline is smooth and continuous. Gas-distended stomach and liver are within the costal arch. Abdominal serosal detail is good. Costophrenic angles cannot be assessed on a lateral view. No visible change.
> 5. Pleural space: No convincing fissure lines, retracted or scalloped lung margins, or pneumothorax. Small-volume effusion is not excluded on a single lateral view.
> 6. Mediastinum: The cranioventral thorax (thoracic inlet to about rib 4, ventral to the trachea) is homogeneous soft tissue opacity with poor aeration. This may be superimposed forelimb musculature and mediastinal fat, but a cranial mediastinal mass (e.g., lymphoma or thymoma) cannot be excluded. Uncertainty is high; a VD/DV view is needed. Sternal and tracheobronchial nodes are not distinctly seen, which does not exclude enlargement.
> 7. Trachea: Air-filled with uniform lumen. Course is roughly parallel to the spine, which is within normal for a cat, with no definite dorsal displacement. Carina is near the 6th intercostal space. Main bronchi are not clearly evaluated. No visible change.
> 8. Esophagus: Not visualised; no gas or dilation seen. Nonvisualisation does not exclude disease.
> 9. Cardiac silhouette: Normal to borderline size, spanning about 2.5–3 intercostal spaces, with mild sternal contact. Shape is within normal for a cat. Chamber enlargement cannot be excluded without a VD/DV view and echocardiography.
> 10. Vessels: Caudal vena cava and aorta are visible with smooth margins. Cranial lobar vessels are partly obscured. Caudal pulmonary vessels appear proportionate. Limited assessment; no clear change.
> 11. Lungs: Adequate volume. The caudodorsal lung field is well aerated with a mild diffuse bronchointerstitial pattern, which may be normal or reflect mild feline lower airway disease; uncertain. No definite alveolar pattern, nodule or mass. Cranioventral lung is partly obscured (see item 6), so it is only partly assessable.
> 12. Incidental findings and devices: No devices or foreign material.
> 
> Impression: No definite thoracic abnormality is confirmed on this single lateral view. Possible increased cranioventral soft tissue opacity may represent superimposition or mediastinal fat; a cranial mediastinal mass cannot be excluded. Possible mild bronchointerstitial pattern is of uncertain significance. Recommend orthogonal VD/DV and opposite lateral views, plus ultrasound if a mediastinal mass is suspected.

**GPT · Q3 · 1 · VD · -**

> 1. Technique — Single VD projection includes the entire thorax and part of the cranial abdomen. Minimal rotation and satisfactory exposure; inflation is adequate caudally. Shoulder and sternal superimposition limit cranial and central detail.
> 2. Thoracic wall and soft tissues — Symmetric soft-tissue contours without visible focal swelling or subcutaneous gas on VD.
> 3. Skeleton — No visible displaced fracture or focal destructive lesion in the ribs, thoracic vertebrae or included shoulder girdle; the sternum is largely superimposed on the spine and not separately assessable.
> 4. Diaphragm and cranial abdomen — Smooth visible diaphragmatic contour and sharp costophrenic angles; no visible diaphragmatic defect. Only part of the cranial abdomen is included.
> 5. Pleural space — Lung margins reach the chest wall without visible retraction, fissure widening or costophrenic blunting; no visible pneumothorax or pleural effusion.
> 6. Mediastinum — No gross widening, shift or focal contour bulge on VD; individual lymph nodes are not resolved.
> 7. Trachea and major bronchi — Visible tracheal air column is near midline without gross narrowing; the carina and main bronchi are not well delineated through superimposition.
> 8. Esophagus and adjacent structures — Esophagus is not separately visible; no visible gas or soft-tissue distension along its expected course.
> 9. Cardiac silhouette — Elongated, near-midline silhouette occupies much of the narrow thoracic width, without a definite focal bulge. Overall size is equivocal; sternal contact and chamber contours are not reliably assessed on VD alone.
> 10. Vessels — No obvious enlargement of the discernible pulmonary vessels; individual arterial and venous calibers and great-vessel contours are incompletely assessed.
> 11. Lungs — Caudal fields are well aerated. Mild central opacity overlaps hilar and skeletal structures; no definite bronchial thickening, focal consolidation or nodule is visible. Cranial lung detail is limited by shoulder overlap.
> 12. Incidental findings and devices — A few punctate mineral-opacity foci project over the right cranial abdomen and cannot be localized on VD; no indwelling device is visible.
> 
> Impression: No definite focal pulmonary or pleural abnormality on this single VD view. Cardiac size is equivocal. Nonvisualization does not exclude disease.

**Opus · Q3 · 1 · VD · -**

> Feline thorax, single VD projection, no history. Assessment is limited by the lack of an orthogonal view; absence of findings does not exclude disease.
> 
> 1. Technical quality: Forelimbs are extended cranially. The field covers the caudal cervical region to the cranial abdomen, so all thoracic margins are included. The spine and sternum appear largely superimposed, so rotation is mild at most. Inspiration appears adequate, with the diaphragm caudal and lungs well aerated. Exposure is diagnostic but slightly dark peripherally. Linear vertical lines at the lateral margins are likely positioning or table artefacts. Uncertainty is low.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and axillary soft tissues are symmetric, and no mass, gas or mineralization is seen. No visible change. Uncertainty is low.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs are symmetric with no fracture, lysis or proliferation seen. Vertebrae and both scapulohumeral regions appear unremarkable on this projection. The sternum is superimposed on the spine and is not assessable. Subtle lesions cannot be excluded without a lateral view.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and dome-shaped. Costophrenic angles are sharp. The cranial abdomen shows homogeneous liver and soft tissue opacity. A few tiny mineral foci are present in the right cranial abdomen, likely gastrointestinal content or incidental findings; significance is uncertain. Otherwise no visible change.
> 
> 5. Pleural space: Lung margins contact the thoracic wall. No pleural fissure lines, retraction or pleural gas are seen. No visible change, although small effusion cannot be excluded on a single VD. Uncertainty is moderate.
> 
> 6. Mediastinum: The cranial mediastinum is narrow, midline and largely superimposed on the spine. No widening or mass is evident. Lymph nodes (sternal, tracheobronchial) are not assessable on VD. Uncertainty is moderate.
> 
> 7. Trachea: The cervical and cranial thoracic trachea is midline and partly superimposed on the spine. The lumen appears patent where seen. The carina and main bronchi are not clearly assessable.
> 
> 8. Esophagus: Not visualized, which is normal. No gas or dilation is seen. Disease is not excluded; limited assessment.
> 
> 9. Cardiac silhouette: Margins are poorly defined. The silhouette appears narrow and centred over the spine, with no cardiomegaly or abnormal contour seen. Size cannot be reliably assessed; it may be normal, influenced by positioning, or small (for example, hypovolaemia). Uncertainty is high; a lateral view is needed.
> 
> 10. Great vessels and pulmonary vessels: Peripheral pulmonary vessels are faintly visible and not enlarged. The aorta and caudal vena cava are not clearly assessable. Uncertainty is moderate.
> 
> 11. Lungs: Volume is adequate and lungs are symmetrically lucent. No alveolar, interstitial or bronchial pattern and no focal nodule or mass are identified. No visible change, but small lesions or lesions superimposed on the spine or heart cannot be excluded.
> 
> 12. Incidental findings and devices: No medical devices are present. Marginal linear artefacts and a few small cranial abdominal mineral foci are noted.
> 
> Impression: No definite thoracic abnormality on a single VD view. The cardiac silhouette is indistinct and possibly small, of uncertain significance. Mediastinal lymph nodes, sternum, esophagus and carina are not adequately assessable. Recommend right and left lateral views for complete evaluation.

**GPT · Q3 · 2 · LL · -**

> 1. Technique — Single left lateral view. Mild rotation (incomplete rib superimposition); lung inflation and exposure are adequate. Entire thorax and part of the cranial abdomen are included; shoulder overlap limits the thoracic inlet.
> 2. Thoracic wall and soft tissues — Smooth visible contours without focal swelling or subcutaneous gas; the cranial wall is partly obscured by the forelimbs.
> 3. Osseous structures — No visible displaced fracture, malalignment, or focal bone destruction in the ribs, sternum, vertebrae, or included shoulder girdle; superimposition limits fine detail.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp visible costophrenic recesses; small gastric gas pocket caudal to the diaphragm. The abdomen is only partly included.
> 5. Pleural space — No visible fissure lines, lung-margin retraction, or pleural soft-tissue opacity to suggest pneumothorax or effusion; small volumes may be occult.
> 6. Mediastinum and lymph nodes — No gross widening, contour bulge, or displacement on the lateral view. Transverse width and lateral position cannot be assessed; individual nodes are not delineated.
> 7. Trachea and bronchi — Tracheal air column is smooth and patent without focal narrowing or displacement. The carina and proximal main bronchi are partly seen; no gross abnormality is visible in those segments.
> 8. Esophagus — Not separately delineated. No visible gas or fluid distension or adjacent mass effect; the esophageal wall and lumen cannot otherwise be assessed.
> 9. Cardiac silhouette — Smooth, ovoid, and normally positioned on this view, without gross enlargement or excessive sternal contact; separated from the diaphragm by aerated lung. Transverse size is not assessable.
> 10. Great and pulmonary vessels — Visible aortic contour is not enlarged, and visible pulmonary vessels taper without obvious arterial or venous distension; not all vessels can be individually traced.
> 11. Lungs — Adequately aerated, with no convincing bronchial thickening, focal consolidation, or discrete nodule. Superimposition limits assessment of subtle or small lesions.
> 12. Incidental findings and devices — No visible device, radiopaque foreign body, or other incidental abnormality in the included field.
> Impression — No convincing thoracic abnormality on this single left lateral view. Structures not visualized and subtle lesions obscured by superimposition cannot be cleared of disease.

**Opus · Q3 · 2 · LL · ?**

> Feline thorax, single right/left lateral (LL) projection; no history. Assessment is limited by the single view, and non-visualization does not exclude disease.
> 
> 1. Technical quality: Exposure and contrast are adequate. Rotation is mild at most. Inspiration is moderate. The forelimbs are not fully extended, so the humerus and scapula overlap the cranial thorax and thoracic inlet. The field includes C-spine to cranial abdomen. Cranioventral thorax is partly limited by limb superimposition.
> 2. Thoracic wall and soft tissues: No visible change. No swelling, gas or mineral is seen. Contralateral wall is not separately assessable on a single lateral.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture or lytic or proliferative lesion. Sternebrae and the included scapulohumeral joint show no visible change. Mild curvature of the thoracolumbar spine is likely positional. Subtle lesions are not excluded.
> 4. Diaphragm, costophrenic angles and cranial abdomen: The diaphragmatic outline is smooth and continuous with no visible change. Gastric gas is present in the fundus. The liver is not clearly enlarged. Colon contains feces. Costophrenic angles are not assessable on lateral.
> 5. Pleural space: No definite fissure lines, lung retraction or free gas. The ventral margin of the cardiac silhouette and the sternum are poorly separated. Mild pleural fluid is unclear and is not excluded on this view.
> 6. Mediastinum: The cranial mediastinum is partly obscured by forelimb superimposition and is not fully assessable. No definite mass is seen. Width cannot be assessed without an orthogonal view. Sternal and tracheobronchial lymph nodes are not visibly enlarged, with low confidence.
> 7. Trachea, carina and main bronchi: The lumen is gas-filled and of normal diameter. The intrathoracic trachea is dorsally displaced and runs nearly parallel to the spine, with the carina elevated. This is abnormal and suggests cardiac or mediastinal enlargement. Moderate confidence.
> 8. Esophagus: Not visualized. No gas-dilated esophagus is seen. Disease is not excluded.
> 9. Cardiac silhouette: Visible abnormality. The silhouette appears enlarged and rounded, with increased sternal contact and a broad craniocaudal dimension. Margins are partly ill-defined. Interpretation is cardiomegaly, for example cardiomyopathy, versus pericardial effusion or mass effect. Moderate uncertainty; shape requires a DV/VD view.
> 10. Great vessels and pulmonary vessels: The caudal vena cava and aorta are partly visible with no obvious change. Lobar pulmonary arteries and veins are not reliably assessable. Venous congestion is unclear.
> 11. Lungs: Volume is adequate. Dorsocaudal lung shows a mild, nonspecific interstitial/bronchial pattern of uncertain significance. No definite alveolar pattern, cardiogenic edema or focal nodule is seen. Cranioventral lung is partly obscured. Small lesions are not excluded.
> 12. Incidental findings and devices: No devices or foreign material seen.
> 
> IMPRESSION: Enlarged, rounded cardiac silhouette with dorsal tracheal displacement, most consistent with cardiomegaly (feline cardiomyopathy most likely) versus pericardial effusion or mediastinal mass. No definite pulmonary edema. Pleural effusion is unclear and not excluded. Cranial mediastinum is partly not assessable. Recommend a DV/VD view, a repeated lateral with forelimbs drawn cranially, and echocardiography.

**GPT · Q3 · 2 · VD · -**

> 1. Technical quality — Single VD view with minimal rotation and acceptable exposure. The thoracic inlet through both costophrenic angles is included. Lung expansion appears adequate; the scapulae overlap the cranial thorax.
> 2. Thoracic wall and soft tissues — Symmetric contours without visible focal swelling or subcutaneous gas on VD.
> 3. Bones — No visible displaced fracture or focal destructive lesion in the ribs, vertebrae or included shoulder girdle; the sternum is largely superimposed on the spine and not independently assessable.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp costophrenic angles; no visible diaphragmatic disruption. Only a portion of the cranial abdomen is included.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction, widened fissures or pleural fluid; no visible pneumothorax or effusion.
> 6. Mediastinum — No visible widening, shift or focal contour bulge on VD. Individual lymph nodes are not resolved; enlargement cannot be excluded.
> 7. Trachea and bronchi — Visible tracheal air column is near midline without gross narrowing. The carina and main bronchi are not sharply resolved.
> 8. Esophagus — No visible gas or material outlining a dilated esophagus; the esophageal wall and adjacent soft tissues are not separately assessable.
> 9. Cardiac silhouette — Elongate and near midline, without definite enlargement or focal contour bulge on VD; sternal contact and dorsoventral dimensions cannot be assessed.
> 10. Vessels — No gross enlargement of visible pulmonary vessels; superimposition limits artery-to-vein comparison and assessment of individual great vessels.
> 11. Lungs — Adequate volume with mild central bronchointerstitial prominence, partly attributable to superimposition; no discrete nodule or focal alveolar consolidation visible on VD.
> 12. Incidental findings and devices — A few punctate mineral-opacity foci project over the cranial abdomen and cannot be localized on this view. No internal device is visible.
> 
> Impression: Mild nonspecific central bronchointerstitial prominence on a single VD view. No definite focal pulmonary, pleural or cardiac abnormality is visible. Nonvisualization on this projection does not exclude disease.

**Opus · Q3 · 2 · VD · -**

> Feline thorax, single VD projection; no history. Findings limited by one view; nonvisualization does not exclude disease.
> 1. Technical: The spine appears roughly centred, with possible mild rotation since the sternum is not separately identified. Inspiration appears adequate to deep, with the diaphragm well caudal and the lungs expanded. Exposure is adequate for bone but somewhat dark (penetrated) for lung, limiting assessment of fine interstitial and vascular detail. The field includes the caudal cervical region to the cranial abdomen and both costophrenic angles. Scapulae and limb musculature superimpose the cranial thorax, so that region cannot be fully assessed. Left marker (S) is present.
> 2. Thoracic wall and soft tissues: Wall thickness is symmetric, with moderate subcutaneous fat. No visible change, such as masses or gas. Low uncertainty.
> 3. Bones: Ribs, visible vertebrae, scapulae, humeri and elbows show no visible change. The sternum and the cranial ribs under the scapulae are not fully assessable. No fracture or lysis seen; subtle lesions are not excluded on one view.
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and continuous, with sharp costophrenic angles. A few pinpoint mineral foci in the right cranial abdomen are likely ingesta or incidental; their exact location is uncertain on a single view. Liver and stomach are not fully assessable. Moderate uncertainty.
> 5. Pleural space: No visible change, with no fissure lines, lung retraction or pleural fluid or gas evident. Small effusion cannot be excluded on VD alone. The cranial pleural space is not assessable because of superimposition.
> 6. Mediastinum: The caudal mediastinum is narrow and midline. The cranial mediastinum is obscured by the spine, scapulae and musculature, so its width and the sternal and tracheobronchial lymph nodes are not assessable. Moderate uncertainty.
> 7. Trachea: The cervical trachea appears midline. The intrathoracic trachea, carina and main bronchi are superimposed on the spine and are not assessable.
> 8. Esophagus: Not visualized, with no gas-distended esophagus evident. This is not assessable for subtle disease.
> 9. Cardiac silhouette: Largely superimposed on the spine, it appears small or narrow relative to the thoracic width. This may reflect deep inspiration or projection, but microcardia (e.g., hypovolaemia or dehydration) cannot be excluded. Shape, contact surfaces and size are unclear without a lateral view. High uncertainty.
> 10. Vessels: The aorta and caudal vena cava are not clearly delineated. Pulmonary arteries and veins appear thin where visible but are poorly assessable due to exposure and superimposition. If truly small, they could support hypovolaemia. High uncertainty.
> 11. Lungs: Volume appears normal to increased, with diffusely lucent fields. No visible change on this view: no alveolar pattern, consolidation or focal nodule or mass is seen. A bronchial or fine interstitial pattern is not assessable because of exposure and superimposition. Hyperinflation (deep inspiration versus feline lower airway disease) is possible but unconfirmed. Moderate to high uncertainty.
> 12. Incidentals and devices: No devices are seen. Linear external artefacts, likely positioning aids or cables, lie along the lateral image margins. Pinpoint mineral foci are present in the cranial abdomen, as noted in item 4.
> Impression: No overt thoracic abnormality is identified on this single VD view. The cardiac silhouette and pulmonary vessels appear small and the lungs appear well inflated or lucent. Differentials include deep inspiration or normal variant, hypovolaemia (microcardia) and hyperinflation from lower airway disease; all are uncertain. The cranial thorax, mediastinum, trachea and the lungs for subtle patterns are largely not assessable. Recommend orthogonal right and left lateral views with appropriate lung exposure, plus clinical correlation including hydration status and respiratory signs.

**GPT · Q3 · 3 · LL · -**

> 1. Technical quality — Single left lateral view (LL), mildly oblique with incomplete rib superimposition. Inspiration is modest and exposure is diagnostic. The entire thorax is included, but the forelimbs obscure part of the cranial thorax.
> 2. Thoracic wall and soft tissues — Smooth body-wall contours without visible focal swelling or subcutaneous gas; the cranial wall is partly obscured by the shoulders.
> 3. Ribs, sternum, vertebrae and shoulder girdle — No visible fracture, malalignment or focal bone destruction; superimposition limits assessment of individual ribs and shoulders.
> 4. Diaphragm, costophrenic angles and cranial abdomen — Smooth diaphragmatic contour and sharp visible costophrenic recesses. A small gas pocket lies caudal to the diaphragm, likely in the stomach. No gross cranial abdominal abnormality is visible in the included field.
> 5. Pleural space — Lung margins are not visibly retracted, and no widened fissures or pleural fluid lines are seen. No visible pneumothorax or effusion; small volumes may be occult on this view.
> 6. Mediastinum — No visible focal contour bulge or gas. Width and transverse position are not reliably assessed on LL; lymph nodes are not separately delineated.
> 7. Trachea and bronchi — The visible trachea has a smooth course and uniform air column. The carina is partly seen; the main bronchi are not fully resolved through hilar superimposition.
> 8. Esophagus — Not separately delineated. No visible gas or fluid distension, radiopaque foreign body or adjacent mass effect; the nondistended lumen and wall cannot be assessed.
> 9. Cardiac silhouette — Smooth, ovoid and normally positioned on LL, with no visible enlargement, focal bulge or excessive sternal contact. Transverse size and individual chambers are not reliably assessed.
> 10. Great vessels and pulmonary vessels — No gross enlargement of the visible aorta, caudal vena cava or pulmonary vessels; artery–vein comparisons are limited by overlap.
> 11. Lungs — Modest inflation with mildly increased cranial opacity where the shoulders overlap. Elsewhere, the lungs are aerated without a convincing abnormal airway pattern, focal consolidation, nodule or mass. Small or obscured lesions cannot be excluded.
> 12. Incidental findings and devices — No visible incidental lesion or device in the included field.
> Impression — No definite cardiopulmonary abnormality on this single left lateral view. Modest inspiration and shoulder overlap limit assessment, particularly of the cranial lungs. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · ?**

> 1. Technical quality: Single right or left lateral view; side not determinable. Rotation is minimal, with rib heads nearly superimposed. Inspiration is adequate, with a large caudodorsal lung field. Exposure is adequate. The field of view includes the cervical spine, thoracic inlet, entire thorax and cranial abdomen. Orthogonal views are lacking, which limits localisation (moderate limitation).
> 2. Thoracic wall and soft tissues: No visible change. No swelling, gas or mineralisation is seen. Low uncertainty.
> 3. Ribs, sternum, vertebrae and shoulder girdle: No fracture or lysis is evident. There is possible mild ventral spondylosis and irregular contour of the mid-thoracic vertebrae, likely degenerative but equivocal. Sternebrae, scapula and humerus show no visible change. Moderate uncertainty for the spine.
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and continuous, with no visible change. Gastric gas, colonic faeces and falciform fat are unremarkable. Costophrenic angles cannot be assessed on a single lateral view.
> 5. Pleural space: There is no definite pleural fissure line or retraction of the caudodorsal lung. A small volume of effusion ventrally, masked by the cranioventral opacity, cannot be excluded. Unclear.
> 6. Mediastinum: Abnormal. A large homogeneous soft tissue opacity fills the cranioventral thorax from the inlet to about the 4th–5th rib. It effaces the cranial cardiac border and has a rounded caudal margin, with an aerated lung strip between it and the heart. Interpretation: cranial mediastinal mass, e.g. lymphoma or thymoma; ectopic or thymic cyst or fluid are less likely. Sternal and tracheobronchial lymph nodes are obscured and not assessable. Moderate-to-high confidence that a mass is present; the cause cannot be determined.
> 7. Trachea: The trachea is dorsally displaced and runs nearly parallel to or approaching the thoracic spine cranial to the heart, consistent with a mass effect. The lumen appears preserved, with no visible narrowing. The carina and main bronchi are poorly defined and partially assessable. Moderate uncertainty.
> 8. Oesophagus: No gas or dilation is visible; this is not fully assessable owing to the mass effect. Nonvisualisation does not exclude disease.
> 9. Cardiac silhouette: The silhouette appears caudally displaced to about the 5th–7th ribs. Its size and shape cannot be reliably assessed because the cranial border is effaced by the mass. Sternal contact is increased caudally. Not assessable for size.
> 10. Great vessels and pulmonary vessels: The aorta and cranial vena cava are obscured by the mass and not assessable. The caudal vena cava and the visible caudal lobar vessels show no visible change. Moderate uncertainty.
> 11. Lungs: Cranial lung lobes are displaced and compressed, with reduced visible volume. The caudodorsal lung shows normal lucency with a possible mild bronchial or interstitial pattern, which is equivocal. No focal nodule is seen in the visible lung. Lung overlapped by the mass cannot be assessed, so metastases or consolidation are not excluded.
> 12. Incidental findings and devices: No devices are seen. Possible mild spondylosis, as noted in region 3.
> 
> Impression: There is a large cranial mediastinal soft tissue mass. It causes dorsal tracheal displacement, caudal cardiac displacement and compression of the cranial lungs. Primary differentials are mediastinal lymphoma and thymoma; a mediastinal cyst or concurrent pleural effusion are less likely or cannot be excluded. Cardiac size and the lymph nodes cannot be assessed. Recommend orthogonal (DV/VD) and opposite lateral views, thoracic ultrasound with FNA, and consideration of CT.

**GPT · Q3 · 3 · VD · -**

> 1. Technique — Single VD projection with minimal rotation, adequate inspiration and exposure, and coverage from the thoracic inlet through the diaphragm; scapular overlap limits assessment of the cranial lungs.
> 2. Thoracic wall and soft tissues — Symmetric on VD, with no visible focal swelling or subcutaneous gas.
> 3. Osseous structures — No visible displaced fracture or focal bone lesion in the ribs, vertebrae or included shoulder girdle; the sternum is superimposed on the spine and not separately assessable on VD.
> 4. Diaphragm and cranial abdomen — Smooth diaphragmatic contour and sharp costophrenic angles on VD; no gross abnormality in the included cranial abdomen, which is only partially imaged.
> 5. Pleural space — Lungs extend to the chest wall without visible retraction, widened fissures or pleural opacity on VD; no visible pneumothorax or effusion.
> 6. Mediastinum — Midline without focal widening or contour bulge on VD; lymph nodes are not separately visualized and cannot be assessed directly.
> 7. Trachea and main bronchi — Visible tracheal air column is near midline without obvious focal narrowing; the carina and main bronchi are incompletely defined on VD.
> 8. Esophagus — Not separately visualized on VD; no visible gas or ingesta distention or adjacent mass effect. The esophageal wall is not assessable.
> 9. Cardiac silhouette — Smooth and mildly left of midline, without convincing enlargement or focal contour bulging on VD; sternal contact is not assessable on this projection.
> 10. Vessels — Visible pulmonary vessels taper peripherally without obvious enlargement; superimposition limits assessment of the great vessels and individual artery–vein pairs on VD.
> 11. Lungs — Adequate volume and broadly symmetric aeration on VD, with no convincing bronchial thickening, focal consolidation or discrete nodule; small or superimposed lesions may be obscured.
> 12. Incidental findings and devices — No visible intrathoracic device or other incidental thoracic finding on VD.
> Impression — No convincing cardiopulmonary abnormality on this single VD projection. Nonvisualization does not exclude disease.

**Opus · Q3 · 3 · VD · -**

> Feline thorax, single VD projection, no history. Findings are limited by having only one view.
> 1. Technical: Forelimbs are extended cranially and the field covers the caudal cervical region to the cranial abdomen, with all lung margins included. Scapulae and ribs look roughly symmetric, so there is no marked rotation, though slight obliquity cannot be excluded. Inspiration appears adequate to good, with the diaphragm well caudal. Contrast is low and the image is somewhat flat, which reduces visibility of cardiac and vascular margins. Limited quality.
> 2. Thoracic wall and soft tissues: Wall contour is symmetric with no visible soft tissue swelling, gas or mineral. No visible change.
> 3. Ribs, sternum, vertebrae, shoulder girdle: Ribs are intact and evenly spaced. Scapulae, shoulders, humeri and elbows show no visible change. Vertebrae show no visible gross change, but superimposition limits assessment. The sternum is superimposed on the spine and is not assessable.
> 4. Diaphragm and cranial abdomen: Diaphragmatic outline is smooth and continuous and costophrenic angles are sharp. No visible change. A few tiny mineral foci are seen in the right cranial abdomen, likely ingesta or GI content; the organ of origin is unclear and of uncertain significance.
> 5. Pleural space: Lung margins reach the thoracic wall and costophrenic angles, with no visible fissure lines, retraction or free gas. No visible change. Small-volume effusion or pneumothorax cannot be fully excluded on a single VD view.
> 6. Mediastinum: The mediastinum appears narrow and midline with no visible widening or mass. Lymph nodes are not individually visible. A cranial mediastinal mass is not excluded because of overlap with the spine and low contrast.
> 7. Trachea: The cervical trachea is midline, but the intrathoracic trachea, carina and main bronchi are largely superimposed on the spine and are not assessable.
> 8. Esophagus: Not visualized, with no visible gas or dilatation. Not assessable; nonvisualization is normal but does not exclude disease.
> 9. Cardiac silhouette: The silhouette is poorly delineated over the spine, without clear rounding or apparent enlargement, and remains midline. Size and shape are unclear. Mild enlargement or a small heart cannot be confirmed or excluded.
> 10. Great vessels and pulmonary vessels: Aorta, caudal vena cava and pulmonary arteries and veins are poorly seen. Not assessable, so vessel size cannot be graded.
> 11. Lungs: Volume is adequate and opacity appears uniform and lucent bilaterally. There is no visible alveolar pattern, focal nodule, mass or obvious bronchial pattern. No visible change. Subtle interstitial or bronchial change, or small nodules, cannot be excluded because of low contrast and a single projection.
> 12. Incidental findings and devices: Only the side marker is present, with no devices. The tiny abdominal mineral foci are noted in item 4.
> Impression: No definite thoracic abnormality on this single VD view. The heart, great and pulmonary vessels, intrathoracic trachea, esophagus and sternum cannot be adequately assessed. Tiny mineral foci in the right cranial abdomen are of unclear significance, probably GI content. Orthogonal lateral views and better contrast are recommended before excluding cardiac, mediastinal, pleural or subtle pulmonary disease.

### Case-010

**GPT · Q1 · 1 · LL · ?**

> Pleural space (LL): Ventral soft-tissue opacity partly obscures the cardiac margin; a small effusion is possible but cannot be distinguished from superimposed soft tissues on this view. No definite widened pleural fissures, lung-margin retraction, or free pleural gas are visible.
> Impression: Equivocal for small pleural effusion. No visible pneumothorax; a small volume of pleural fluid or gas cannot be excluded on this single projection.

**Opus · Q1 · 1 · LL · +**

> Pleural space: Abnormal. The ventral and cranioventral thorax shows diffuse, homogeneous soft-tissue opacity that effaces the cardiac silhouette and the ventral diaphragmatic outline. Aerated lung is confined to the dorsocaudal thorax and is retracted away from the sternum, with rounded, scalloped ventral lobar margins and probable interlobar fissure lines. This is consistent with moderate to marked pleural fluid (effusion). Confidence is high for pleural fluid; the fluid type cannot be determined radiographically. Pneumothorax: no visible free gas or lung retraction from the dorsal thoracic wall, so no visible pneumothorax on this single view, though a small volume is not excluded. Underlying structures: the heart size, the cranial mediastinum (mass not excluded given the cranioventral opacity and possible mild dorsal tracheal displacement) and the ventral lung parenchyma cannot be assessed because they are obscured by the fluid. Single lateral projection only, with no orthogonal view.
> 
> Impression: Moderate to marked pleural effusion with lung lobe retraction. The heart, cranial mediastinum and ventral lungs are not assessable; nonvisualization does not exclude an underlying cause such as cardiac disease, a mediastinal mass or pyothorax. Recommend thoracocentesis with fluid analysis, then repeat radiographs (including an orthogonal view) and/or ultrasound or echocardiography.

**GPT · Q1 · 1 · VD · -**

> Pleural space: No definite fissure widening, lung margin retraction, or peripheral pleural gas is visible. The space is assessable on this VD view, but trace fluid or gas cannot be excluded.
> Impression: No visible pleural abnormality on the single VD projection.

**Opus · Q1 · 1 · VD · +**

> Feline thorax, single VD projection, no history. Positioning is adequate with mild rotation possible; exposure is acceptable. Assessment is limited by the single view.
> 
> Pleural space: The caudal and caudoventral thorax shows homogeneous soft-tissue opacity. The diaphragmatic cupula and costophrenic angles are not delineated, and the cardiac silhouette is poorly defined or effaced. Aerated lung appears confined mainly to the craniodorsal and paravertebral regions, with lung margins rounded and retracted from the caudolateral thoracic wall. No interlobar fissure lines are confidently identified. This most likely represents pleural effusion of at least moderate volume. Uncertainty is moderate. Main differentials are pleural or mediastinal mass, diaphragmatic hernia, or superimposed ventral lung consolidation. The diaphragmatic hernia differential is less likely because the gastric gas bubble lies in the expected position caudal to the costal arch.
> Pneumothorax: No visible change. There is no gas lucency lateral to lung margins and no lung retraction with a free gas rim. Small-volume pneumothorax cannot be excluded on a VD view alone.
> Pleural thickening or fissure lines: Unclear. They cannot be reliably separated from the suspected fluid and superimposed rib shadows.
> Pleural or extrapleural mass: Not assessable. Any focal lesion would be masked by the diffuse soft-tissue opacity.
> 
> Other regions:
> Cardiac silhouette: Not assessable. Margins are effaced, so size and shape cannot be evaluated.
> Lungs: Partially assessable. Visible cranial and dorsal lung fields show no definite focal change. Caudoventral lung is not assessable.
> Diaphragm: Not assessable. The contour is not visible.
> Skeleton: No visible change. No visible rib fractures or vertebral lesions.
> 
> Impression: Findings are most consistent with pleural effusion, with effacement of the cardiac silhouette and diaphragm and retraction of the lung lobes (moderate confidence). Underlying mass, hernia or cardiac disease cannot be assessed or excluded. Nonvisualization does not exclude disease. A right or left lateral projection and thoracic ultrasound, with thoracocentesis if clinically indicated, are recommended for confirmation and characterization.

**GPT · Q1 · 2 · LL · ?**

> Pleural space (LL): Ventral soft-tissue opacity partly obscures the cardiac and diaphragmatic margins; trace effusion is possible but cannot be distinguished from superimposed soft tissues on this view. No visible pleural gas or lung-margin retraction.
> Impression: Equivocal trace pleural effusion. No visible pneumothorax; small pleural collections are not excluded on a single projection.

**Opus · Q1 · 2 · LL · +**

> Pleural space: Homogeneous soft-tissue/fluid opacity fills the ventral thorax, effacing the cardiac silhouette and ventral diaphragmatic outline. Aerated lung lobes appear retracted dorsally from the sternum with rounded, scalloped ventral margins, and there are possible interlobar fissure lines. These findings are most consistent with moderate to marked pleural effusion. Uncertainty: moderate. The fluid type cannot be determined radiographically. A concurrent cranial mediastinal or cardiac mass, or another ventral process, is masked and cannot be assessed or excluded. Pneumothorax: no visible free gas or lung retraction from the dorsal thoracic wall, so no visible change on this single projection. A small volume cannot be excluded. Impression: Radiographic signs consistent with moderate to marked pleural effusion. The heart and ventral thoracic structures are not assessable because of the effusion. Recommend orthogonal views, ideally after thoracocentesis, plus thoracic ultrasound and fluid analysis.

**GPT · Q1 · 2 · VD · -**

> Pleural space: No visible lung-margin retraction, widened pleural fissures, or peripheral fluid opacity. Trace pleural fluid or gas cannot be reliably assessed on this single VD view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view; small volumes are not excluded.

**Opus · Q1 · 2 · VD · -**

> Pleural space: Aerated lung margins appear to reach the costal walls bilaterally from the cranial to the caudal thorax. There is no visible lung lobe retraction or rounding, no widened soft-tissue band between lung and ribs, and no interlobar fissure lines. No free gas is seen lateral to the lung margins, and the lung costophrenic angles appear acutely pointed. Interpretation: no visible change; there is no radiographic evidence of pleural effusion, pneumothorax or a pleural mass on this view. Uncertainty: moderate. Only a single VD projection is available, and the cardiac silhouette and cranial mediastinum are poorly delineated because of superimposition over the spine and soft-tissue overlap. The cranial thorax at the thoracic inlet is therefore only partially assessable. Small-volume effusion, which can pool dorsally on a VD view, or a small pneumothorax cannot be excluded. Impression: no visible pleural space abnormality on this single VD radiograph. This does not exclude a small pleural effusion or pneumothorax; orthogonal views, ideally including a DV and lateral, or thoracic ultrasound are recommended if clinically indicated.

**GPT · Q1 · 3 · LL · -**

> Pleural space: No visible pleural abnormality on the left lateral view; no widened interlobar fissures, lung-margin retraction, or peripheral pleural gas. Small or localized collections cannot be reliably assessed on this single projection.
> Impression: No visible pleural effusion or pneumothorax; trace disease is not excluded.

**Opus · Q1 · 3 · LL · +**

> Pleural space: Visible abnormality. A broad, homogeneous soft-tissue opacity fills the ventral thorax from the cranial thorax to the diaphragm. It effaces the cardiac silhouette and the ventral diaphragmatic outline. The aerated lung is displaced dorsally into a triangular dorsocaudal region and partly into the cranial thorax, with rounded, retracted ventral lung margins separated from the sternum. Interpretation: findings are most consistent with moderate to marked pleural effusion; the fluid type cannot be determined radiographically. Uncertainty: moderate. A cranial mediastinal or other intrathoracic mass, or a diaphragmatic hernia, cannot be excluded because the effusion obscures underlying structures. No pleural fissure lines or free gas (pneumothorax) are identified, but small volumes may not be seen on a single view.
> Cardiac silhouette: Not assessable; it is effaced by the pleural fluid opacity.
> Lungs: Only partly assessable. The visible dorsal lung is aerated with no clear focal abnormality, but its volume is reduced by compression. The ventral lung fields are not assessable.
> Diaphragm and cranial abdomen: The dorsal diaphragmatic outline is visible and the ventral part is effaced. The gas-containing stomach lies caudal to the diaphragm. Hernia is considered less likely but is not excluded.
> Limitations: There is a single lateral projection and no history. An orthogonal (DV/VD) view, thoracic ultrasound, and thoracocentesis with fluid analysis would help characterize the effusion and assess for underlying causes.
> 
> Impression: Moderate to marked pleural effusion with dorsal lung retraction and effacement of the cardiac silhouette. Underlying cardiac disease, mediastinal mass or other causes cannot be assessed on this image, and their nonvisualization does not exclude them.

**GPT · Q1 · 3 · VD · -**

> Pleural space: The lungs extend to the thoracic wall without visible retraction, widened fissures, or layering fluid opacity. No visible pleural abnormality; trace fluid or gas cannot be reliably assessed on this single VD view.
> Impression: No visible pleural effusion or pneumothorax; small volumes are not excluded.

**Opus · Q1 · 3 · VD · ?**

> Feline thorax, single VD projection, no history; one view limits assessment.
> 
> Pleural space, fluid: The cardiac silhouette and diaphragmatic cupula are poorly delineated, and the caudal thorax shows a homogeneous soft-tissue opacity. Aerated lung appears to end cranial to the expected diaphragmatic position, with possible rounding or retraction of the caudolateral lung margins from the thoracic wall. No distinct interlobar fissure lines are identified. This may represent mild to moderate pleural effusion with border effacement, but expiratory phase, body condition or overlying soft tissue could mimic it. Uncertainty: moderate; this is equivocal rather than confirmed.
> 
> Pleural space, air (pneumothorax): Lung markings appear to extend toward the thoracic wall where lung is aerated, and no free gas lucency or cardiac elevation is identified. No visible change, but a small pneumothorax cannot be excluded on a single VD view. Uncertainty: moderate.
> 
> Pleural masses or thickening: No discrete pleural-based mass or rib-associated lesion is identified. Areas effaced by the caudal soft-tissue opacity cannot be assessed.
> 
> Related finding: A gas-filled stomach lies in the cranial abdomen on the image left. Side cannot be confirmed without a laterality marker, so this is not interpretable for positional abnormality.
> 
> Impression: Equivocal findings of possible pleural effusion, based on poor visualization of the heart and diaphragm and caudal soft-tissue opacity. No radiographic evidence of pneumothorax. Single-view limitations apply; nonvisualization does not exclude disease. Recommend orthogonal lateral views and/or thoracic ultrasound (TFAST) to confirm or exclude pleural fluid.

**GPT · Q3 · 1 · LL · -**

> 1. Technique — Single left lateral projection with mild rotation and shallow inspiration. Exposure is adequate; the entire thorax and part of the cranial abdomen are included. Shoulder superimposition limits the thoracic inlet.
> 2. Thoracic wall and soft tissues — No visible focal swelling, mass, or subcutaneous gas; the two sides cannot be assessed separately on this view.
> 3. Bones — No visible displaced fracture or aggressive bone lesion in the ribs, sternum, thoracic vertebrae, or included shoulder girdle; superimposition limits detection of subtle lesions.
> 4. Diaphragm and cranial abdomen — The diaphragm is relatively cranial but smoothly outlined where visible, consistent with shallow inspiration. No definite costophrenic blunting or gross abnormality in the included cranial abdomen.
> 5. Pleural space — No definite fissure lines, lung-margin retraction, or pleural gas; no visible effusion or pneumothorax, though small volumes may be occult.
> 6. Mediastinum — No gross contour bulge on the lateral view. Transverse width and lateral displacement are not assessable; individual lymph nodes are not resolved.
> 7. Trachea and main bronchi — The visible tracheal air column is patent without focal narrowing or deviation. The carina and proximal main bronchi are partly discernible; detailed assessment is limited by overlap.
> 8. Esophagus — No visible gas or fluid distension or radiopaque foreign body. The nondistended esophagus is not separately outlined and cannot be assessed for mural disease.
> 9. Cardiac silhouette — No convincing enlargement, abnormal shape, or displacement. The ventral border and sternal contact are partly obscured by adjacent opacity; precise sizing is limited by low lung volume.
> 10. Vessels — No gross enlargement of the visible great-vessel contours or pulmonary vessels. Individual pulmonary arteries and veins cannot be reliably compared because of overlap.
> 11. Lungs — Low volume with mild ventral and perihilar opacity and mildly prominent bronchovascular markings, favored to reflect crowding and dependent atelectasis. No convincing focal consolidation, discrete nodule, or marked bronchial pattern; subtle lesions may be obscured.
> 12. Incidental findings and devices — No radiopaque device or other incidental abnormality visible in the included field.
> Impression — Low-volume left lateral study with mild ventral pulmonary opacity, favored positional atelectasis. No definite focal pulmonary lesion or pleural abnormality. Nonvisualization on this single projection does not exclude disease.

**Opus · Q3 · 1 · LL · +**

> Feline thorax, single right/left lateral (LL) projection; no history. Findings are based on one view only and orthogonal views are lacking.
> 
> 1. Technical quality: Mild obliquity is possible; rib heads are not perfectly superimposed. Inspiration appears adequate dorsally, but lung volume is reduced ventrally. Exposure is adequate. Field of view includes the thoracic inlet to the cranial abdomen. The thoracic limb is superimposed over the cranial thorax, which limits assessment there. Diagnostic, with limitations.
> 
> 2. Thoracic wall and soft tissues: No visible change. No visible swelling, gas or mineralization. Low uncertainty.
> 
> 3. Ribs, sternum, vertebrae, shoulder girdle: No visible fracture or lytic lesion. The cranial thoracic vertebrae and scapula are partly obscured by limb superimposition, so they are incompletely assessable. Moderate uncertainty cranially.
> 
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic crura are visible. The ventral diaphragmatic and cardiophrenic margins are effaced by fluid opacity, so they are not assessable. Gas is seen in the stomach and colon, and the cranial abdomen is otherwise unremarkable. Moderate uncertainty.
> 
> 5. Pleural space: Visible abnormality. There is homogeneous soft-tissue/fluid opacity in the ventral thorax. Lung lobes are retracted dorsally from the sternum with rounded margins, and interlobar fissure lines are visible. This is most consistent with moderate to large pleural effusion. Fluid type cannot be determined radiographically. Low to moderate uncertainty.
> 
> 6. Mediastinum: Cranial mediastinal width and contours cannot be assessed because of the effusion and limb superimposition. A cranial mediastinal mass (for example lymphoma or thymoma) cannot be excluded. Sternal and tracheobronchial lymph nodes are not assessable. High uncertainty.
> 
> 7. Trachea: The trachea is visible, with a lumen of normal diameter. Its course appears dorsally positioned and close to the spine. This may reflect pleural fluid or a cranial mediastinal mass; it is not specific. The carina and main bronchi are only partly seen. Moderate uncertainty.
> 
> 8. Esophagus: Not visible, with no gas or dilation seen. Assessment is limited. Normal appearance is not confirmed.
> 
> 9. Cardiac silhouette: Not assessable. Size, shape and contact surfaces are effaced by pleural fluid; cardiomegaly can be neither confirmed nor excluded. High uncertainty.
> 
> 10. Great vessels and pulmonary vessels: The caudal vena cava and aorta are only partly visible. Pulmonary arteries and veins are not reliably assessable. High uncertainty.
> 
> 11. Lungs: Pulmonary volume is reduced ventrally, consistent with compressive atelectasis. The dorsocaudal lung shows a mild bronchial/interstitial pattern; this is equivocal and may be due to partial collapse. No focal lesion is visible in the aerated lung. Underlying lesions within the collapsed or obscured lung cannot be excluded. Moderate uncertainty.
> 
> 12. Incidental findings and devices: No devices. No other incidental findings.
> 
> Impression: Moderate to large pleural effusion with ventral lung retraction and atelectasis. Effusion prevents assessment of the cardiac silhouette and cranial mediastinum. Main differentials are:
> - cardiogenic effusion (for example HCM with congestive heart failure)
> - pyothorax
> - chylothorax
> - neoplastic effusion, including a cranial mediastinal mass
> 
> Recommended next steps:
> - Thoracocentesis with fluid analysis.
> - Repeat radiographs after drainage, including orthogonal (VD/DV) views.
> - Echocardiography and/or thoracic ultrasound.

**GPT · Q3 · 1 · VD · -**

> 1. Technique — Single VD view with mild rotation and moderate lung expansion; exposure is adequate for survey, though midline detail is limited by superimposition. The full thorax and part of the cranial abdomen are included; no side marker is visible.
> 2. Thoracic wall and soft tissues — No visible focal swelling, mass effect or subcutaneous gas on this view.
> 3. Osseous structures — No visible displaced fracture or focal destructive lesion in the ribs, vertebrae or included shoulder girdle; the sternum is superimposed on the spine and not adequately assessed.
> 4. Diaphragm and cranial abdomen — Visible diaphragmatic contours are smooth and the costophrenic angles are not blunted. A gas-containing stomach is visible; the cranial abdomen is only partly assessed.
> 5. Pleural space — Lung margins extend to the chest wall without visible retraction or widened fissures; no visible pleural effusion or pneumothorax.
> 6. Mediastinum — No gross widening, shift or focal contour bulge. Individual lymph nodes are not delineated; enlargement cannot be excluded.
> 7. Trachea and main bronchi — The visible tracheal air column is near midline without gross narrowing; the carina and main bronchial lumina are not reliably assessed because of superimposition.
> 8. Esophagus — No visible gas or fluid distension or adjacent mass effect. The esophagus itself is not delineated and cannot be assessed.
> 9. Cardiac silhouette — Roughly ovoid and near midline, without convincing enlargement or focal bulging; sternal and diaphragmatic contact cannot be reliably assessed on the VD view.
> 10. Great and pulmonary vessels — Visible pulmonary vessels show no gross enlargement; artery-to-vein comparison and great-vessel contours are incompletely assessed because of overlap.
> 11. Lungs — Moderately expanded, with mild bilateral, predominantly central bronchointerstitial opacity and no visible focal consolidation or discrete nodule. Low inflation and superimposition may accentuate the pattern.
> 12. Incidental findings and devices — No visible device, radiopaque foreign body or other incidental finding in the included field.
> Impression — Mild nonspecific bronchointerstitial prominence, possibly accentuated by technique. No visible focal pulmonary or pleural abnormality. Nonvisualization on this single VD view does not exclude disease.

**Opus · Q3 · 1 · VD · -**

> Feline thorax, single VD projection; no history; no laterality marker visible, so viewer&#x27;s left is assumed to be patient right. 1. Technical: Field of view includes the thoracic inlet, shoulders, entire thorax and cranial abdomen. Spine and sternum appear approximately superimposed, with at most mild rotation. Forelimbs are extended asymmetrically. Inspiration appears moderate to adequate. Exposure is adequate for lung, slightly low for mediastinal detail. A single view limits assessment of all regions. 2. Thoracic wall and soft tissues: Symmetric soft tissues with normal subcutaneous fat; no visible change. No swelling or gas seen. 3. Skeleton: Ribs, visible vertebrae and both shoulder joints, scapulae and humeri show no visible change. Sternum is superimposed on the spine and cannot be assessed. 4. Diaphragm and cranial abdomen: The diaphragmatic outline and costophrenic angles are poorly delineated, which is unclear. This may reflect projection, expiration phase or summation with liver; diaphragmatic or pleural disease cannot be excluded on one view. Gas in the right-sided stomach (pyloric region) is expected in VD. Liver and cranial abdomen show no visible change within the limits of this view. 5. Pleural space: Lung margins reach the thoracic wall with no visible retraction, fissure lines or pleural gas, so no visible change. Small effusion is not excluded, and the caudal recesses are only partly assessable. 6. Mediastinum: Cranial mediastinum is superimposed on the spine and scapulae. Width is not overtly increased and there is no visible shift. Lymph nodes cannot be assessed on VD. 7. Trachea: Mostly superimposed on the spine; course, carina and main bronchi are not assessable. 8. Esophagus: Not visualized and not assessable; no gas-dilated esophagus is seen. 9. Cardiac silhouette: Margins are indistinct and superimposed on the spine, giving low-confidence assessment. No obvious cardiomegaly or abnormal shape is seen. Size and contact surfaces cannot be reliably assessed; a lateral view is needed. 10. Vessels: Caudal lobar pulmonary arteries and veins are partly visible, with no obvious enlargement or tortuosity seen (low confidence). Aorta and caudal vena cava are not assessable. 11. Lungs: Volume appears symmetric and adequate. Opacity is generally within normal limits, with a mild faint interstitial or bronchial background of uncertain significance given summation and exposure. No focal nodules, masses or alveolar pattern are seen. Small lesions are not excluded, particularly those hidden by the spine or scapulae. 12. Incidental changes and devices: None seen. Impression: No definitive thoracic abnormality is identified on this single VD view. The cardiac silhouette and diaphragmatic outline are poorly defined, which is non-diagnostic rather than normal. Absence of findings does not exclude disease. Right lateral and left lateral views are recommended to assess cardiac size, mediastinum, pleural space and diaphragm.

**GPT · Q3 · 2 · LL · -**

> 1. Technique (LL only): Thorax and cranial abdomen included; exposure adequate. Mild rotation and forelimb overlap limit the cranial thorax. Lung inflation is suboptimal, likely expiratory.
> 2. Thoracic wall and soft tissues: No visible focal swelling, mass or subcutaneous gas; the cranial wall is partly obscured by the forelimbs.
> 3. Osseous structures: No visible displaced fracture or aggressive lesion in the ribs, sternum, vertebrae or included shoulder girdle; superimposition limits fine assessment.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contours are smooth and cranially positioned with low lung volume. No gross cranial abdominal abnormality is visible; the costophrenic recesses cannot be separated side to side.
> 5. Pleural space: No convincing fissure widening, lung-margin retraction or pleural gas. No visible moderate or large effusion; trace fluid cannot be excluded on this view.
> 6. Mediastinum: No focal contour bulge or mass effect is visible. Transverse width and lateral displacement are not assessable; no discrete enlarged node is identified, but individual nodes are not resolved.
> 7. Trachea and major bronchi: Tracheal course and caliber are grossly maintained without visible focal narrowing; the carina and main bronchi are only partly delineated.
> 8. Esophagus and adjacent structures: No visible gas or fluid distention or adjacent mass effect; the nondistended esophageal wall is not assessable.
> 9. Cardiac silhouette: No convincing global enlargement or displacement. The ventral and caudal margins partly blend with adjacent soft tissue, limiting shape and assessment of sternal and diaphragmatic contact.
> 10. Great and pulmonary vessels: No gross enlargement of the visible great-vessel contours or pulmonary vessels; individual arterial and venous calibers are incompletely resolved.
> 11. Lungs: Low volume with mild, ill-defined perihilar and ventral opacity and bronchovascular crowding, possibly positional or expiratory. No definite focal consolidation, discrete mass or convincing diffuse bronchial pattern is visible.
> 12. Incidental findings and devices: No additional incidental change, implant or external device is visible.
> Impression: Low-volume LL study with mild nonspecific perihilar and ventral pulmonary opacity, favored to reflect crowding or dependent atelectasis. No definite focal pulmonary or pleural lesion is visible. Nonvisualization on this single projection does not exclude disease.

**Opus · Q3 · 2 · LL · +**

> Feline thorax, single right/left lateral (LL) projection; no history. Findings are limited by having only one view and no orthogonal projection.
> 
> 1. Technical quality: Thorax and cranial abdomen are included. Exposure is adequate. There is no marked rotation, as rib heads and the spine superimpose reasonably. Inspiration is probably adequate, with the caudal lung extending to about T12–T13. The thoracic limbs are not fully drawn forward and overlap the cranial thorax, so the cranial region is limited.
> 
> 2. Thoracic wall and soft tissues: No visible change. No visible swelling, gas or mineralisation. Low uncertainty.
> 
> 3. Skeleton: No visible change in the ribs, sternebrae, thoracic and lumbar vertebrae, or the included scapula and humerus. The cranial ribs and scapula are partly obscured by limb superimposition. Low to moderate uncertainty.
> 
> 4. Diaphragm and cranial abdomen: The ventral diaphragmatic outline is effaced by fluid/soft-tissue opacity; the dorsal crura are partly visible. Costophrenic angles cannot be assessed on this view. The stomach contains gas and ingesta, and the liver is not obviously enlarged. Moderate uncertainty.
> 
> 5. Pleural space: Abnormal. A diffuse, homogeneous fluid opacity fills the ventral thorax. The lung lobes are retracted dorsally and caudally from the sternum, with rounded, scalloped ventral lung margins. Interlobar fissure lines are faintly suggested. Interpretation: moderate to marked pleural effusion, which is most likely. Uncertainty: the type of fluid cannot be determined radiographically.
> 
> 6. Mediastinum: Not assessable for width, which requires an orthogonal view. The cranial mediastinum is diffusely soft tissue/fluid opacity and is silhouetted by the effusion. A cranial mediastinal mass, such as lymphoma or thymoma, cannot be excluded. Lymph nodes are not assessable. High uncertainty.
> 
> 7. Trachea: The trachea is only partly visible and appears to course mildly dorsally and to lie relatively close to the spine. This may be normal positioning or displacement by fluid or a mass. The carina and main bronchi are poorly defined. Moderate to high uncertainty.
> 
> 8. Esophagus: No gas or dilation is visible. Not further assessable. Nonvisualisation does not exclude disease.
> 
> 9. Cardiac silhouette: Not assessable. The silhouette is effaced by the pleural fluid, so size, shape and position cannot be evaluated. Cardiomyopathy remains possible.
> 
> 10. Great vessels and pulmonary vessels: The aorta and caudal vena cava are poorly seen. Lobar pulmonary vessels are only partly visible in the dorsocaudal lung and are not assessable for size. High uncertainty.
> 
> 11. Lungs: Pulmonary volume is reduced, with lobes compressed and retracted dorsally. The aerated dorsocaudal lung shows a mild bronchointerstitial pattern, likely from atelectasis or compression. Superimposed parenchymal disease cannot be excluded. No discrete nodule or mass is seen in the aerated lung. Lung hidden under the fluid is not assessable. Moderate uncertainty.
> 
> 12. Incidental findings and devices: No devices are visible. There is intestinal gas and faeces in the abdomen.
> 
> Impression: Moderate to marked bilateral pleural effusion with dorsal lung retraction and partial collapse. The cardiac silhouette and mediastinum are obscured and not assessable. Differentials include cardiogenic effusion from cardiomyopathy, pyothorax, chylothorax, neoplasia such as mediastinal lymphoma or thymoma, and FIP. Recommend thoracocentesis with fluid analysis, then repeat radiographs (orthogonal VD/DV and both laterals) and echocardiography or thoracic ultrasound.

**GPT · Q3 · 2 · VD · -**

> 1. Technique: Single VD projection with mild rotation and fair inspiratory expansion; reduced penetration centrally limits soft-tissue detail. The entire thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues: No visible focal swelling, subcutaneous gas, or chest wall defect on this VD view.
> 3. Osseous structures: No visible displaced fracture or aggressive lesion in the ribs, included vertebrae, or shoulder girdle; the sternum is poorly assessed because of spinal superimposition.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contours are smooth and the costophrenic angles are not blunted. No gross abnormality in the included cranial abdomen; abdominal assessment is limited.
> 5. Pleural space: Lung margins are not visibly retracted, and no widened fissures or pleural fluid lines are seen. No visible pneumothorax or pleural effusion on this view.
> 6. Mediastinum: No gross widening, shift, or focal contour bulge. Intrathoracic lymph nodes are not separately resolved; enlargement cannot be excluded.
> 7. Trachea and main bronchi: The visible tracheal air column is near midline without gross narrowing; the carina and main bronchial lumina are not reliably assessed through superimposition.
> 8. Esophagus: Not separately visualized. No obvious gas or fluid distension or adjacent mass effect; nondistended esophageal disease cannot be assessed.
> 9. Cardiac silhouette: Approximately central, without obvious enlargement or focal contour bulging. Margins are partly obscured, limiting precise size and shape assessment; sternal contact cannot be judged on VD.
> 10. Great and pulmonary vessels: No gross enlargement of the visible pulmonary vessels; individual arteries and veins and the great vessel contours are incompletely resolved.
> 11. Lungs: Fair expansion with mild bilateral hazy opacity and increased linear markings, most apparent centrally and caudally. A mild bronchointerstitial pattern is possible, but exposure and superimposition limit confidence. No discrete mass or lobar consolidation is visible.
> 12. Incidental findings and devices: No radiopaque device or foreign body is visible; no other definite incidental finding.
> Impression: Mild nonspecific bronchointerstitial prominence, possibly accentuated by technique. No visible pleural effusion, pneumothorax, or gross cardiomegaly. A single VD view does not exclude subtle disease.

**Opus · Q3 · 2 · VD · ?**

> Feline thorax, single VD projection; no history. Findings are limited by the single view and lack of an orthogonal lateral.
> 
> 1. Technical quality: Thorax and cranial abdomen are included. Forelimbs are asymmetrically drawn forward, and the scapulae and humeri overlap the cranial thorax. Spine and sternum are roughly superimposed with mild obliquity or curvature possible. Inspiration appears moderate to fair. Exposure is adequate peripherally, but the central mediastinum is relatively underpenetrated. Overall quality is diagnostic but limited, with moderate uncertainty.
> 
> 2. Thoracic wall and soft tissues: Subcutaneous and axillary soft tissue and fat are abundant and symmetric, consistent with good to overweight body condition. No visible gas, mass or wall swelling. This counts as no visible change, with low to moderate uncertainty.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs are paired and symmetric with no visible fracture or lysis. Thoracic and lumbar vertebrae show no visible change. The sternum is superimposed on the spine and cannot be assessed. Shoulders and proximal humeri show no visible change. The cranial thorax is partly obscured by limb superimposition.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic cupula and costophrenic angles are poorly defined, and the caudal thoracic soft tissue blends with the cranial abdomen. This is unclear and could reflect body fat, positioning or expiration; pleural or diaphragmatic disease cannot be excluded. A gas-filled viscus in the right cranial abdomen most likely represents the pyloric stomach or duodenum and looks normal. Moderate to high uncertainty.
> 
> 5. Pleural space: No definite pleural fissure lines or retraction of lung margins from the chest wall are seen. The caudolateral regions are indistinct. Small-volume effusion cannot be excluded on this view, so this region is partly not assessable.
> 
> 6. Mediastinum: Width appears within normal limits, though it is largely superimposed on the spine. The cranial mediastinum is obscured by limbs and fat. Lymph nodes are not assessable. Moderate uncertainty.
> 
> 7. Trachea, carina and main bronchi: These are superimposed on the spine and not reliably assessable on VD. No visible deviation.
> 
> 8. Esophagus: Not visualized; no visible gas dilation. Nonvisualization is expected and does not exclude disease.
> 
> 9. Cardiac silhouette: Margins are poorly delineated and largely superimposed on the spine and mediastinal fat. Size and shape are unclear. No obvious generalized enlargement is seen, but this is not reliably assessable on this image. High uncertainty.
> 
> 10. Great vessels and pulmonary vessels: Peripheral pulmonary vessels in the caudal lobes are faintly visible and not obviously enlarged. The aorta and main pulmonary artery are not assessable. Moderate uncertainty.
> 
> 11. Lungs: Lung volume is moderate. No visible focal nodule, mass or lobar consolidation. A mild diffuse increase in interstitial or bronchial opacity cannot be excluded because of overlying soft tissue and summation from body fat. Overall no definite change, with moderate uncertainty.
> 
> 12. Incidental changes and devices: No devices or foreign material. No other visible incidental change.
> 
> Impression: No definite thoracic abnormality is visible on this single VD view. The cardiac silhouette, diaphragmatic outline and pleural space are poorly defined, most likely due to body fat, positioning and the single projection. Pleural fluid, diaphragmatic or pericardial abnormality, cardiomegaly and subtle pulmonary disease cannot be excluded. Right and left lateral views are recommended, with echocardiography or ultrasound if clinically indicated.

**GPT · Q3 · 3 · LL · -**

> 1. Technique — Single left lateral (LL) view; mild rotation and low lung inflation. Exposure is adequate and the thorax and cranial abdomen are included; forelimb overlap limits the cranial thorax.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the cranial chest wall is partly obscured on this view.
> 3. Osseous structures — No visible displaced fracture or destructive lesion in the ribs, sternum, vertebrae or included shoulder girdle; overlap limits assessment for subtle lesions.
> 4. Diaphragm and cranial abdomen — Visible diaphragmatic contour is smooth, with no gross discontinuity; the ventral costophrenic recesses are indistinct. No gross abnormality in the included cranial abdomen.
> 5. Pleural space — No definite fissure widening, lung-margin retraction or peripheral pleural gas line; trace ventral fluid cannot be excluded on this view.
> 6. Mediastinum — No gross contour bulge or mass effect on LL; transverse width and lateral position are not assessable. No discrete enlarged nodes are seen, but individual nodes are not resolved.
> 7. Trachea and main bronchi — Visible trachea is patent without focal narrowing or marked displacement; the carina and main bronchi are only partly resolved.
> 8. Esophagus — No visible gas or soft-tissue dilation or adjacent mass effect; the nondistended esophagus itself is not assessable.
> 9. Heart — No gross enlargement or displacement of the visible silhouette; ventral and caudal margins are partly obscured, limiting assessment of shape and sternal and diaphragmatic contact.
> 10. Vessels — Visible hilar vessels are not grossly enlarged; superimposition limits separate assessment of pulmonary arteries, veins and great vessels.
> 11. Lungs — Low volume with mild ventral soft-tissue opacity and crowded perihilar markings, favoring underinflation or dependent atelectasis. No convincing diffuse bronchial pattern, discrete mass or focal lobar consolidation; subtle disease is not excluded.
> 12. Incidental findings and devices — No radiopaque device or other definite incidental finding in the included field.
> Impression: Low-volume single LL view with mild ventral pulmonary opacity, favored to reflect dependent atelectasis or underinflation. No definite pleural effusion or focal consolidation; nonvisualization on this limited view does not exclude disease.

**Opus · Q3 · 3 · LL · +**

> Feline thorax, single right/left lateral (LL) projection only; no orthogonal view, so laterality and some findings cannot be confirmed. 1. Technical: Exposure is adequate and the field includes the caudal cervical region to the mid-abdomen. Rotation is mild at most, with ribs roughly superimposed. Inspiration appears adequate, as the dorsal lung extends to about T12–T13. The forelimbs are not drawn cranially, and the scapulae and humeri overlie the cranial thorax, limiting cranial assessment. 2. Thoracic wall and soft tissues: No visible change; contours are smooth, with no gas or swelling. Low uncertainty. 3. Ribs, sternum, vertebrae and shoulder girdle: No visible change; no fracture or lysis is seen. Shoulder overlap reduces detail cranially. Low to moderate uncertainty. 4. Diaphragm and cranial abdomen: The dorsal crura are visible. The ventral diaphragm and cardiodiaphragmatic region are effaced by fluid opacity, so they are not assessable. The cranial abdomen shows a gas- and ingesta-filled stomach with no visible change; liver size cannot be assessed reliably. Moderate uncertainty. 5. Pleural space: Visible abnormality. A homogeneous soft-tissue/fluid opacity fills the ventral thorax. Lung margins are retracted dorsally from the sternum, with rounded, scalloped lobar borders and widened interlobar fissure lines. These features are consistent with moderate to marked pleural effusion; the fluid type cannot be determined radiographically. Low uncertainty for effusion. 6. Mediastinum: Cranial mediastinal width is not assessable on a lateral view, and the region is obscured by fluid and limb overlap. The cranioventral thorax is markedly opaque, with no cranial lung lobe aeration ventral to the trachea. A cranial mediastinal mass, such as lymphoma or thymoma, cannot be excluded or confirmed. Sternal and tracheobronchial lymph nodes are not assessable. High uncertainty. 7. Trachea: The intrathoracic trachea appears to course close to the spine, suggesting possible dorsal displacement, which could reflect a cranial mediastinal mass or fluid. The lumen appears patent. The carina and main bronchi are partly obscured. Moderate uncertainty. 8. Esophagus: Not visualized and no gas distension seen. Not otherwise assessable; nonvisualization does not exclude disease. 9. Cardiac silhouette: Not assessable; the silhouette is effaced by pleural fluid, so size, shape and contact cannot be evaluated. 10. Great vessels and pulmonary vessels: The aorta is partially visible dorsally. Pulmonary arteries and veins are largely not assessable because of fluid and lung collapse. A few caudal lobar vessels are visible with no obvious enlargement. High uncertainty. 11. Lungs: Volume is reduced ventrally because of passive atelectasis from effusion, giving increased opacity. The aerated dorsocaudal lung shows a mild bronchial/interstitial pattern that may be partly compressive. No focal nodule is identified in the visible lung, but the ventral and cranial lungs are not assessable and nodules cannot be excluded. Moderate uncertainty. 12. Incidental findings and devices: No devices; no other incidental findings. Impression: Moderate to marked pleural effusion with ventral lung retraction and atelectasis. The cardiac silhouette and cranial mediastinum are not assessable, and a cranial mediastinal mass is possible given the cranioventral opacity and suspected dorsal tracheal elevation. Recommend thoracocentesis with fluid analysis, then repeat orthogonal radiographs (VD/DV plus the opposite lateral) after drainage and thoracic ultrasound or echocardiography to evaluate the heart and mediastinum.

**GPT · Q3 · 3 · VD · -**

> 1. Technique: Single VD view includes the entire thorax and cranial abdomen. Mild rotation and fair inspiration; exposure is usable, but central superimposition limits detail.
> 2. Thoracic wall and soft tissues: No visible focal swelling, mass, or subcutaneous gas on the VD view.
> 3. Skeleton: No obvious displaced fracture or focal destructive lesion in the included ribs, vertebrae, scapulae, or proximal humeri; the sternum is largely superimposed on the spine and not adequately assessed.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contours are smooth and costophrenic angles are not conspicuously blunted; a small gas pocket projects over the stomach. Cranial abdominal detail is limited.
> 5. Pleura: Lung margins extend to the chest wall without visible retraction, widened fissures, or peripheral fluid opacity; no visible pneumothorax or pleural effusion.
> 6. Mediastinum and lymph nodes: No gross mediastinal widening, shift, or focal contour bulge; individual lymph nodes are not resolved and cannot be assessed.
> 7. Trachea and bronchi: The visible tracheal air column is near midline without gross focal narrowing; the carina and main bronchial lumina are incompletely resolved.
> 8. Esophagus: No visible gas or soft-tissue contour suggesting dilation; the esophagus itself is not separately delineated and cannot otherwise be assessed.
> 9. Heart: The silhouette is near midline with smooth contours and no convincing enlargement on VD; sternal contact and dorsoventral dimensions cannot be assessed.
> 10. Vessels: Visible pulmonary vessels taper without obvious enlargement; arterial–venous comparison and great-vessel contours are limited by superimposition.
> 11. Lungs: Fair lung expansion with mild bilateral perihilar-to-caudal haze and subtle bronchial markings, suggesting a mild nonspecific bronchointerstitial pattern that may be accentuated by summation; no definite focal consolidation, nodule, or lobar collapse.
> 12. Incidental findings and devices: No visible device, radiopaque foreign body, or other definite incidental finding in the field.
> Impression: Mild nonspecific bronchointerstitial opacity on a single VD view. No focal consolidation, visible pleural disease, or convincing cardiomegaly. Structures not resolved on this view cannot be considered normal.

**Opus · Q3 · 3 · VD · ?**

> Feline thorax, single VD projection, no history; assessment is limited to this one view. 1. Technical: VD covering the thoracic inlet to the mid-abdomen with the shoulders included; no laterality marker is visible. The forelimbs are asymmetrically positioned, and scapulae overlie the cranial thorax. Spine and sternum are approximately superimposed, so there is likely minimal rotation, but mild obliquity cannot be excluded. Inspiration appears moderate. The image is high-contrast; the midline is relatively overexposed and central soft-tissue detail is poor. Diagnostic quality is limited. 2. Thoracic wall and soft tissues: moderate symmetric subcutaneous and axillary soft tissue/fat, consistent with body condition. No visible mass, gas or swelling. 3. Skeleton: ribs, vertebrae and visible humeri/scapulae show no visible fracture or lytic/proliferative change. The sternum is superimposed on the spine and cannot be assessed. Subtle lesions cannot be excluded on one view. 4. Diaphragm and cranial abdomen: the diaphragmatic cupula and costophrenic angles are poorly defined, and caudal lung margins blend with the cranial abdomen. This is unclear and likely technique/body-fat related, but effacement cannot be excluded. A gas-distended stomach lies on the viewer&#x27;s left with no visible change; side cannot be confirmed without a marker. Abdominal detail is not assessable. 5. Pleural space: no definite pleural fissure lines or lung retraction are seen, and lung margins appear to reach the chest wall. Small-volume pleural fluid cannot be excluded; it is not assessable on VD alone. 6. Mediastinum: cranial mediastinal width is not clearly widened but is obscured by scapulae and the spine. Lymph nodes are not assessable. 7. Trachea: the cervical/thoracic trachea is superimposed on the spine, and lumen, carina and main bronchi are not assessable. 8. Esophagus: no gas-dilated esophagus is seen; otherwise not assessable. 9. Cardiac silhouette: margins are poorly delineated and largely superimposed on the spine and sternum. No obvious gross enlargement is seen, but size, shape and contact are unclear and not reliably assessable. 10. Vessels: caudal lobar arteries and veins are faintly visible and not obviously enlarged. The aorta, main pulmonary artery and auricular contours are not assessable. 11. Lungs: lung volume appears adequate and lateral lung fields are relatively lucent and symmetric. A mild diffuse soft-tissue haze is present but nonspecific, likely due to superimposition and technique. No definite alveolar pattern, focal nodule or mass is seen. Small nodules or a mild bronchial/interstitial pattern cannot be excluded. 12. Incidental findings and devices: no devices or foreign material are seen. Gastric gas is within normal limits. Impression: No definite thoracic abnormality is identified on this single, technically limited VD view. Cardiac silhouette, diaphragm, trachea and mediastinum are poorly delineated and not reliably assessable. Mild pleural fluid, cardiac enlargement and subtle pulmonary or airway disease cannot be excluded. Nonvisualization does not exclude disease. Recommend right and left lateral views plus DV with optimized exposure.

### Case-011

**GPT · Q1 · 1 · LL · +**

> Pleural space: Ventral soft-tissue opacity separates rounded, retracted lung margins from the thoracic wall, consistent with effusion. No pleural gas is visible; fluid distribution and a small pneumothorax cannot be reliably assessed on this single left lateral view.
> Impression: Moderate pleural effusion; no visible pneumothorax.

**Opus · Q1 · 1 · LL · +**

> Pleural space – fluid: Diffuse homogeneous soft-tissue/fluid opacity fills the ventral and cranioventral thorax. Lung lobes are retracted dorsally and caudally from the sternum with rounded, scalloped ventral lung margins, and the cardiac silhouette and ventral diaphragm are effaced. Interpretation: moderate to marked pleural effusion. Uncertainty: low for effusion; fluid type cannot be determined radiographically. Pleural space – mass or underlying cause: The fluid effaces the cardiac silhouette and cranial mediastinum, and the trachea appears dorsally positioned. Interpretation: not assessable; a cranial mediastinal mass, cardiac enlargement or other underlying cause cannot be confirmed or excluded. Uncertainty: high. Pleural space – gas: No free gas is visible separating the lungs from the thoracic wall, and the lung does not appear separated from the diaphragm. Interpretation: no visible pneumothorax. Uncertainty: moderate, because only one projection is available and the dorsal lung is crowded. Incidental: A thin linear radiopaque tube or line is seen in the cervical and cranial thoracic region; its type and position cannot be confirmed from this view. Impression: Moderate to marked pleural effusion with dorsal lung retraction. The cardiac silhouette and cranial mediastinum are obscured and cannot be assessed, so an underlying mass or cardiac disease is not excluded. No pneumothorax is visible. Suggest a VD/DV view (or orthogonal view) after thoracocentesis, fluid analysis and thoracic ultrasound.

**GPT · Q1 · 1 · DV · -**

> Pleural space: A faint fissure-like opacity in the right mid-thorax is equivocal; no definite lung-lobe retraction, peripheral pleural gas, or fluid accumulation is visible. Trace fluid or gas cannot be excluded on this single DV view.
> Impression: No definite pleural effusion or pneumothorax visible.

**Opus · Q1 · 1 · DV · +**

> Pleural space: Homogeneous soft-tissue opacity fills much of the cranial and mid thorax, with the cardiac silhouette and the cranial mediastinal borders effaced. The aerated lung appears separated from the thoracic wall in the mid thorax, more so on the left. Caudal lung margins appear rounded. The caudal lung fields are aerated and extend near the costophrenic regions, with the diaphragmatic outline partly visible. Interpretation: abnormal; most consistent with pleural effusion, likely mild to moderate. A cranial mediastinal mass or a combination of mass and fluid cannot be excluded on this single view. No pneumothorax is evident, because no gas-only space without lung markings is seen separating lung from the thoracic wall. Uncertainty: moderate. A single DV projection limits distinguishing free fluid from mass or consolidation, and small-volume fluid or air may not be visible. The cardiac silhouette and cranial mediastinum cannot be assessed because of the effacement, which is not the same as normal. Impression: Findings are suspicious for pleural effusion with effacement of the cardiac silhouette; a concurrent cranial mediastinal mass cannot be excluded. No visible pneumothorax. Recommend orthogonal views (right and left lateral) and thoracic ultrasound to confirm fluid, look for a mass, and guide thoracocentesis if indicated.

**GPT · Q1 · 2 · LL · +**

> Pleural space: Ventral soft-tissue opacity separates rounded, retracted lung margins from the thoracic wall and partially obscures the cardiac silhouette, consistent with effusion. No pleural gas is visible; fluid laterality cannot be assessed on this single lateral view, and small volumes of gas are not excluded.
> Impression: Moderate pleural effusion.

**Opus · Q1 · 2 · LL · +**

> Pleural space (fluid): Diffuse ventral soft-tissue/fluid opacity fills much of the thorax. Lung lobes are retracted dorsocaudally with rounded, scalloped ventral margins, the ventral lobes are separated from the sternum, and the cardiac silhouette and ventral diaphragmatic outline are effaced. This is a visible abnormality consistent with moderate to marked pleural effusion; high confidence. The fluid type cannot be determined radiographically.
> Pleural space (cranial/mediastinal component): The cranial thorax is homogeneously soft-tissue opaque, and the trachea is displaced dorsally toward the spine. This may be effusion alone or a cranial mediastinal mass masked by effusion; unclear and not reliably assessable. Nonvisualization of a mass does not exclude one.
> Pleural space (gas): No definite free pleural gas or lung margin separated from the dorsal thoracic wall is seen. There is no visible pneumothorax, with moderate confidence, because subtle or small-volume gas cannot be excluded on a single lateral view.
> Pleural space (thickening/fissures): Interlobar fissure-like soft-tissue lines are visible at the retracted lobe margins, attributed to fluid. Pleural thickening or masses within the effusion are not assessable because of fluid silhouetting.
> Impression: Moderate to marked bilateral pleural effusion with dorsal tracheal displacement and lung lobe retraction; the heart and cranial mediastinum are obscured. A cranial mediastinal mass or cardiac disease cannot be excluded. Recommend thoracocentesis with fluid analysis, then repeat radiographs (orthogonal VD/DV and both laterals) and/or thoracic ultrasound or echocardiography.

**GPT · Q1 · 2 · DV · -**

> Pleural space: No definite lung-margin retraction, widened pleural fissures, or peripheral gas or fluid layer; no visible pleural abnormality. Trace gas or fluid cannot be reliably assessed on this single DV view.
> Impression: No radiographic evidence of pleural effusion or pneumothorax on this view; small volumes are not excluded.

**Opus · Q1 · 2 · DV · +**

> Pleural space (DV only): Homogeneous soft-tissue opacity fills the cranial and mid thorax bilaterally, more on the left. It effaces the cardiac silhouette and the cranial mediastinal borders. Aerated lung is mainly confined to the caudal and caudodorsal fields. Lung margins appear blunted or retracted from the cranial thoracic wall, and possible interlobar fissure lines are seen. These findings are most consistent with pleural effusion, likely mild to moderate. A cranial mediastinal mass or cardiomegaly with superimposed fluid cannot be excluded. The caudal costophrenic regions appear aerated, with no visible change there. Confidence is moderate. Pneumothorax: no free gas or lung retraction with a gas gap is identified, so pneumothorax is not evident. Small volumes cannot be excluded on a single DV view. Thoracic wall and diaphragm: the diaphragmatic outline is partly visible and shows no visible change. Limitations: single projection, no history; positional fluid distribution cannot be assessed. Impression: Probable pleural effusion with effacement of the cardiac silhouette; differentials include an underlying cranial mediastinal mass. No evident pneumothorax. Recommend orthogonal lateral views and thoracic ultrasound, with thoracocentesis if fluid is confirmed.

**GPT · Q1 · 3 · LL · +**

> Pleural space (LL): Ventral soft-tissue opacity separates rounded, retracted lung margins from the chest wall, consistent with pleural effusion. No pleural gas is visible; small amounts cannot be excluded, and laterality cannot be determined on this single view.
> Impression: Moderate pleural effusion.

**Opus · Q1 · 3 · LL · +**

> Pleural space: There is diffuse ventral soft-tissue/fluid opacity that effaces the cardiac silhouette and the ventral diaphragmatic outline. The lung lobes are retracted dorsally and caudally from the sternum and thoracic wall, with rounded, scalloped ventral lobe margins and visible interlobar fissure lines. A small, retracted, aerated cranioventral lung portion is also outlined by surrounding soft-tissue opacity. Interpretation: moderate to marked pleural effusion; high confidence. The fluid type (transudate, exudate/pyothorax, chylous, haemorrhagic or neoplastic) cannot be determined radiographically. Pneumothorax: no visible free gas, the lungs are not separated from the dorsal thoracic wall by gas, and the cardiac silhouette is not elevated from the sternum by gas. There is no visible pneumothorax, although a small volume cannot be excluded on a single projection. Pleural masses/thickening: not assessable because the effusion silhouettes the pleural surfaces. Associated observation: the intrathoracic trachea is dorsally displaced and the cranial thorax is diffusely soft-tissue opaque. This may be due to the effusion alone, but a concurrent cranial mediastinal mass (e.g. lymphoma or thymoma) cannot be excluded; uncertain. A tubular radiopaque device (likely an oesophageal or feeding tube) is noted in the cervical/cranial thoracic region. Heart, cranial mediastinum and ventral lung lobes: not assessable because they are obscured by the fluid; nonvisualization does not exclude disease. Impression: Moderate to marked bilateral pleural effusion with lung lobe retraction. No visible pneumothorax. An underlying cranial mediastinal mass, cardiac disease or pleural/pulmonary pathology is masked and cannot be excluded. Recommend thoracocentesis with fluid analysis, then repeat orthogonal radiographs (VD/DV and opposite lateral) and/or thoracic ultrasound or echocardiography.

**GPT · Q1 · 3 · DV · ?**

> Pleural space: A subtle tapering soft-tissue opacity in the right mid-thorax may represent a small amount of fissural fluid or superimposition. No definite lung margin retraction or peripheral pleural gas is visible; trace fluid or gas cannot be excluded on this single DV view.
> Impression: Equivocal trace pleural effusion; no visible pneumothorax.

**Opus · Q1 · 3 · DV · +**

> Pleural space: Homogeneous soft-tissue opacity fills the cranial and mid thorax bilaterally, with soft-tissue bands separating the lung margins from the thoracic wall, more marked on the left, and partly scalloped, retracted lung borders. Aerated lung is mainly limited to the caudal and paramedian fields. The cardiac silhouette and cranial mediastinal borders are effaced and cannot be identified. Interpretation: findings are most consistent with moderate bilateral pleural effusion, with moderate confidence. The fluid type cannot be determined radiographically. A concurrent cranial mediastinal mass, or cranial lobe consolidation or collapse, cannot be excluded or distinguished on this single DV view. Pneumothorax: no free pleural gas or lung retraction with a gas-filled gap is seen. No visible change, but small-volume pneumothorax cannot be excluded on one projection. Caudal pleural space and costophrenic recesses: the caudal lung lobes are aerated with vessels extending toward the periphery and the diaphragmatic outline is visible. No visible change caudally, with mild uncertainty. Heart and cranial mediastinum: not assessable because of border effacement. Nonvisualization does not exclude cardiomegaly or a mass. Impression: Moderate bilateral pleural effusion is likely, predominantly cranial and mid thoracic and left-sided, obscuring the cardiac silhouette. An underlying cranial mediastinal mass or cardiac disease cannot be assessed or excluded. Recommend orthogonal (lateral) views, thoracic ultrasound and thoracocentesis with fluid analysis, with repeat radiographs after drainage.

**GPT · Q3 · 1 · LL · +**

> 1. Technique: Single left lateral (LL) projection includes the thoracic inlet through the diaphragm and part of the cranial abdomen. Mild rotation and shoulder overlap limit cranial detail; exposure is adequate, but inspiratory adequacy is uncertain given incomplete lung expansion.
> 2. Thoracic wall and soft tissues: No visible focal swelling or subcutaneous gas; the cranial wall is partly obscured by the forelimbs.
> 3. Bones: No visible displaced fracture or aggressive lesion in the ribs, sternum, vertebrae or included shoulder girdle; overlap limits assessment for subtle lesions.
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic contour is visible; ventrally it blends with soft-tissue opacity and the costophrenic recesses are indistinct. No gross abnormality is visible in the limited cranial abdomen.
> 5. Pleural space: Ventral soft-tissue opacity separates smoothly retracted lung margins from the chest wall, favoring pleural effusion. Fissures are not clearly delineated; no definite pleural gas is visible.
> 6. Mediastinum: No discrete mediastinal mass or enlarged node is visible. Width and lateral position are not assessable on the LL view, and ventral contours are partly obscured.
> 7. Trachea and bronchi: The visible tracheal lumen is patent without focal narrowing. The carina and proximal main bronchi are partly seen without gross displacement; overlap limits detailed assessment.
> 8. Esophagus: Not separately identified; no visible gas dilation or radiopaque foreign body along its expected course. Nonvisualization does not exclude disease.
> 9. Cardiac silhouette: The visible dorsal contour is smooth; the ventral border blends with adjacent opacity, preventing reliable assessment of overall size, shape, position and sternal contact.
> 10. Vessels: No gross enlargement of the visible hilar vessels; individual pulmonary arteries and veins and most great-vessel margins cannot be reliably assessed.
> 11. Lungs: Aerated lung is predominantly dorsal, with reduced ventral expansion and mild bronchovascular prominence, favoring compressive atelectasis. No discrete nodule or focal consolidation is visible in the aerated portions; obscured lung is not assessable.
> 12. Incidental findings and devices: Mild costal cartilage mineralization. Thin linear opacities over the cranial thorax are of uncertain origin; no definite implanted device is identified.
> Impression: Ventral pleural effusion with probable adjacent compressive atelectasis. The cause is not established on this single view, and cardiac size and the obscured lung cannot be assessed reliably.

**Opus · Q3 · 1 · LL · +**

> Feline thorax, single right/left lateral (LL) projection, no history; assessment limited to this image. 1. Technical: Head to the left. Exposure is adequate and the whole thorax plus cranial abdomen is included. Inspiration appears moderate; the caudodorsal lung reaches the diaphragm. Mild rotation is suggested by non-superimposed rib heads; this is uncertain. A single view limits lateralisation and conclusions. 2. Thoracic wall/soft tissues: No visible change in the subcutaneous tissues. A rounded gas lucency over the cranioventral thorax (ribs 2-4) most likely reflects axillary/forelimb skin-fold superimposition; an intrathoracic location cannot be excluded on one view (uncertain). 3. Skeleton: Ribs, sternebrae, vertebrae and scapulae show no visible fracture or lysis. Subtle lesions cannot be excluded because of superimposition. 4. Diaphragm/cranial abdomen: The dorsal crus is visible. The ventral diaphragmatic outline and costophrenic angle are effaced by fluid/soft-tissue opacity and cannot be assessed. The visible cranial abdomen (liver, gas-containing stomach/bowel) shows no visible change. 5. Pleural space: Diffuse ventral soft-tissue/fluid opacity is present. Lung lobes are retracted dorsally and caudally with rounded, scalloped margins, and pleural fissure lines are seen. This is consistent with moderate-to-marked pleural effusion; the fluid type cannot be determined radiographically (moderate confidence). 6. Mediastinum: Homogeneous soft-tissue opacity fills the cranial thorax with no aerated cranial lung lobe visible. This suggests a cranial mediastinal mass, but marked effusion alone may mimic it (moderate uncertainty). Sternal and tracheobronchial lymph nodes cannot be assessed because of effacement. 7. Trachea: Marked dorsal displacement, running nearly parallel to the spine, with the carina displaced dorsocaudally (~T7-8). The lumen is visible without obvious focal narrowing. Linear parallel radiopaque lines along the cervical and cranial thoracic tracheal region may represent an endotracheal or other tube; this is uncertain. 8. Esophagus: Not distinctly visualised and no gas dilation is seen. Cannot be assessed within the cranial mediastinal opacity. 9. Cardiac silhouette: Border effaced by pleural fluid/mass; size, shape and contact surfaces cannot be assessed. 10. Great vessels/pulmonary vessels: Aorta, caudal vena cava and lobar vessels are poorly delineated and not assessable. A few caudal lobar vessels are visible and not obviously enlarged (low confidence). 11. Lungs: Volume is reduced owing to compression or retraction. Aerated caudodorsal lung shows a mild bronchointerstitial opacity, likely partly from compression/atelectasis; concurrent pulmonary disease cannot be excluded. No discrete nodule is seen in the aerated lung. Masses within the effaced regions cannot be excluded. 12. Incidental/devices: A thin linear radiopaque structure crosses the scapular/cervical region obliquely, likely an external line, lead or catheter (uncertain). Possible tracheal tube as noted in 7. IMPRESSION: Moderate-to-marked pleural effusion with marked dorsal tracheal displacement and cranial thoracic soft-tissue opacity, highly suspicious for a cranial mediastinal mass (e.g. lymphoma or thymoma) with secondary effusion. Effusion alone is less likely but possible. Heart, mediastinal lymph nodes and ventral diaphragm are not assessable, and nonvisualisation does not exclude disease. Recommend thoracocentesis with fluid analysis/cytology, repeat orthogonal radiographs after drainage, and thoracic ultrasound with sampling of any mass, or CT.

**GPT · Q3 · 1 · DV · -**

> 1. Technique: Single DV projection includes the thoracic inlet through both costophrenic angles; mild obliquity and asymmetric forelimb positioning. Exposure is diagnostic and lung expansion is adequate; the exact respiratory phase is uncertain.
> 2. Thoracic wall and soft tissues: No visible focal swelling, mass effect or subcutaneous gas in the included tissues on this DV view.
> 3. Bones: No visible displaced fracture or aggressive lesion in the ribs, vertebrae or included shoulder girdle; the sternum is not separately assessable because of spinal superimposition.
> 4. Diaphragm and cranial abdomen: Diaphragmatic contour is continuous and costophrenic angles are sharp on DV; no visible abnormality in the limited cranial abdomen.
> 5. Pleura: No visible widened fissures, lung-margin retraction or peripheral pleural gas on DV; no visible effusion or pneumothorax.
> 6. Mediastinum: No convincing widening, displacement or focal contour bulge on DV; lymph nodes are not individually resolved.
> 7. Trachea and major bronchi: No gross deviation or narrowing of the visible tracheal air column; the carina and main bronchi are not fully assessable on DV because of superimposition.
> 8. Esophagus: No visible gas or fluid dilation or adjacent mass effect; the nondistended esophagus is not separately resolved on DV.
> 9. Heart: Smooth, mildly leftward cardiac silhouette without convincing enlargement or focal bulging on DV; sternal and diaphragmatic contact cannot be reliably assessed on this view.
> 10. Vessels: Visible caudal pulmonary vessels taper without obvious enlargement; arterial–venous comparison and great-vessel assessment are limited by superimposition.
> 11. Lungs: Adequate aeration with mild bilateral perihilar bronchial prominence. The left cranial field is slightly more opaque on DV, where soft tissues overlap; a true focal opacity cannot be confirmed. No definite lobar consolidation or discrete mass.
> 12. Incidental findings and devices: No visible implanted device or other definite incidental finding in the included field.
> Impression: Mild nonspecific bronchial prominence and equivocal left cranial opacity, possibly projectional. No visible pleural disease or convincing cardiac enlargement. Nonvisualization on this single DV view does not exclude disease.

**Opus · Q3 · 1 · DV · ?**

> Feline thorax, single DV projection, no history. One view only, so lesion localisation, cardiac size and pleural assessment are limited. Patient left is assumed on image right, based on gastric fundic gas.
> 
> 1. Technical: The forelimbs are extended asymmetrically, with the right limb more flexed. The spine is roughly superimposed on the sternum, with mild rotation possible. Inspiration appears moderate to good, with the caudal lungs extending to about rib 10-11. Exposure is adequate for the caudal thorax. The cranial thorax is relatively underpenetrated and superimposed by the scapulae and limb soft tissues. The thoracic inlet to cranial abdomen is included. Uncertainty: moderate.
> 
> 2. Thoracic wall and soft tissues: Wall contour is symmetric, with no swelling, gas or mineralisation. No visible change.
> 
> 3. Skeleton: Ribs, visible vertebrae, scapulae and humeri show no fracture, lysis or proliferation. The sternum is superimposed on the spine and cannot be assessed. No visible change, except the sternum is not assessable.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is smooth and symmetric, and the costophrenic angles are sharp. There is a normal gastric gas bubble on the left. No visible change.
> 
> 5. Pleural space: No distinct fissure lines or lung margin retraction are seen caudally. In the cranial and mid thorax, the lung margins cannot be traced against the chest wall because of soft tissue opacity. Effusion, particularly cranial or mediastinal, cannot be excluded. Not assessable cranially; no visible change caudally.
> 
> 6. Mediastinum: A wide soft tissue opacity fills the cranial thorax from the inlet to about T5-T6, with no visible cranial lung lobe aeration. It continues as a broad band along the midline and left side. This could represent a cranial mediastinal mass (e.g. lymphoma or thymoma), mediastinal or pleural fluid, or superimposition and normal fat. Lymph nodes are not separately identifiable. Uncertainty: high. Equivocal or possible abnormality.
> 
> 7. Trachea, carina and main bronchi: Not discernible on DV against the spine and the mediastinal opacity. Not assessable.
> 
> 8. Esophagus: Not visualised. No gas or mineral is seen along its expected course. Not assessable; this does not exclude disease.
> 
> 9. Cardiac silhouette: The margins are poorly defined. A left-sided mid-thoracic soft tissue opacity merges with the cranial opacity, and the cardiac border is effaced. Size, shape and position are not reliably assessable. Border effacement raises concern for adjacent fluid or a mass.
> 
> 10. Great vessels and pulmonary vessels: The caudal lobar arteries and veins are visible in the caudal lungs, appear similar in size and are not enlarged. The cranial vessels and aorta are not visible. No visible change caudally; not assessable cranially.
> 
> 11. Lungs: The caudal lung lobes are well aerated. There is a mild increase in bronchial and interstitial markings, with a few linear or ring-like airway walls in the caudal lobes. This may be a mild bronchial pattern (e.g. feline lower airway disease) or within normal variation. Cranial and middle lung fields are not evaluable because of the soft tissue opacity. No discrete nodule is seen in the visible lung. Uncertainty: moderate to high.
> 
> 12. Incidental findings and devices: None.
> 
> IMPRESSION: (1) Cranial to mid thoracic soft tissue opacity with no visible cranial lung aeration and an indistinct cardiac silhouette. This is suspicious for a cranial mediastinal mass and/or pleural or mediastinal effusion, but projection and superimposition limitations apply. (2) Possible mild bronchial pattern in the caudal lungs. (3) Cardiac size, trachea and esophagus are not assessable. Recommend right and left lateral views and thoracic ultrasound to evaluate for effusion or a mediastinal mass, with sampling if confirmed.

**GPT · Q3 · 2 · LL · +**

> 1. Technique — Single left lateral (LL) view with mild obliquity (paired ribs are offset) and shoulder overlap at the thoracic inlet. Exposure is adequate; the thorax and part of the cranial abdomen are included. Inspiratory phase is uncertain because ventral lung expansion is reduced.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the cranial wall is partly obscured by the shoulders on LL.
> 3. Bones — No visible displaced fracture or aggressive lesion in the ribs, sternum, vertebrae, or included shoulder girdle; overlap limits assessment for subtle lesions.
> 4. Diaphragm and cranial abdomen — The dorsal diaphragmatic contour is visible; the ventral contour and costophrenic recesses are obscured by soft-tissue opacity. No gross change in the limited cranial abdomen.
> 5. Pleura — Ventral soft-tissue opacity separates rounded, retracted lung margins from the chest wall, consistent with pleural effusion. Fissures are not well delineated; side and volume cannot be reliably determined on LL. No visible pleural gas.
> 6. Mediastinum — Ventral mediastinal contours are obscured, and width and lateral position cannot be judged on LL. No discrete enlarged lymph node is visible; lymphadenopathy is not excluded.
> 7. Trachea and bronchi — The visible tracheal lumen is patent without focal narrowing. The carina and main bronchi are only partly defined by superimposition.
> 8. Esophagus — No visible esophageal dilation or radiopaque foreign body; the nondistended esophagus and adjacent soft tissues are not separately assessable.
> 9. Heart — Ventral cardiac margins blend with pleural opacity; size, shape, position, and sternal or diaphragmatic contact cannot be assessed reliably.
> 10. Vessels — Visible caudodorsal vessels show no gross enlargement; the great vessels and most pulmonary arterial and venous segments are not separately assessable.
> 11. Lungs — Aeration is relatively preserved dorsocaudally; ventral lung volume is reduced with increased opacity, favoring compressive atelectasis. No discrete mass or marked bronchial pattern is visible in the aerated lung; underlying disease in obscured regions is not excluded.
> 12. Incidental findings and devices — Thin linear densities over the cranial thorax are likely projection artifacts; no definite implanted device is identified.
> 
> Impression — Pleural effusion with ventral compressive atelectasis. The cause is not established on this single view, which obscures the cardiac silhouette and portions of the mediastinum and lungs.

**Opus · Q3 · 2 · LL · +**

> Feline thorax, single right/left lateral (LL) projection; no history. Findings are limited by the single view: no orthogonal view, so laterality and some lesions cannot be assessed.
> 1. Technical: Mild rotation suggested by non-superimposed rib heads and costochondral junctions, uncertain. Inspiration appears adequate, judged by dorsocaudal lung extent. Exposure is acceptable. The field includes the caudal cervical region to the cranial abdomen.
> 2. Thoracic wall and soft tissues: No visible change. No subcutaneous gas or mass is seen.
> 3. Skeleton: No visible fracture or lytic or productive lesion in the ribs, sternebrae, vertebrae or scapulae. Subtle lesions cannot be excluded because of superimposition.
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic crura are visible. The ventral diaphragm and cupula are effaced by thoracic fluid opacity, so they are not assessable. Gas-containing stomach and bowel are visible caudally. The liver margins are partly obscured.
> 5. Pleural space (abnormal): Diffuse soft-tissue/fluid opacity fills the ventral and cranial thorax. Lung lobes are retracted dorsocaudally from the sternum and thoracic wall with rounded, scalloped margins. Interlobar fissure-like lucent/opaque interfaces are seen caudoventrally. This is consistent with moderate to marked pleural effusion; confidence is high.
> 6. Mediastinum: The cranial mediastinum is diffusely soft-tissue opaque and its width cannot be separated from fluid. A cranial mediastinal mass, such as lymphoma or thymoma, cannot be excluded and is possible given the dorsal tracheal displacement. Sternal and tracheobronchial lymph nodes are not assessable.
> 7. Trachea: Dorsally displaced and nearly parallel to the spine, with the carina displaced caudally (about the 6th–7th intercostal space). The lumen is gas-filled without visible narrowing. A thin linear radiopaque line runs along the trachea, possibly a tube or catheter marker; its nature is uncertain. Main bronchi are only partly visible.
> 8. Esophagus: Not distinguishable, so not assessable. No gas-dilated esophagus is clearly seen. A rounded gas lucency in the cranioventral thorax most likely represents a partially aerated, retracted cranial lung lobe within fluid; esophageal gas is less likely; uncertain.
> 9. Cardiac silhouette: Completely effaced by pleural fluid, so not assessable. Size, shape and position cannot be determined.
> 10. Vessels: The aorta, caudal vena cava and pulmonary arteries and veins are not assessable because of effusion and lung retraction.
> 11. Lungs: Reduced aerated volume from passive atelectasis. The caudodorsal lung shows increased interstitial and bronchial opacity, likely compressive or retraction-related. Primary disease is not excluded. The caudoventral lobe is partially collapsed with air bronchograms. No discrete nodule is identified, but nodules or masses could be hidden within the fluid, so nonvisualization does not exclude them.
> 12. Devices and incidental findings: A thin radiopaque linear wire or line crosses the cranial thorax and scapular region, likely an external line, ECG lead or catheter; it is not further characterized. A linear line is also seen along the trachea, as noted in item 7.
> Impression: Moderate to marked pleural effusion with lung lobe retraction and partial atelectasis. Dorsal tracheal displacement raises concern for a concurrent cranial mediastinal mass, which cannot be confirmed or excluded on this view. The cardiac silhouette and mediastinal structures are not assessable. Recommend thoracocentesis with fluid analysis, then repeat orthogonal radiographs and/or thoracic ultrasound or echocardiography to evaluate the heart, a possible mediastinal mass and the lungs.

**GPT · Q3 · 2 · DV · -**

> 1. Technique: Single DV view includes the thoracic inlet through the costophrenic angles and a small portion of cranial abdomen; mild positioning asymmetry, adequate inspiration and exposure, with shoulder overlap at the inlet.
> 2. Thoracic wall and soft tissues: Visible contours are smooth, without focal swelling or subcutaneous gas; deep ventral tissues are superimposed on this view.
> 3. Skeleton: No visible acute abnormality of the ribs, thoracic vertebrae or included shoulder girdle; mild caudal thoracic vertebral spurring. The sternum is largely superimposed on the spine and not reliably assessed.
> 4. Diaphragm and cranial abdomen: Diaphragmatic contour is smooth and costophrenic angles are sharp; a small gastric gas pocket is visible. The remainder of the abdomen is outside the field or incompletely assessed.
> 5. Pleural space: No visible fissure widening, peripheral lung retraction or costophrenic blunting to suggest pleural fluid or gas; trace collections cannot be excluded on one view.
> 6. Mediastinum: No definite widening, displacement or focal contour bulge; the cranial margin is partly obscured by superimposition. No enlarged nodes are visible, but individual nodes are not resolved.
> 7. Trachea and main bronchi: The visible tracheal air column is near midline without obvious focal narrowing; the carina and main bronchial lumina are not sharply delineated.
> 8. Esophagus: No visible gas or soft-tissue distension along the expected course; the esophageal wall is not separately assessable.
> 9. Cardiac silhouette: No convincing enlargement or focal bulge, with the apex directed leftward; adjacent left cranial opacity partly obscures the margin. Sternal and diaphragmatic contact cannot be assessed reliably on DV alone.
> 10. Great and pulmonary vessels: No gross great-vessel contour enlargement; visible caudal pulmonary vessels are not clearly enlarged, but arterial and venous calibers cannot be compared reliably throughout.
> 11. Lungs: Overall volume is preserved. Left cranial lung opacity blends with the cardiac and mediastinal silhouette; superimposition or atelectasis is possible, and focal airspace disease cannot be excluded. Mild perihilar bronchial prominence is nonspecific; no discrete pulmonary nodule is visible.
> 12. Incidental findings and devices: Costal cartilage mineralization is visible; no implanted device is seen within the field.
> Impression: Asymmetric left cranial thoracic opacity, indeterminate on this single DV view. No visible pleural effusion, pneumothorax or convincing cardiomegaly. Nonvisualization does not exclude disease.

**Opus · Q3 · 2 · DV · -**

> Feline thorax, single DV projection, no history. Findings are limited by the single view; nonvisualization does not exclude disease.
> 
> 1. Technical: Adequate exposure. Minimal rotation: sternum and spine are largely superimposed and the ribs look symmetric. Moderate inspiration, with lungs extending to about the 11th–12th intercostal space. The field includes the thoracic inlet, both shoulders and the cranial abdomen. The right forelimb is flexed, and the scapulae and muscles overlie the cranial thorax, limiting cranial assessment. Uncertainty: low.
> 
> 2. Thoracic wall and soft tissues: Symmetric, with no swelling, gas or mineral. No visible change. Uncertainty: low.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: Ribs are intact and symmetric, and the vertebral column is aligned. Sternebrae cannot be assessed because the spine is superimposed. Shoulders and humeri show no visible change. Uncertainty: low for ribs; the sternum is not assessable.
> 
> 4. Diaphragm, costophrenic angles and cranial abdomen: Smooth, symmetric diaphragmatic cupula with sharp costophrenic angles. Gas is present in the stomach on the left side, and abdominal fat gives good serosal detail. No visible change. Uncertainty: low.
> 
> 5. Pleural space: Lung margins reach the chest wall and there is no retraction, fissure lines or free gas. No visible change. Small effusion or small pneumothorax cannot be excluded on a single DV. Uncertainty: low to moderate.
> 
> 6. Mediastinum: Midline. The cranial mediastinum is not assessable because of limb, scapular and spinal superimposition. No discrete mass margin or shift is seen. Lymph nodes are not assessable. Uncertainty: moderate.
> 
> 7. Trachea, carina and main bronchi: The trachea is superimposed on the spine and is largely not assessable. The carina is not clearly identified. Uncertainty: high.
> 
> 8. Esophagus: Not visualized, with no gas or mineral seen. Not assessable. Uncertainty: high.
> 
> 9. Cardiac silhouette: Located in the mid-thorax, roughly ribs 5–9, near midline. Margins are poorly defined because of superimposition and fat. There is no gross enlargement or valentine shape. Size and shape cannot be reliably assessed on this single DV. Uncertainty: moderate to high.
> 
> 10. Great vessels and pulmonary vessels: The caudal lobar vessels are partly seen and do not appear grossly enlarged or tortuous. The aorta, vena cava and cranial lobar vessels are not assessable. Uncertainty: moderate.
> 
> 11. Lungs: Volume is adequate and symmetric. The cranial fields are not assessable because of superimposition. The caudal lung fields show mild diffuse linear and ring-type bronchial markings, possibly with mild interstitial opacity. This is a possible mild bronchial or bronchointerstitial pattern, which in a cat raises consideration of lower airway disease. It may also be within normal or age-related limits, or exaggerated by exposure. No alveolar pattern and no focal nodule or mass is seen. Uncertainty: moderate.
> 
> 12. Incidental findings and devices: No devices or foreign material. No other visible incidental change.
> 
> Impression: Equivocal mild bronchial to bronchointerstitial pattern in the caudal lungs; feline lower airway disease is possible but unconfirmed. No pleural, diaphragmatic or skeletal abnormality is visible. Cardiac size, cranial mediastinum, trachea and esophagus are not reliably assessable on this single DV. Recommend right and left lateral projections, correlated with clinical signs.

**GPT · Q3 · 3 · LL · +**

> 1. Technique — Single left lateral projection with mild rotation and forelimb overlap of the cranial thorax; inflation and exposure are adequate, and the thorax and part of the cranial abdomen are included.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the cranial wall is partly obscured by the forelimbs.
> 3. Bones — No visible displaced fracture or destructive lesion of the ribs, sternum, vertebrae or included shoulder girdle; overlap limits detection of subtle lesions.
> 4. Diaphragm and cranial abdomen — Dorsal diaphragmatic contour is distinct; the ventral contour and ventral costophrenic recess are partly obscured. No gross change is visible in the included cranial abdomen.
> 5. Pleural space — Ventral soft-tissue opacity separates rounded lung margins from the chest wall, consistent with pleural effusion; no definite fissure lines or pleural gas are visible.
> 6. Mediastinum — No discrete mass contour is visible; mediastinal width and lateral position are not assessable on this projection. No enlarged nodes are distinguishable.
> 7. Trachea and main bronchi — The visible tracheal lumen is patent without focal narrowing; the carina and main bronchi are incompletely delineated.
> 8. Esophagus — No visible gas or dilation to outline the esophagus; the esophageal wall and adjacent soft tissues cannot be assessed separately.
> 9. Cardiac silhouette — The visible portion projects in the expected midventral position; border effacement limits assessment of size, shape and sternal contact.
> 10. Great and pulmonary vessels — No gross enlargement of the visible caudal pulmonary vessels; artery–vein comparison and assessment of the great vessels are limited by superimposition.
> 11. Lungs — Reduced ventral aeration with rounded margins suggests compressive atelectasis; mild bronchial markings are visible in the aerated caudal lung. No discrete nodule or mass is visible in the aerated lung; the obscured ventral lung cannot be assessed for focal lesions.
> 12. Incidental findings and devices — Faint linear opacities project over the cranial thorax and may be external artifacts; no definite implanted device is identified.
> Impression — Pleural effusion with probable ventral compressive atelectasis. Cardiac size and the underlying ventral lung are incompletely assessed; nonvisualization does not exclude disease.

**Opus · Q3 · 3 · LL · !**

> max_tokens, ответ исключён

**GPT · Q3 · 3 · DV · -**

> 1. Technique: Single DV view includes the thoracic inlet through the costophrenic angles and a small portion of cranial abdomen. Mild obliquity and asymmetric forelimb positioning; lungs are adequately inflated. Exposure is diagnostic, though grain and shoulder overlap limit cranial detail.
> 2. Thoracic wall and soft tissues: No visible focal swelling, subcutaneous gas, or chest wall defect on DV.
> 3. Bones: No displaced fracture or aggressive lesion in the visible ribs, vertebrae, or shoulder girdle; mild vertebral marginal spurring. Sternum is largely superimposed and not reliably assessed.
> 4. Diaphragm and cranial abdomen: Visible diaphragmatic contour is smooth and costophrenic angles are not blunted. Small gastric gas pocket; the remainder of the cranial abdomen is only partly included.
> 5. Pleural space: Aerated peripheral lung extends to the chest wall without convincing retraction, widened fissures, or pleural fluid on DV.
> 6. Mediastinum: No definite widening, displacement, or discrete mass contour; the left cranial margin blends with adjacent opacity. Individual lymph nodes are not resolved.
> 7. Trachea and bronchi: Visible tracheal air column is near midline without gross narrowing; the carina and main bronchi are not consistently delineated.
> 8. Esophagus: No visible gas or soft-tissue distension along its expected course; the nondistended esophagus and its wall are not assessable.
> 9. Heart: Silhouette is broadly central and not clearly enlarged where defined. The left cranial border blends with adjacent opacity; sternal contact is not assessable on DV.
> 10. Vessels: Visible caudal pulmonary vessels taper without convincing enlargement. Cranial pulmonary vessels and great-vessel margins are incompletely resolved.
> 11. Lungs: Asymmetric increased soft-tissue opacity in the presumed left cranial lung, partially effacing the adjacent cardiac and mediastinal margins. Mild bronchial markings elsewhere, without a discrete nodule. Focal atelectasis or consolidation is possible; lobar localization and volume loss cannot be confirmed on this view.
> 12. Incidental findings and devices: Mild mineralization of several costal cartilages; no internal device visible.
> 
> Impression: Asymmetric presumed left cranial pulmonary opacity, possibly atelectasis or consolidation; positioning and superimposition may contribute. No visible pleural effusion or pneumothorax. A lateral view would help localize the opacity. Nonvisualization on this single view does not exclude disease.

**Opus · Q3 · 3 · DV · -**

> Feline thorax, single DV projection, no history. Assessment is limited by the lack of an orthogonal view. Patient left is presumed to be image right, based on gastric gas position.
> 
> 1. Technical: Mild rotation is possible; the spine is near midline but the forelimbs are asymmetric (right flexed, left extended), and the scapulae and forelimb soft tissues overlie the cranial thorax. Inspiration appears adequate to deep. Exposure is acceptable caudally but the cranial thorax is relatively underpenetrated and superimposed. The field of view includes the thoracic inlet to the cranial abdomen; lateral body wall margins are included. Moderate overall uncertainty.
> 
> 2. Thoracic wall and soft tissues: Moderate to abundant subcutaneous and body-wall fat, symmetric. No swelling, gas or mineralization visible. No visible change.
> 
> 3. Ribs, sternum, vertebrae, shoulder girdle: Ribs are symmetric and intact as seen. Vertebrae are aligned with no visible lysis or proliferation. Shoulders and scapulae have no visible change. The sternum is superimposed on the spine and cannot be assessed. Subtle fractures cannot be excluded on one view.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is visible bilaterally. The cupula is positioned caudally, around T12–13, with mildly flattened margins and visible costal attachments, possibly reflecting deep inspiration or mild hyperinflation. Costophrenic angles are sharp. The cranial abdomen shows gas in the gastric fundus on the left and abundant fat, with no visible change. The degree of flattening is uncertain on a single view.
> 
> 5. Pleural space: Caudal lung margins reach the thoracic wall and costophrenic angles are sharp, with no visible caudal fissure lines or retraction. The cranial thorax is not reliably assessable because of superimposition and opacity. A small volume of effusion or pneumothorax cannot be excluded.
> 
> 6. Mediastinum: Width appears within normal limits for a fat-bodied cat and the mediastinum is midline. The cranial mediastinum is not clearly assessable owing to overlap. Sternal and tracheobronchial lymph nodes are not assessable on DV. Nonvisualization does not exclude lymphadenopathy.
> 
> 7. Trachea, carina and main bronchi: The trachea is superimposed on the spine and the carina and main bronchi are not clearly identified. Not assessable.
> 
> 8. Esophagus: Not visualized, with no visible gas or mineral. Not assessable; this does not exclude disease.
> 
> 9. Cardiac silhouette: Borders are poorly defined and partly effaced or superimposed on the spine and mediastinum. No obvious enlargement or valentine shape is seen. Size and shape cannot be reliably assessed on this view, so uncertainty is high.
> 
> 10. Great vessels and pulmonary vessels: Caudal lobar arteries and veins are faintly visible and are not obviously enlarged or tortuous. The aorta, caudal vena cava and cranial lobar vessels are not assessable.
> 
> 11. Lungs: Lung volume appears normal to mildly increased. The caudal lung fields show a mild to moderate diffuse bronchial to bronchointerstitial pattern, with prominent airway walls and linear and ring markings, most evident in both caudal lobes. The cranial and middle thorax shows increased soft-tissue opacity that is largely attributable to superimposition of the scapulae, forelimb soft tissues and exposure, so it is not clearly assessable. No focal mass or nodule is identified, but small lesions cannot be excluded.
> 
> 12. Incidental and devices: No devices or foreign material are visible. Abundant body fat is noted.
> 
> Impression: The main finding is a mild to moderate bronchial/bronchointerstitial pattern with possible mild hyperinflation and caudal diaphragmatic flattening. This is most consistent with lower airway disease (e.g., feline asthma or chronic bronchitis); infectious or parasitic bronchitis is a differential. The cardiac silhouette, cranial thorax, trachea and mediastinum are not adequately assessable, and no other change is visible. Right lateral and left lateral views are recommended, with clinical correlation.

### Case-012

**GPT · Q1 · 1 · LL · +**

> Pleural space: Ventral soft-tissue opacity with rounded, retracted lung margins and partial obscuration of the cardiac silhouette supports pleural effusion. No pleural gas is visible; side predominance cannot be assessed on this single left lateral view.
> Impression: Moderate pleural effusion.

**Opus · Q1 · 1 · LL · +**

> Pleural space: Visible abnormality. A soft tissue/fluid opacity fills the ventral thorax and silhouettes with the cardiac silhouette and diaphragm, so the heart borders are not seen. The lung lobes appear retracted dorsally from the sternum, with rounded, scalloped ventral margins, and probable interlobar fissure lines are present. These signs are consistent with moderate pleural effusion (moderate confidence). The fluid type cannot be determined radiographically. Pleural or mediastinal mass, hernia or other contents hidden by the fluid cannot be assessed and are not excluded. No free gas or lung margin separated from the thoracic wall dorsally is seen, so there is no visible pneumothorax (limited confidence on a single lateral view).
> 
> Impression: Radiographic signs most consistent with moderate pleural effusion, which limits assessment of the heart and ventral thoracic structures. Further evaluation is recommended: thoracic ultrasound and/or thoracocentesis with fluid analysis, plus an orthogonal (DV/VD) view if the patient is stable.

**GPT · Q1 · 1 · VD · +**

> Pleural space: Thin peripheral soft-tissue bands and mild rounding and retraction of the caudolateral lung margins, greater on the left, suggest a small bilateral pleural effusion. No pleural gas is visible; trace gas and the full extent of fluid cannot be reliably assessed on this single VD view.
> Impression: Suspected small bilateral pleural effusion, greater on the left.

**Opus · Q1 · 1 · VD · +**

> Technique: Single VD projection; marker &#x27;D&#x27; on image right. The cranial thorax is rotated or obliqued, with spinal curvature. Without an orthogonal view, assessment of pleural fluid volume and distribution is limited.
> 
> Pleural space, image-right hemithorax: Visible abnormality. Aerated lung shows vascular markings. Lobar margins appear rounded and separated from the lateral thoracic wall and caudal mediastinum by a soft-tissue-opaque band. Interpretation: likely pleural effusion with lung lobe retraction. Uncertainty: moderate; obliquity and superimposed soft tissue may mimic this.
> 
> Pleural space, image-left hemithorax: Visible abnormality. Much of the hemithorax is homogeneously soft-tissue opaque, with loss of lung margins. The diaphragmatic and cardiac borders are effaced. Irregular, possibly tubular gas lucencies are present caudally. Interpretation: marked pleural fluid is most likely. A pleural space mass or diaphragmatic hernia with gas-containing viscera cannot be excluded. Uncertainty: high; the gas pattern cannot be reliably classified as lung versus bowel on this view.
> 
> Pneumothorax: No visible free pleural gas. Assessment is limited by the single, rotated projection.
> 
> Cardiac silhouette and mediastinum: Not assessable. Borders are effaced by adjacent soft-tissue opacity. Nonvisualization does not exclude cardiac disease or a mediastinal mass.
> 
> Diaphragm: Image-right cupula is partially visible. Image-left cupula is not assessable because its outline is lost. Diaphragmatic integrity cannot be confirmed.
> 
> Impression: Bilateral, asymmetric pleural space soft-tissue/fluid opacity, worse on the image-left side, with lung lobe retraction. Findings are most consistent with pleural effusion. Diaphragmatic hernia or a pleural/mediastinal mass is a differential, given the effaced left diaphragm and heart and the caudal gas lucencies. Recommend a lateral projection, ideally after thoracocentesis, and thoracic ultrasound.

**GPT · Q1 · 2 · LL · +**

> Pleural space: Ventral soft-tissue opacity outlines rounded, retracted lung margins and partially obscures the cardiac silhouette, consistent with pleural fluid. No pleural gas is visible; this single LL view cannot establish laterality or exclude a small pneumothorax.
> Impression: Moderate pleural effusion.

**Opus · Q1 · 2 · LL · +**

> Pleural space – fluid: Visible abnormality. A homogeneous soft-tissue/fluid opacity fills the ventral thorax and effaces the cardiac silhouette and the ventral diaphragmatic outline. The lung lobes are retracted dorsally from the sternum, with rounded, scalloped ventral margins and widened interlobar fissure-like lines in the caudoventral thorax. This is most consistent with moderate pleural effusion. Uncertainty is moderate: on a single lateral view, a ventral mediastinal or cranial mass, or marked cardiomegaly, cannot be fully separated from fluid or excluded beneath it. The fluid type cannot be determined.
> Pleural space – gas: No visible change. Lung markings extend to the dorsal thoracic wall, and no free gas lucency or dorsal lung retraction is seen. Pneumothorax is unlikely, but a small volume cannot be excluded on one projection.
> Pleural margins and thoracic wall: Unclear in the ventral thorax because structures there are effaced by the fluid opacity. No visible rib or chest wall change is seen elsewhere. Pleural nodules or masses cannot be assessed within the effusion.
> Impression: Findings are most consistent with moderate pleural effusion, causing dorsal lung retraction and obscuring the heart. Cardiac size and the cranial mediastinum cannot be assessed, so an underlying mass or cardiac disease cannot be excluded. No radiographic evidence of pneumothorax. Recommend orthogonal views (DV/VD), thoracic ultrasound, and thoracocentesis with fluid analysis; repeat radiographs after drainage would help assess the heart and mediastinum.

**GPT · Q1 · 2 · VD · ?**

> Pleural space: A thin left caudal fissure line and mild blunting of the costophrenic angles suggest scant pleural fluid. No visible peripheral gas or lung-margin retraction to suggest pneumothorax; trace fluid or gas cannot be excluded on this single VD view.
> Impression: Possible small-volume pleural effusion. No visible pneumothorax.

**Opus · Q1 · 2 · VD · +**

> Feline thorax, single VD view. Positioning: moderate rotation of the cranial thorax and neck, which limits symmetry assessment. The &#x27;D&#x27; marker is assumed to indicate patient right (image right); this is not verified. Pleural space, right hemithorax: lung is aerated to the costal margin with visible vascular markings and no visible pleural fissure lines, lobe retraction or extrapleural opacity. Interpretation: no visible pleural change; moderate confidence. Pleural space, left hemithorax: homogeneous soft tissue opacity fills the cranial and middle hemithorax and effaces the left cardiac border. The cardiac silhouette cannot be outlined. There are no air bronchograms, and aerated lung is reduced and confined mainly to the caudal region. Interpretation: abnormal. This is compatible with unilateral left pleural effusion, but a pleural or mediastinal mass, or consolidation or atelectasis of the left cranial lobe, cannot be differentiated on this view. Confidence is low to moderate. Mediastinum and cardiac silhouette: incompletely assessable because of border effacement and rotation. No definite mediastinal shift can be confirmed. Pneumothorax: no visible free gas or lung margin separated from the thoracic wall on this view. A small volume cannot be excluded with a single projection. Diaphragm and costophrenic angles: the right side is visible. The left caudal angle is partly obscured and unclear. Impression: unilateral left-sided soft tissue opacity effacing the cardiac silhouette, most suspicious for left pleural effusion. A mass or lung lobe consolidation remains a differential. The right pleural space shows no visible change. Nonvisualization of other findings does not exclude disease. Recommend orthogonal lateral views (ideally both laterals) and/or thoracic ultrasound, with thoracocentesis if fluid is confirmed.

**GPT · Q1 · 3 · LL · +**

> Pleural space (LL): Ventral soft-tissue opacity rounds and retracts the lung margins and partially obscures the cardiac silhouette, consistent with pleural fluid. No pleural gas is visible; a small pneumothorax cannot be excluded, and fluid laterality cannot be assessed on this view.
> Impression: Pleural effusion.

**Opus · Q1 · 3 · LL · +**

> Pleural space: Ventral thoracic soft-tissue/fluid opacity effaces the cardiac silhouette and ventral diaphragm. Ventral lung margins are rounded and scalloped, aerated lung appears retracted dorsally from the sternum, and possible interlobar fissure lines are present. Interpretation: visible abnormality, most consistent with moderate pleural effusion; fluid type cannot be determined. Uncertainty: moderate on a single lateral view; a ventral mediastinal or cranial thoracic mass, or pulmonary consolidation, cannot be excluded because they may be masked by the fluid. Pneumothorax: no visible evidence, as there is no lung–chest wall separation with free gas dorsally. This is no visible change, but limited sensitivity on one projection. Incidental: the abdomen is distended with reduced serosal detail, which could indicate concurrent peritoneal fluid; this is outside the requested region and unconfirmed. Impression: Findings are most consistent with moderate pleural effusion, which obscures the cardiac silhouette and ventral thorax. Underlying cardiac, mediastinal or pulmonary disease cannot be assessed. Recommend orthogonal views (DV/VD), preferably after thoracocentesis, plus thoracic ultrasound and fluid analysis.

**GPT · Q1 · 3 · VD · +**

> Pleural space (single VD view): Mild peripheral soft-tissue opacity and blunting of the caudolateral pleural recesses, more apparent on the left, suggest a small pleural effusion. No visible peripheral pleural gas; trace fluid or gas cannot be excluded on this view.
> Impression: Suspected small-volume pleural effusion, more apparent on the left.

**Opus · Q1 · 3 · VD · +**

> Technique: Single VD projection with a &#x27;D&#x27; side marker on the image right. Moderate rotation and curvature of the cervicothoracic spine limit symmetry assessment. Sides are described by image side.
> 
> Pleural space: Visible abnormality, moderate confidence. The image-left hemithorax has diffuse, homogeneous soft-tissue opacity that obscures the cardiac silhouette and the left diaphragmatic and cardiac margins, with poor visualization of lung and only patchy caudal gas lucency. In the image-right hemithorax, aerated lung appears retracted, with rounded, scalloped lobar margins along the cardiac and caudal border, and soft-tissue opacity separates lung from the thoracic wall and mediastinum. The cranial thorax is opaque bilaterally, with no clear cranial lung borders. This pattern is most consistent with bilateral, asymmetric pleural fluid that is worse on the image left. A pleural or mediastinal mass, lung lobe consolidation or collapse, or diaphragmatic hernia contributing to the image-left opacity cannot be excluded on this single view. Rotation may exaggerate the asymmetry. No pneumothorax is evident, but small volumes cannot be excluded on a single VD view. The nature of the fluid cannot be determined radiographically. Lung, cardiac and mediastinal evaluation are limited by the overlying opacity, so this is inability to assess rather than no visible change.
> 
> Impression: Findings are most consistent with moderate bilateral, asymmetric pleural effusion (worse on the image left), with rounded, retracted lung margins. An underlying mass, lung lobe disease or hernia cannot be excluded. Recommend thoracic ultrasound and thoracocentesis with fluid analysis if clinically appropriate. Repeat radiographs with orthogonal views after drainage are recommended for assessment of lungs, heart and mediastinum.

**GPT · Q3 · 1 · LL · +**

> 1. Technique: Single left lateral (LL) view includes the entire thorax and cranial abdomen. Exposure is adequate; mild rib non-superimposition indicates slight rotation. Lung expansion is reduced, so inspiratory phase is uncertain.
> 2. Thoracic wall/soft tissues: No visible focal swelling or subcutaneous gas; side localization is limited on LL.
> 3. Bones: No visible displaced fracture or aggressive lesion of the ribs, sternum, thoracic vertebrae or included shoulder girdle; superimposition limits detail.
> 4. Diaphragm/costophrenic angles/cranial abdomen: Dorsal diaphragmatic contour is intact where visible; ventral contour and costophrenic recesses are obscured. No gross change is visible in the included cranial abdomen, but organ detail is limited.
> 5. Pleural space: Ventral soft-tissue opacity separates rounded, retracted lung margins from the chest wall and extends into fissures, consistent with pleural effusion. No visible pleural gas; fluid laterality is not assessable on LL.
> 6. Mediastinum: No gross widening of the visible dorsal contour; ventral margins are obscured, transverse position is not assessable, and lymph nodes are not separately resolved.
> 7. Trachea/bronchi: Visible trachea is patent without focal narrowing or abrupt deviation; carina and main bronchi are only partly resolved.
> 8. Esophagus: No visible gas or fluid distension; the nondistended esophagus and adjacent soft tissues cannot be reliably assessed.
> 9. Cardiac silhouette: The ventral and caudal borders blend with pleural opacity; size, shape, exact position, and sternal and diaphragmatic contact cannot be reliably assessed.
> 10. Great vessels/pulmonary vessels: No gross enlargement of the visible dorsal aortic contour; pulmonary arteries and veins are incompletely traced, so caliber is not reliably assessable.
> 11. Lungs: Reduced aerated volume with ventral and caudoventral opacity and rounded lobar margins favors compressive atelectasis. No discrete mass or dominant airway pattern is visible in the aerated dorsal lung; underlying disease in obscured lung cannot be excluded.
> 12. Incidental findings/devices: Mild costal cartilage mineralization; no radiopaque device visible in the included field.
> 
> Impression: Moderate pleural effusion with probable compressive atelectasis. The cause is indeterminate on this single projection; cardiac size and the obscured lung cannot be assessed reliably.

**Opus · Q3 · 1 · LL · +**

> Feline thorax, single right/left lateral (LL) projection, no history; assessment limited to this one view.
> 
> 1. Technical: whole-body field, not centred or collimated on the thorax. Forelimbs are not drawn cranially, so the cranial thorax is superimposed by limb and shoulder soft tissue. The neck is flexed. Exposure is adequate for bone and the dorsal lung. Inspiration appears moderate, though lung volume looks reduced. Rotation cannot be fully assessed without an orthogonal view. Overall: diagnostic but limited.
> 2. Thoracic wall and soft tissues: no visible change in contour, swelling, gas or mineral. Moderate subcutaneous and abdominal fat. Low uncertainty.
> 3. Bones: no visible change in ribs, sternebrae or thoracic and lumbar vertebrae; no fracture or lysis seen. The cervical spine is flexed and superimposed. The shoulder girdle is overlapped and not fully assessable.
> 4. Diaphragm and cranial abdomen: the ventral diaphragmatic contour is effaced and only partly assessable; the dorsal crura are visible. Costophrenic angles are not separately assessable on a lateral view. The stomach contains gas and ingesta. Serosal detail in the cranial abdomen is moderate. The liver is not clearly enlarged. Moderate uncertainty.
> 5. Pleural space: abnormal. Ventral and caudoventral soft-tissue opacity separates the lung lobes from the sternum. Lung margins are rounded and scalloped, with interlobar fissure lines. These features suggest pleural effusion (moderate volume). An alternative is ventral lung consolidation or collapse, but the retraction pattern favours fluid. Moderate uncertainty; a DV/VD view or ultrasound is needed.
> 6. Mediastinum: the cranioventral mediastinum is obscured by fluid opacity and limb overlap, so it is not assessable. A cranial mediastinal mass or lymphadenopathy cannot be excluded. Sternal and tracheobronchial lymph nodes are not assessable.
> 7. Trachea: partly visible. Its course appears dorsally positioned without obvious displacement or narrowing. Carina and main bronchi are poorly seen due to superimposition. Unclear.
> 8. Oesophagus: no visible gas or dilation; otherwise not assessable.
> 9. Cardiac silhouette: borders are effaced by surrounding fluid opacity. Size, shape and position are not assessable. Nonvisualisation does not exclude cardiomegaly.
> 10. Vessels: the caudal vena cava and aorta are partly visible but not reliably assessable. Pulmonary arteries and veins are not assessable for size.
> 11. Lungs: volume is reduced. The dorsal lung is aerated with a mild to moderate bronchial/bronchointerstitial pattern; this is equivocal, given possible compression or underinflation. Ventral lung is not assessable. No discrete nodule or mass is identified in the visible lung; this does not exclude one.
> 12. Incidental findings and devices: no devices are seen. Gas in the stomach and intestines.
> 
> Impression: findings are most consistent with moderate pleural effusion, with ventral lung retraction and effacement of the cardiac and mediastinal silhouettes. A possible mild bronchial pattern in the dorsal lung is equivocal. Cardiac size, the cranial mediastinum (mass or lymphadenopathy) and the ventral lung are not assessable. Recommend an orthogonal (DV) view, thoracic ultrasound and, if fluid is confirmed, thoracocentesis with fluid analysis followed by repeat radiographs.

**GPT · Q3 · 1 · VD · ?**

> 1. Technique — Single VD view includes the entire thorax and cranial abdomen. Mild rotation and scapular overlap limit the cranial thorax; inspiration and exposure are adequate for survey.
> 2. Thoracic wall and soft tissues — No visible focal swelling, subcutaneous gas, or chest wall defect on this view.
> 3. Skeleton — No visible displaced fracture or destructive lesion in the ribs, vertebrae, or included shoulder girdle; the sternum is not separately assessable because of superimposition.
> 4. Diaphragm and cranial abdomen — Diaphragmatic outline is identifiable without a gross defect; the left costophrenic angle is mildly indistinct. No gross abnormality in the included cranial abdomen, which is only partly imaged.
> 5. Pleural space — A faint left caudolateral linear opacity and slight peripheral soft-tissue opacity could reflect a fissure or trace pleural fluid. No definite lung retraction or visible pneumothorax.
> 6. Mediastinum — No gross widening, displacement, or discrete mass contour; cranial margins are partly obscured and lymph nodes are not separately assessable.
> 7. Trachea and bronchi — The visible tracheal air column shows no abrupt deviation or focal narrowing; the carina and main bronchi are not clearly resolved.
> 8. Esophagus — No visible gas or soft-tissue distention along its expected course; the nondistended esophagus is not separately assessable.
> 9. Cardiac silhouette — No definite generalized enlargement or rounding; partly obscured margins and rotation limit assessment of size and position. Sternal contact is not assessable on VD.
> 10. Vessels — No gross enlargement of the visible pulmonary vascular segments; arteries and veins cannot be reliably compared throughout, and great-vessel margins are poorly resolved.
> 11. Lungs — Patchy increased opacity in the left mid lung and right cranial/perihilar region, with relative lucency caudally on the right. No definite lobar consolidation, dominant bronchial pattern, or discrete nodule; rotation and superimposition limit assessment of regional volume and opacity.
> 12. Incidental findings and devices — External right-side marker; no visible internal device or other definite incidental finding.
> 
> Impression — Mild asymmetric pulmonary opacity, nonspecific on this single mildly rotated VD view. Trace left pleural fluid is possible but not confirmed. Nonvisualization on this projection does not exclude disease.

**Opus · Q3 · 1 · VD · ?**

> Feline thorax, single VD projection, no history. Orientation: a &#x27;D&#x27; marker on the image right is assumed to mean patient right (Spanish &#x27;derecha&#x27;). This is unconventional for a VD view, so laterality should be confirmed. Sides below are given as image left/right.
> 
> 1. Technique: Marked rotation and curvature of the cervicothoracic spine to image left, so the sternum and spine are not superimposed cranially. Inspiration appears moderate. Exposure is adequate. The field includes the thoracic inlet, shoulders and cranial abdomen. Rotation substantially limits assessment of the mediastinum and heart. Uncertainty: high.
> 
> 2. Thoracic wall and soft tissues: Body wall appears symmetric with moderate subcutaneous fat. No visible gas, mass or swelling. Uncertainty: low to moderate.
> 
> 3. Skeleton: Ribs, visible vertebrae and both scapulae and humeri show no visible fracture or lysis. Curvature of the cranial spine is most likely positional. The sternum is not assessable because of superimposition and rotation. Uncertainty: moderate.
> 
> 4. Diaphragm and cranial abdomen: The diaphragmatic outline is visible on image right at about ribs 10–11. On image left the diaphragm and costophrenic angle are poorly defined, with gas lucencies in the caudal left hemithorax and near the spine that may be lung or gastrointestinal gas. Diaphragmatic integrity therefore cannot be confirmed. The cranial abdomen shows unremarkable gas-filled bowel caudally. Uncertainty: moderate to high.
> 
> 5. Pleural space: Image left shows diffuse soft-tissue opacity of the cranial and mid hemithorax, with lung margins poorly seen and possibly retracted from the wall. This is suspicious for unilateral pleural fluid or a soft-tissue process. Image right shows aerated lung reaching the thoracic wall, with no pleural fissure lines evident. Uncertainty: high.
> 
> 6. Mediastinum: The cranial mediastinum appears widened or soft-tissue opaque. Position is uncertain, with a possible shift toward image left. Margins and lymph nodes are not assessable because of rotation and adjacent opacity. Uncertainty: high.
> 
> 7. Trachea: Course, lumen, carina and main bronchi are not reliably assessable because of superimposition on the curved spine. Unclear.
> 
> 8. Esophagus: Not visualized. No gas-dilated esophagus is evident. Not assessable.
> 
> 9. Cardiac silhouette: Not clearly delineated, with its image-left border effaced by the hemithoracic opacity. A curved soft-tissue margin bordering the image-right lung may represent the cardiac border. Size, shape and position are not assessable. Uncertainty: high.
> 
> 10. Vessels: Some pulmonary vessels are visible in the image-right caudal lung and are not obviously enlarged. The aorta, the image-left vessels and the main pulmonary artery are not assessable. Uncertainty: moderate to high.
> 
> 11. Lungs: Image right is aerated with a mild bronchointerstitial pattern, which is equivocal on a single view. Image left shows marked loss of aeration cranially and centrally. Differentials include pleural effusion, lobar consolidation or atelectasis, a mass, or herniated viscera. No discrete nodule is identified on the image-right side. Nonvisualization does not exclude focal lesions. Uncertainty: high.
> 
> 12. Incidental findings and devices: None seen apart from the side marker.
> 
> IMPRESSION: Rotated single VD study with marked asymmetric soft-tissue opacity of the image-left hemithorax, effacing the cardiac and mediastinal margins and the left diaphragm. Main considerations are unilateral pleural effusion, lung lobe consolidation or collapse, an intrathoracic mass, or diaphragmatic hernia. Heart, trachea and esophagus are not assessable. Recommend a repeat well-positioned VD/DV with both lateral projections, confirmation of laterality, and thoracic ultrasound with thoracocentesis if fluid is confirmed.

**GPT · Q3 · 2 · LL · +**

> 1. Technique — Single left lateral (LL) projection, mildly oblique with incomplete rib superimposition. Lung inflation is reduced; respiratory phase is uncertain. Exposure is adequate. The entire thorax and cranial abdomen are included, with shoulder overlap at the thoracic inlet.
> 2. Thoracic wall and soft tissues — No visible focal swelling or subcutaneous gas; the two sides cannot be assessed separately on this view.
> 3. Bones — No visible displaced fracture or destructive lesion in the ribs, sternum, thoracic vertebrae, or included shoulder girdle. Mild costal cartilage mineralization; shoulder detail is limited by overlap.
> 4. Diaphragm and cranial abdomen — The dorsal diaphragmatic contour is smooth where visible; the ventral contour and costophrenic recesses are obscured. Cranial abdominal serosal detail is limited, with no gross displacement of visible structures.
> 5. Pleural space — Ventral soft-tissue opacity separates rounded, retracted lung margins from the chest wall and extends into interlobar fissures, consistent with moderate pleural effusion. Laterality is indeterminate; no visible pneumothorax.
> 6. Mediastinum — No gross cranial mediastinal bulge is visible. Transverse width and lateral displacement are not assessable on LL; lymph nodes are not individually delineated.
> 7. Trachea and bronchi — The visible tracheal air column is patent without focal narrowing. The carina is partly defined; the main bronchi cannot be followed reliably through superimposed opacity.
> 8. Esophagus — Not separately visible. No visible esophageal gas distension or radiopaque foreign body; the wall and lumen are otherwise not assessable.
> 9. Heart — Pleural opacity silhouettes the ventral and caudal cardiac borders. Overall size, shape, position, and sternal and diaphragmatic contact cannot be assessed reliably.
> 10. Vessels — No gross aortic contour enlargement where visible. Pulmonary arteries and veins are not reliably separable from surrounding opacity, so caliber cannot be assessed.
> 11. Lungs — Reduced aerated volume with patchy perihilar and ventral opacity, at least partly attributable to compressive or dependent atelectasis. No discrete mass or dominant bronchial pattern is visible in the aerated lung; underlying disease in obscured regions cannot be excluded.
> 12. Incidental findings and devices — No additional incidental thoracic change or device is visible in the included field.
> 
> Impression — Moderate pleural effusion with partial lung collapse. The cause of the effusion, cardiac size, and underlying pulmonary disease cannot be determined on this single projection.

**Opus · Q3 · 2 · LL · +**

> Feline thorax, single right/left lateral (LL) view; no history; assessment limited to this image.
> 
> 1. Technical quality: Whole-body study centred on the abdomen, not the thorax. Mild rotation is suspected because rib heads and costal arches are not superimposed. Inspiration appears moderate. Exposure is adequate. Thoracic limbs are not drawn cranially and superimpose the cranial thorax. Interpretation: diagnostic but suboptimal. Without an orthogonal view, lateralisation and some findings cannot be assessed.
> 
> 2. Thoracic wall and soft tissues: No visible change. No subcutaneous gas or wall mass is seen. Lower confidence cranially because the forelimb soft tissues overlap.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle: No visible fracture or lytic or proliferative lesion. Sternebrae and the spine show no clear abnormality. Shoulder girdle superimposition limits assessment of the cranial ribs.
> 
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic crura are visible. The ventral cupula is obscured by thoracic fluid or soft tissue opacity. Costophrenic angles cannot be assessed on a lateral view. The cranial abdomen has a small gas-containing stomach and fair serosal detail; the abdomen appears large. Interpretation: ventral silhouette loss is most likely secondary to pleural fluid. Hernia cannot be excluded.
> 
> 5. Pleural space: Visible abnormality. Lung lobes are retracted dorsally from the sternum, with rounded, scalloped ventral margins. Widened interlobar fissure lines are seen. Ventral thoracic soft tissue opacity obscures the heart. Interpretation: moderate pleural effusion, likely; differentials include a mass effect. Confidence is moderate. A VD/DV view or ultrasound is needed.
> 
> 6. Mediastinum: Unclear. The cranioventral thorax is soft tissue opaque, but mediastinal width cannot be assessed on a lateral view. A cranial mediastinal mass or sternal lymphadenopathy cannot be excluded because fluid masks it. Lymph nodes are not assessable.
> 
> 7. Trachea: The visible lumen is gas-filled and continuous. The trachea is possibly mildly dorsally positioned cranially, which raises the question of a cranial mass or fluid. Carina and main bronchi are poorly delineated. Low-moderate confidence.
> 
> 8. Esophagus: Not visualised. No gas dilation is seen. Not fully assessable.
> 
> 9. Cardiac silhouette: Not assessable. Margins are effaced by pleural fluid or soft tissue, so size, shape and sternal contact cannot be evaluated. Cardiomegaly cannot be excluded.
> 
> 10. Great vessels and pulmonary vessels: The aorta is partly visible dorsally. Pulmonary arteries and veins are not reliably assessable.
> 
> 11. Lungs: Volume is reduced, with ventral lobe retraction. The aerated dorsal lung shows a mild, nonspecific increase in interstitial/bronchial opacity, possibly from partial atelectasis. No discrete nodule is identified, but ventral lung is not assessable. Nonvisualisation does not exclude focal disease.
> 
> 12. Incidental findings and devices: No devices. No clear incidental findings.
> 
> Impression: Findings most consistent with moderate pleural effusion, causing lung lobe retraction and effacement of the cardiac silhouette and ventral diaphragm. The heart, mediastinum (including a possible cranial mediastinal mass) and ventral lung cannot be assessed. Recommend an orthogonal (DV) view after stabilisation, thoracic ultrasound, and thoracocentesis with fluid analysis, then repeat radiographs after drainage.

**GPT · Q3 · 2 · VD · -**

> 1. Technical quality — Single VD projection with moderate rotation and asymmetric shoulder overlap. Exposure is diagnostic; the full thorax and cranial abdomen are included. Lung expansion is fair, but inspiratory phase is uncertain.
> 2. Thoracic wall and soft tissues — No visible swelling, subcutaneous gas, or focal soft-tissue asymmetry beyond positioning on this view.
> 3. Skeleton — No visible displaced fracture or focal destructive lesion in the ribs, vertebrae, or included shoulder girdle; the sternum is superimposed on the spine and not separately assessable.
> 4. Diaphragm and cranial abdomen — Visible diaphragmatic margins are smooth and the costophrenic angles are not clearly blunted. No gross abnormality in the included cranial abdomen; abdominal assessment is limited.
> 5. Pleural space — No visible widened fissures, lung-margin retraction, or peripheral pleural gas line. No convincing effusion or pneumothorax on this view; small volumes may be occult.
> 6. Mediastinum — No gross widening, discrete mass contour, or convincing shift beyond that attributable to rotation. Individual lymph nodes are not assessable.
> 7. Trachea and main bronchi — The visible tracheal air column shows no obvious focal narrowing or deviation; the carina and main bronchi are not well delineated.
> 8. Esophagus — Not separately visualized. No visible gas distension or radiopaque foreign body along its expected course; the wall and lumen are not assessable.
> 9. Cardiac silhouette — Projects predominantly right of midline, with no unequivocal enlargement. Rotation and partly indistinct margins limit assessment of shape, chamber size, and contacts with adjacent structures.
> 10. Vessels — Visible pulmonary vascular branches are not grossly enlarged. Artery-to-vein comparison and great-vessel contours are not reliably assessable.
> 11. Lungs — Asymmetric aeration, with patchy increased opacity most evident in the left perihilar and caudal lung compared with the more lucent right caudal lung. No definite focal mass, lobar consolidation, or dominant bronchial pattern; rotation and superimposition limit assessment of regional lung volume.
> 12. Incidental findings and devices — External right-side marker; no visible internal device or other definite incidental finding in the included field.
> 
> Impression: Asymmetric pulmonary opacity on a rotated single VD view. Positioning or partial atelectasis may contribute, but pulmonary parenchymal disease cannot be excluded. No convincing pleural effusion or pneumothorax.

**Opus · Q3 · 2 · VD · ?**

> Feline thorax, single VD projection, no history. Laterality is assumed from the &#x27;D&#x27; marker (taken as dexter/right), so image right = patient right; if the marker means otherwise, invert the sides below.
> 
> 1. Technical: Visible: marked rotation and obliquity, worse cranially. The cervical and cranial thoracic spine curve and are not superimposed on the sternum. The forelimbs are incompletely extended, so the scapulae and humeri overlie the cranial thorax. Inspiration appears moderate. Exposure is adequate. The field of view includes the thoracic inlet to cranial abdomen. Interpretation: limited study. Uncertainty: high for the cranial mediastinum and for symmetry assessment.
> 
> 2. Thoracic wall and soft tissues: Visible: soft tissues are symmetric with no swelling or gas. Interpretation: no visible change. Uncertainty: low-moderate; one view only.
> 
> 3. Bones: Visible: no fracture or lytic or proliferative lesion seen in the ribs, vertebrae or shoulders. Interpretation: no visible change. The sternum and cranial vertebrae are not assessable because of rotation and superimposition. Uncertainty: moderate.
> 
> 4. Diaphragm and cranial abdomen: Visible: the right diaphragmatic outline is only partly seen. The left diaphragmatic and costophrenic margins are not identified. Interpretation: loss of the left diaphragmatic border is abnormal. The cranial abdomen shows little gas and limited detail. Uncertainty: moderate-high.
> 
> 5. Pleural space: Visible: the left hemithorax has a diffuse, poorly marginated soft-tissue opacity. Within its caudal part are rounded and tubular gas lucencies with a non-pulmonary pattern, suggestive of gas-filled viscera. No fissure lines are clearly seen. The right lung contacts the chest wall. Interpretation: abnormal left pleural space. Main differentials are diaphragmatic hernia with herniated viscera, or pleural effusion or mass. Uncertainty: moderate-high on a single view.
> 
> 6. Mediastinum: Visible: the mediastinal contours are not definable. A probable rightward displacement of the medial margin of the right lung border is seen. Interpretation: possible mediastinal shift or mass effect from the left side. Lymph nodes are not assessable. Uncertainty: high because of rotation.
> 
> 7. Trachea: Not reliably traced; it is obscured by spinal superimposition and rotation. Carina and main bronchi are not assessable.
> 
> 8. Esophagus: Not visible. Nonvisualization does not exclude disease.
> 
> 9. Cardiac silhouette: Visible: no discrete cardiac margins. The silhouette is effaced by the left hemithoracic opacity. Interpretation: size, shape and position are not assessable. Uncertainty: high.
> 
> 10. Vessels: Visible: right lobar pulmonary vessels are seen and appear of normal size. Left-side vessels, aorta and caudal vena cava are not assessable.
> 
> 11. Lungs: Visible: the right lung is relatively hyperlucent and well aerated, with normal vascular markings and no focal lesion. The left lung is largely not visualized; it is likely compressed or replaced. Interpretation: possible right compensatory hyperinflation and reduced left lung volume. No airway pattern is assessable on the left. Uncertainty: moderate.
> 
> 12. Incidental changes and devices: No devices seen. No other incidental findings seen.
> 
> IMPRESSION: Asymmetric thorax with left hemithoracic soft-tissue opacity. This effaces the cardiac silhouette and left diaphragm and contains gas-filled, viscus-like lucencies. These findings are most suggestive of diaphragmatic (or peritoneopericardial) hernia. Pleural effusion or mass remain differentials. The right lung appears aerated without visible lesion. Positioning is poor and conclusions are limited. Recommend right and left lateral views, a repeated straight VD/DV, and thoracic/abdominal ultrasound.

**GPT · Q3 · 3 · LL · +**

> 1. Technique: Single left lateral projection with mild rotation (imperfect rib superimposition); lung inflation is reduced, and inspiratory timing is uncertain. Exposure is adequate. The entire thorax and much of the abdomen are included, with shoulder overlap at the thoracic inlet.
> 2. Thoracic wall and soft tissues: No visible focal swelling, soft-tissue defect, or subcutaneous gas on this view.
> 3. Ribs, sternum, vertebrae, and shoulder girdle: No visible displaced fracture or aggressive bone lesion; shoulder overlap limits assessment of the cranial ribs and included shoulder girdle.
> 4. Diaphragm, costophrenic angles, and cranial abdomen: The dorsal diaphragmatic contour is smooth where visible; ventral margins and costophrenic recesses are obscured by soft-tissue opacity. No gross abnormality is visible in the included cranial abdomen, but organ detail is limited.
> 5. Pleural space: Ventral soft-tissue opacity separates rounded, retracted lung margins from the chest wall, with visible interlobar fissures, consistent with pleural effusion. No visible pleural gas; fluid laterality cannot be determined.
> 6. Mediastinum and lymph nodes: No obvious widening or focal bulge in the visible cranial mediastinum; ventral contours and transverse position are not reliably assessed. No discrete enlarged nodes are visible, but nonvisualization does not exclude lymphadenopathy.
> 7. Trachea and bronchi: The visible tracheal lumen is patent without focal narrowing or marked displacement; the carina and main bronchi are only partly delineated.
> 8. Esophagus and adjacent structures: No visible esophageal gas dilation or radiopaque foreign body; the nondistended esophagus and adjacent soft tissues are not separately assessable.
> 9. Cardiac silhouette: Ventral and caudal borders merge with pleural opacity; cardiac size, shape, position, and sternal and diaphragmatic contact cannot be reliably assessed.
> 10. Great vessels and pulmonary vessels: No gross enlargement of the visible dorsal aortic contour; the other great vessels and pulmonary arterial and venous calibers are not reliably assessed because of superimposition and opacity.
> 11. Lungs: Reduced aerated volume with predominantly ventral opacity and lobar retraction, favoring compressive atelectasis. No discrete focal lesion or convincing airway pattern is visible in the aerated dorsal lung; obscured lung cannot be assessed.
> 12. Incidental changes and devices: No additional incidental thoracic finding or radiopaque device is visible on this projection.
> Impression: Moderate pleural effusion with probable compressive atelectasis. The cause is not apparent on this single view, and underlying cardiac or pulmonary disease cannot be excluded.

**Opus · Q3 · 3 · LL · +**

> Feline thorax, single right/left lateral (LL) projection, no history. Assessment is limited to this one view; nonvisualization does not exclude disease.
> 
> 1. Technical: Field of view is wide, from the cervical spine to the pelvis, and the beam is not centred on the thorax. Thoracic exposure is adequate dorsally but the ventral thorax is relatively underpenetrated. Rib heads are roughly superimposed, suggesting mild or no rotation, though this is uncertain on one view. Apparent lung volume is low, so inspiration is judged poor or unclear. Without an orthogonal view, lateralisation is not possible.
> 
> 2. Thoracic wall and soft tissues: No visible change. No subcutaneous gas or wall mass is seen. Moderate confidence.
> 
> 3. Skeleton: Ribs, sternebrae and thoracolumbar vertebrae show no visible change. The cervical spine is curved, attributed to positioning. The shoulder girdle is superimposed cranially and only partly assessable. Subtle lesions cannot be excluded.
> 
> 4. Diaphragm and cranial abdomen: The dorsal diaphragmatic crura are partly visible. The ventral diaphragmatic outline is effaced by soft tissue opacity and is not assessable. A gas-containing stomach lies in the cranial abdomen, caudal to the expected diaphragm position. The abdomen is distended with reduced serosal detail, possibly reflecting peritoneal fluid or poor body fat; this is unclear.
> 
> 5. Pleural space: Abnormal. A ventral soft tissue or fluid opacity is present. Lung lobes appear retracted dorsally from the sternum, with rounded or scalloped margins, and the ventral lung borders are separated from the chest wall. This is consistent with pleural effusion; moderate confidence. Fissure lines are equivocal.
> 
> 6. Mediastinum: The cranial and ventral mediastinum is obscured by the ventral opacity and is not assessable. A cranial mediastinal mass cannot be excluded. Lymph nodes are not assessable.
> 
> 7. Trachea: The tracheal course is only partly visible and runs close to the spine. Possible dorsal displacement cannot be confirmed. Carina and main bronchi are not clearly assessable.
> 
> 8. Esophagus: Not visualised. No gas dilation is seen. Not assessable.
> 
> 9. Cardiac silhouette: Margins are effaced by the ventral fluid or soft tissue opacity. Size, shape and position are not assessable; this is not evidence of a normal heart.
> 
> 10. Great vessels and pulmonary vessels: The aorta and caudal vena cava are poorly defined. Pulmonary arteries and veins are not reliably assessable.
> 
> 11. Lungs: Volume is reduced. Dorsal lung fields are aerated with mildly increased interstitial and bronchial markings, possibly due to underinflation or partial atelectasis; uncertain. Ventral lobes are partly collapsed. No discrete nodule is seen in the aerated lung, though small lesions in the obscured regions cannot be excluded.
> 
> 12. Incidental findings and devices: No devices are visible. Abdominal distension is noted, as described in item 4.
> 
> Impression: Ventral thoracic fluid or soft tissue opacity with dorsally retracted, rounded lung margins, most consistent with moderate pleural effusion. This effaces the cardiac silhouette, ventral diaphragm and cranial mediastinum, which are therefore not assessable. Differentials or contributors include a cranial mediastinal mass and diaphragmatic hernia, considered less likely. Possible concurrent peritoneal effusion. Recommend orthogonal views (DV/VD), centred thoracic radiographs, thoracic ultrasound, and thoracocentesis after drainage with repeat imaging.

**GPT · Q3 · 3 · VD · ?**

> 1. Technique — Single VD projection with mild rotation and forelimb/scapular overlap cranially. The entire thorax and part of the cranial abdomen are included. Penetration is adequate; inspiration appears fair, but respiratory phase is uncertain.
> 2. Thoracic wall and soft tissues — No visible focal swelling, soft-tissue gas or chest wall defect on this view.
> 3. Bones — No visible displaced fracture or aggressive lesion in the ribs, vertebrae or included shoulder girdle; the sternum and overlapping cranial bones are incompletely assessed.
> 4. Diaphragm and cranial abdomen — The visible diaphragmatic contour is smooth, with no definite discontinuity. The caudal costophrenic angles are partly obscured; no gross abnormality is visible in the included cranial abdomen.
> 5. Pleural space — A thin left caudal linear opacity could represent a fissure. No definite lung retraction or peripheral pleural gas is visible. Small-volume effusion cannot be excluded.
> 6. Mediastinum — No gross widening or convincing shift after accounting for rotation. Portions of the margins are obscured, and individual lymph nodes are not assessable.
> 7. Trachea and main bronchi — The visible tracheal air column is near midline without gross narrowing. The carina and main bronchi are not reliably delineated.
> 8. Esophagus — Not separately visible. No gross gas-filled dilation or radiopaque foreign body is seen along its expected course; the lumen and wall are not assessable.
> 9. Cardiac silhouette — Approximately central, with portions of both borders obscured by adjacent opacity; size, shape and diaphragmatic contact cannot be assessed reliably.
> 10. Great and pulmonary vessels — No gross enlargement of the discernible vessels. Superimposition and adjacent opacity limit assessment of the great vessels and artery-to-vein comparison.
> 11. Lungs — Patchy increased opacity is greater on the left and in the right cranial-to-mid lung, with relative aeration of the right caudal lung. No definite focal mass or dominant bronchial pattern is visible. Positioning, atelectasis and parenchymal opacity cannot be reliably distinguished, and lobar volumes are uncertain.
> 12. Incidental findings and devices — External right-side marker; no visible implanted device or other definite incidental finding.
> 
> Impression: Asymmetric pulmonary opacity on a mildly rotated single VD view, nonspecific for atelectasis versus parenchymal disease. Small-volume pleural fluid is equivocal; no definite pneumothorax. Cardiac size is indeterminate. Nonvisualization on this view does not exclude disease.

**Opus · Q3 · 3 · VD · ?**

> Feline thorax, single VD projection, no history; interpreted from this image only. Side reference: the &#x27;D&#x27; marker is on the viewer&#x27;s right. Its meaning (right side) is assumed, so laterality is stated as viewer-left or viewer-right.
> 
> 1. Technical quality: Marked rotation and positioning artefact. The cervicothoracic spine curves and the sternum is not superimposed on the spine. The forelimbs are not fully drawn cranially, so the scapulae and humeri overlie the cranial thorax. Inspiration appears moderate. Exposure is adequate caudally. The field includes the thoracic inlet to the cranial abdomen. Overall diagnostic quality is limited; the cranial thorax cannot be assessed.
> 
> 2. Thoracic wall and soft tissues: Wall contour is symmetric for the degree of rotation. No visible gas, mass or swelling. No visible change; moderate confidence.
> 
> 3. Ribs, sternum, vertebrae and shoulder girdle:
> - No visible fracture, lysis or proliferation of the ribs, vertebrae, scapulae or humeri.
> - Spinal curvature is attributed to positioning.
> - Sternum is obscured by rotation and not assessable.
> - Small or nondisplaced lesions cannot be excluded.
> 
> 4. Diaphragm and cranial abdomen:
> - Diaphragmatic cupula is visible caudally on both sides. Costophrenic angles appear acute caudally on the viewer&#x27;s right; the viewer&#x27;s left is partly obscured.
> - Liver and gas-containing stomach/bowel are visible caudally. No visible change.
> - Diaphragmatic integrity cannot be confirmed on one view.
> 
> 5. Pleural space:
> - On the viewer&#x27;s right, caudal lung extends to the chest wall with no visible retraction or fissure lines.
> - The cranial thorax and viewer-left mid-thorax are diffusely more opaque, with poorly defined margins. Rotation and limb superimposition are the likely cause.
> - Pleural effusion is unclear and cannot be excluded.
> 
> 6. Mediastinum: Not reliably assessable because of rotation. The cranial mediastinum is widened and opaque in appearance, but this is confounded by positioning and superimposed limbs. A cranial mediastinal mass is neither confirmed nor excluded. Lymph nodes are not assessable.
> 
> 7. Trachea, carina and main bronchi: Partly obscured by the spine and rotation. No luminal narrowing is visible where seen. Carina and main bronchi are not clearly assessable.
> 
> 8. Esophagus: Not visualized, which is normal. No gas or abnormal opacity is identified. This does not exclude disease.
> 
> 9. Cardiac silhouette:
> - Margins are poorly defined.
> - An apparent rounded caudal margin lies near the midline to the viewer&#x27;s left of the viewer-right caudal lung field.
> - Size, shape and position cannot be reliably assessed. Silhouetting with pleural fluid or a mass is not excluded.
> 
> 10. Great vessels and pulmonary vasculature:
> - Caudal lobar vessels are visible in the viewer-right caudal lung and appear subjectively normal in size and tapering.
> - Aorta, caudal vena cava and cranial vessels are not assessable.
> 
> 11. Lungs:
> - The viewer-right caudal lung field is well aerated with a normal vascular pattern. No visible change there.
> - The viewer-left lung shows patchy, heterogeneous increased opacity cranially and in the mid-zone. This is probably positional or superimposition, but true pulmonary or pleural disease cannot be excluded.
> - No discrete nodules or masses are identified in the assessable regions.
> - Bronchial or interstitial pattern is not definitively present.
> 
> 12. Incidental findings and devices: No devices or foreign material. No incidental findings identified.
> 
> Impression: Limited, markedly rotated single VD study with superimposed forelimbs. The aerated caudal lung on the viewer&#x27;s right shows no visible change. Increased opacity of the cranial thorax and viewer-left hemithorax, with poorly defined cardiac and mediastinal margins, is most likely positional. However, pleural effusion, a cranial mediastinal mass or pulmonary disease cannot be excluded. Heart size cannot be assessed. Recommend a repeat well-positioned VD or DV view with forelimbs extended, plus right and left lateral views, and thoracic ultrasound if opacity persists.
