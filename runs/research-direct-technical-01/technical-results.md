# Terav · Исследовательское чтение Q0 и Q0-Joint

17 декабря 2026 · gpt-6.2-sol · medium · detail high · 12 технических пар · 108 вызовов

Проверка воспроизводимости. Группы P (метка выпота), N1 (другие изменения), N2 (без размеченных находок) взяты из VetXRay. Эталон не проверен экспертом. Для 9 пар требуется проверка сеанса, включая все четыре P. В Case-004 изменён порядок снимков по визуальной проверке. Подпись DV требует подтверждения.

«+» означает обнаружение, «−» означает, что выпот не замечен, «?» означает сомнение, «н/о» означает невозможность оценки. В Q0 сначала объединяются две проекции каждого повтора. Q0-Joint получает обе проекции сразу.

Входных токенов 416070, выходных 14517. Оценка с резервом на запись кеша 1.1853 USD при лимите 5 USD. Точная сумма зависит от биллинга.

## Q0

|Случай|Группа|Повторы|Первый|Большинство|Единогласно|Хотя бы один +|
|---|---|---|---|---|---|---|
|Case-001|N1|? ? ?|?|?|?|?|
|Case-002|N1|− − −|−|−|−|−|
|Case-003|N1|− − −|−|−|−|−|
|Case-004|N2|− − −|−|−|−|−|
|Case-005|N2|− − −|−|−|−|−|
|Case-006|N2|− − −|−|−|−|−|
|Case-007|N1|− − −|−|−|−|−|
|Case-008|P|+ + +|+|+|+|+|
|Case-009|N2|− − −|−|−|−|−|
|Case-010|P|+ + +|+|+|+|+|
|Case-011|P|+ + +|+|+|+|+|
|Case-012|P|+ + +|+|+|+|+|

Три одинаковых ответа у 12 из 12 кошек.

## Q0-Joint

|Случай|Группа|Повторы|Первый|Большинство|Единогласно|Хотя бы один +|
|---|---|---|---|---|---|---|
|Case-001|N1|? + −|?|?|?|+|
|Case-002|N1|− − −|−|−|−|−|
|Case-003|N1|− − −|−|−|−|−|
|Case-004|N2|− − −|−|−|−|−|
|Case-005|N2|− − −|−|−|−|−|
|Case-006|N2|− − −|−|−|−|−|
|Case-007|N1|− − −|−|−|−|−|
|Case-008|P|+ + +|+|+|+|+|
|Case-009|N2|− − −|−|−|−|−|
|Case-010|P|+ + +|+|+|+|+|
|Case-011|P|+ + +|+|+|+|+|
|Case-012|P|+ + +|+|+|+|+|

Три одинаковых ответа у 11 из 12 кошек.

## Ответы модели без редактирования

Исследовательские ответы на английском, без клинического подтверждения.

### Case-001

**Q0-Joint · 1 · LL + DV · uncertain**

> LL: No definite pleural fluid or lung-lobe retraction is visible. Forelimb and shoulder superimposition limits assessment of the cranial thorax. DV: Thin caudal interlobar fissure lines are visible, more conspicuous on the right. These could reflect trace pleural fluid or pleural thickening; there is no convincing peripheral fluid pocket or lung-lobe retraction. The LL view does not confirm the equivocal DV finding, but it does not exclude a small effusion.

**Q0-Joint · 2 · LL + DV · present**

> DV: A thin right caudal interlobar fissure line with a small adjacent peripheral pleural soft-tissue opacity is consistent with a small volume of pleural fluid. LL: No definite pleural fluid or lung-lobe retraction is visible; superimposition limits assessment of a small focal collection. The finding is visible only on the DV view; nonvisualization on the LL view does not negate it.

**Q0-Joint · 3 · LL + DV · not_seen**

> LL: No definite pleural fissure widening or lung lobe retraction. Forelimb and shoulder superimposition limits assessment of the cranial thorax. DV: The caudolateral costophrenic angles are sharp, with no peripheral pleural opacity or lung margin retraction. Thin caudal linear opacities do not convincingly represent fluid-filled fissures. No definite conflict between views. Trace pleural fluid may be radiographically occult.

**Q0 · 1 · LL · not_seen**

> LL: No pleural effusion is visible in the assessable pleural space. There are no convincing pleural fissure lines, lung-lobe retraction, or pleural fluid layering. Forelimb superimposition limits assessment of the cranial thorax, and a small or localized effusion may not be visible on this single lateral projection. No other view was provided to assess for disagreement.

**Q0 · 1 · DV · uncertain**

> DV: A thin linear opacity in the right caudal thorax may be an interlobar fissure line, but it is not specific for pleural fluid. There is no definite lung-lobe retraction or costophrenic blunting. Only one projection is available, so there is no orthogonal view for comparison and a small effusion cannot be excluded.

**Q0 · 2 · LL · not_seen**

> LL: No pleural effusion is visible in the assessable pleural space. There is no convincing pleural fissure widening, peripheral lung-lobe retraction, or blunting of the visible costophrenic recess. Superimposition limits assessment of the cranial thorax, and a small or localized effusion may not be visible on this single projection. No other view is available for comparison.

**Q0 · 2 · DV · uncertain**

> DV: Thin linear opacities project over both caudal lung fields and may represent pleural fissure lines. There is no convincing peripheral fluid opacity, lung lobe retraction, or costophrenic angle blunting. The linear findings are equivocal for trace pleural fluid. Only one projection is available, so there is no inter-view comparison and a small effusion cannot be excluded.

**Q0 · 3 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the assessable pleural space. There are no convincing pleural fissure lines or lung lobe retraction, and the caudodorsal costophrenic recess remains sharp. Forelimb superimposition limits assessment of the cranial thorax. No other view is available for comparison. A small effusion is not excluded.

**Q0 · 3 · DV · uncertain**

> DV: Thin fissure-like lines are visible in both caudal lung fields, but there is no definite lung-lobe retraction or costophrenic blunting. These lines could reflect trace pleural fluid but are not diagnostic. Only one projection is available, so there is no orthogonal view to confirm the finding and no inter-view conflict to assess.


### Case-002

**Q0-Joint · 1 · LL + DV · not_seen**

> LL: No visible pleural fluid, lung lobe retraction, or widening of the pleural fissures. Forelimb superimposition limits assessment of the cranial thorax. DV: The lungs extend to the lateral chest walls, and the costophrenic angles are sharp, without visible pleural fluid or fissure widening. The views are concordant. A trace or localized effusion may not be visible radiographically.

**Q0-Joint · 2 · LL + DV · not_seen**

> LL: No visible pleural fluid in the assessable ventral or caudal pleural space. Forelimb superimposition limits assessment of the cranial thorax. DV: The costophrenic angles remain sharp, with no peripheral pleural opacity or lung lobe retraction. The views are concordant. Trace fluid may not be radiographically visible.

**Q0-Joint · 3 · LL + DV · not_seen**

> LL: No visible pleural fissure widening or lung lobe retraction. Forelimb and shoulder superimposition limits assessment of the cranial pleural space. DV: The lateral costophrenic angles remain sharp, with no visible pleural fluid opacity or lung margin retraction. The views agree in the adequately assessed regions. Trace effusion may not be visible radiographically.

**Q0 · 1 · LL · not_seen**

> LL: No pleural effusion is seen in the assessable thorax. There are no widened pleural fissure lines, lung lobe retraction, or blunting of the visible caudoventral costophrenic angle. Forelimb and shoulder superimposition limits assessment of the cranial thorax. No orthogonal view is available for comparison, so there is no inter-view conflict to assess. A small or localized effusion is not excluded.

**Q0 · 1 · DV · not_seen**

> DV: No pleural effusion is visible. The lungs extend to the lateral thoracic walls and costophrenic angles without appreciable retraction, blunting, or widened pleural fissures. Only one projection is available, so there is no inter-view comparison or conflict. Trace or localized fluid may not be visible on this view.

**Q0 · 2 · LL · not_seen**

> LL: No pleural effusion is visible in the assessable pleural space. No widened pleural fissures, lung lobe retraction, or ventral pleural fluid opacity is seen; the cardiac and diaphragmatic margins remain distinct. Forelimb overlap limits assessment of the cranial thorax. Only one view is provided, so there is no inter-view conflict to assess. A small or localized effusion is not excluded.

**Q0 · 2 · DV · not_seen**

> DV: The costophrenic angles are sharp, and the lungs extend to the thoracic wall without visible retraction. No pleural fissure widening or peripheral fluid opacity is seen. Only one projection is available, so there is no inter-view comparison. A small effusion may not be visible on this view.

**Q0 · 3 · LL · not_seen**

> Left lateral view: No pleural fissure widening, lung lobe retraction, or dependent pleural fluid opacity is visible in the assessable thorax. Forelimb superimposition limits assessment of the cranial thorax. No other view is provided for comparison. A small effusion is not excluded.

**Q0 · 3 · DV · not_seen**

> DV: No pleural effusion is visible in the adequately assessed regions. The costophrenic angles are sharp, with no pleural fissure widening or lung margin retraction. Only one projection is available, so there is no interview comparison. A small or localized effusion may not be visible on this view.


### Case-003

**Q0-Joint · 1 · LL + VD · not_seen**

> LL: No pleural fluid opacity, widened interlobar fissures, or lung lobe retraction is visible. VD: The costophrenic angles are sharp bilaterally, without peripheral pleural opacity or lung margin retraction. The views are concordant and adequate to assess for visible effusion, though trace fluid may not be radiographically apparent.

**Q0-Joint · 2 · LL + VD · not_seen**

> LL: No visible pleural fluid opacity, widened interlobar fissures, or lung lobe retraction. The cardiac and diaphragmatic margins remain distinct. VD: The lungs extend to the lateral chest walls and both costophrenic angles without visible fluid or blunting. The views agree. Forelimb and shoulder superimposition limits assessment of the cranial thorax; trace effusion may not be visible radiographically.

**Q0-Joint · 3 · LL + VD · not_seen**

> LL: No pleural fissure widening, lung lobe retraction, or dependent pleural soft-tissue opacity is visible. The cardiac and diaphragmatic margins remain distinct. VD: The costophrenic angles are sharp, with no peripheral pleural opacity or lung lobe retraction. The views agree. Forelimb and shoulder superimposition limits assessment of the cranial thorax, but the remaining pleural margins are adequately assessed. Trace effusion may not be radiographically visible.

**Q0 · 1 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible. The ventral lung margins are not retracted, the cardiac and diaphragmatic margins remain distinct, and no pleural fissure widening is evident. This single projection is adequate to assess for visible fluid, but a small or localized effusion may be missed. No additional view is available to assess for conflicting findings.

**Q0 · 1 · VD · not_seen**

> VD: No pleural effusion is visible in the adequately assessed pleural regions. The costophrenic angles are sharp, with no visible pleural fissure widening or lung-margin retraction. Only one projection is available, so there is no inter-view comparison. A small effusion is not excluded.

**Q0 · 2 · LL · not_seen**

> LL: No pleural effusion is visible in the adequately assessed regions. The lungs extend to the ventral thoracic wall without convincing retraction or widened pleural fissure lines, and the cardiac and diaphragmatic margins remain distinct. Only one projection is available, so inter-view agreement cannot be assessed. Trace or localized fluid may not be visible on this view.

**Q0 · 2 · VD · not_seen**

> VD: No pleural effusion is visible in the assessable pleural regions. The costophrenic angles are sharp bilaterally, with no visible pleural fissure widening or lung lobe retraction. Only one projection is available, so there is no inter-view comparison. A small or localized effusion may not be visible on this view.

**Q0 · 3 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the assessable thorax. There is no convincing pleural fissure widening, lung lobe retraction, or dependent pleural soft-tissue opacity. The cardiac and diaphragmatic margins remain distinct. Only one projection is available, so there is no inter-view comparison; a small or localized effusion may not be visible.

**Q0 · 3 · VD · not_seen**

> VD view: The pleural space is adequately assessed on this projection. No pleural fissure widening, lung lobe retraction, or blunting of the costophrenic angles is visible. No additional views are available for comparison. Trace pleural fluid cannot be excluded on a single view.


### Case-004

**Q0-Joint · 1 · LL + DV · not_seen**

> The displayed order is DV then lateral, opposite the supplied order. DV: Both costophrenic angles are sharp, with no visible pleural fissure widening or peripheral lung retraction. Lateral (listed as LL): No visible ventral pleural fluid stripe, widened interlobar fissure, or lung margin retraction. The views agree. Shoulder superimposition limits assessment of the cranial pleural space on the lateral view. Pleural effusion is not seen in the adequately visualized regions; trace fluid may be radiographically occult.

**Q0-Joint · 2 · LL + DV · not_seen**

> The projections appear reversed relative to the stated order: the first is DV and the second is lateral. DV: The costophrenic angles are sharp, with no visible pleural fissure widening or peripheral lung retraction. Lateral: No visible ventral pleural fluid opacity or pleural fissure widening. Forelimb and shoulder overlap limits assessment of the cranial thorax on the lateral view. There is no conflicting positive finding between views. Trace or loculated fluid may not be visible on these radiographs.

**Q0-Joint · 3 · LL + DV · not_seen**

> The displayed order appears reversed: the first image is the DV projection and the second is lateral (listed as LL). DV: The costophrenic angles are sharp, with no visible peripheral pleural opacity or lung-margin retraction. LL: No convincing pleural fissure widening, lung-lobe retraction, or dependent pleural opacity. Forelimb and shoulder superimposition limits assessment of the cranial thorax on the lateral view, but the remaining pleural margins are adequately assessed. The views are concordant. Trace fluid may not be visible radiographically.

**Q0 · 1 · LL · not_seen**

> The single supplied image is a frontal projection, despite being labeled LL. On this view, the costophrenic angles are sharp, with no visible pleural fissure widening or lung margin retraction. Pleural effusion is not seen in the assessable regions. No lateral view is available for comparison; a small effusion may not be visible on this single projection.

**Q0 · 1 · DV · not_seen**

> The single image is lateral, despite the DV label. No pleural effusion is visible in the assessable regions: there are no widened pleural fissures, retracted lung margins, or ventral fluid opacity obscuring the cardiac or diaphragmatic contours. Forelimb superimposition limits assessment of the cranial thorax. No orthogonal view is available for comparison, and a small effusion is not excluded.

**Q0 · 2 · LL · not_seen**

> The single supplied image is a slightly rotated frontal projection, not a left lateral (LL) view as listed. Both costophrenic angles are sharp, with no visible pleural fissure widening or peripheral lung-lobe retraction. Pleural effusion is not seen on this view. No lateral view is available for comparison, and a small effusion is not excluded.

**Q0 · 2 · DV · not_seen**

> The supplied image is a lateral projection, despite the DV label. On this view, no pleural fissure widening, lung lobe retraction, or dependent pleural fluid opacity is visible in the adequately assessed regions. Forelimb superimposition limits assessment of the cranial thorax. No DV or other orthogonal view is available for comparison, so no inter-view conflict can be assessed. A small effusion is not excluded.

**Q0 · 3 · LL · not_seen**

> The single image is listed as LL, but it is a frontal projection, not a left lateral. The costophrenic angles are sharp bilaterally, with no visible pleural fissure widening or peripheral lung-lobe retraction. Forelimb soft tissues overlap the cranial thorax. No orthogonal view is available for comparison. Pleural effusion is not seen in the adequately assessed regions; a small volume of fluid cannot be excluded.

**Q0 · 3 · DV · not_seen**

> The supplied image is a lateral projection, not a DV view. No pleural effusion is visible in the assessable regions: there are no convincing pleural fissure lines, lung lobe retraction, or dependent pleural opacity. Forelimb superimposition limits assessment of the cranial ventral thorax. No DV view is available to compare, so inter-view agreement cannot be assessed. A small effusion is not excluded.


### Case-005

**Q0-Joint · 1 · LL + DV · not_seen**

> LL: No visible pleural fluid layering, widened interlobar fissures, or lung lobe retraction. DV: The costophrenic angles remain sharp, with no visible peripheral pleural opacity or widened fissures. The assessable regions are concordant. Forelimb and shoulder superimposition limits assessment of the cranial thorax, and trace fluid may not be visible on either view.

**Q0-Joint · 2 · LL + DV · not_seen**

> LL: No definite pleural fissure widening or lung lobe retraction. The ventral costophrenic recess remains aerated. Shoulder and forelimb superimposition limits assessment of the cranial thorax. DV: Both costophrenic angles remain sharp, with no peripheral fluid opacity or lung margin retraction. The views are concordant. No pleural effusion is visible in the adequately assessed regions; trace or localized fluid is not excluded.

**Q0-Joint · 3 · LL + DV · not_seen**

> LL: No visible ventral pleural fluid layer, lung-lobe retraction, or blunting of the caudoventral costophrenic recess. DV: Both costophrenic angles remain sharp, with no peripheral pleural opacity or convincing fluid-filled fissures. The views are concordant. Forelimb superimposition limits assessment of the cranial thorax on the LL view, and trace effusion may be radiographically occult.

**Q0 · 1 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the adequately assessed pleural regions. There is no convincing pleural fissure widening, lung lobe retraction, or dependent pleural fluid opacity. Only one view is available, so there is no inter-view comparison. Superimposition on this projection limits detection of small or localized effusions; nonvisualization does not exclude them.

**Q0 · 1 · DV · not_seen**

> DV: No pleural effusion is visible in the adequately assessed regions. The costophrenic angles are sharp, with no pleural fissure widening or lung lobe retraction. Forelimb overlap limits assessment of the cranial pleural margins. No orthogonal view is available for comparison, so there is no inter-view conflict to assess. A small volume of fluid is not excluded.

**Q0 · 2 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the assessable pleural space. There are no widened pleural fissures, lung lobe retraction, or ventral pleural soft-tissue opacity. Only one projection is available, and forelimb superimposition limits assessment of the cranial thorax. No additional view is available for comparison. A small or localized effusion is not excluded.

**Q0 · 2 · DV · not_seen**

> DV: No pleural effusion is visible in the adequately assessed mid-to-caudal pleural spaces. The costophrenic angles are sharp, with no pleural fissure widening or peripheral lung-lobe retraction. Forelimb superimposition limits assessment of the cranial thorax. No orthogonal view is provided for comparison, so there is no cross-view conflict to assess. A small or localized effusion is not excluded.

**Q0 · 3 · LL · not_seen**

> LL: No pleural effusion is visible in the assessable pleural space. There are no convincing widened pleural fissures, lung lobe retraction, or ventral pleural fluid opacity. Only one lateral view is available, with forelimb superimposition limiting assessment of the cranial thorax. There are no additional views to assess for conflict. Small or localized effusion is not excluded.

**Q0 · 3 · DV · not_seen**

> DV: No pleural effusion is visible. The costophrenic angles are sharp, with no lung lobe retraction or widened pleural fissures. The lateral and caudal pleural margins are adequately assessed, but a small or localized effusion may not be visible on a single DV projection. No additional views are available for comparison.


### Case-006

**Q0-Joint · 1 · LL + VD · not_seen**

> LL: No visible pleural fissure widening, lung lobe retraction, or dependent pleural fluid opacity. VD: Both costophrenic angles are sharp, with no peripheral pleural opacity or lung margin retraction. The views agree. Mild positioning asymmetry and forelimb superimposition limit assessment of the cranial thorax, but the remaining pleural regions are adequately assessed. Trace effusion cannot be excluded.

**Q0-Joint · 2 · LL + VD · not_seen**

> LL: No visible pleural fluid layering, widened interlobar fissures, or lung-lobe retraction. VD: No peripheral pleural opacity or fissure widening; both costophrenic angles remain sharp. The views are concordant. Superimposition limits detection of trace fluid; nonvisualization does not exclude a small effusion.

**Q0-Joint · 3 · LL + VD · not_seen**

> LL: No visible pleural fissure widening, lung lobe retraction, or dependent fluid opacity. The forelimbs partially obscure the cranial thorax. VD: Both costophrenic angles are sharp, with no peripheral fluid opacity or widened pleural fissures. The views agree in the adequately visualized regions. Trace pleural fluid is not excluded.

**Q0 · 1 · LL · not_seen**

> LL: No pleural effusion is visible in the adequately assessed portions of the thorax. There are no widened pleural fissures, retracted lung margins, or dependent pleural soft-tissue opacity. Only one projection is provided, and shoulder superimposition limits assessment of the cranial thorax. There is no second view for comparison. A small effusion is not excluded.

**Q0 · 1 · VD · not_seen**

> VD view: No pleural effusion is visible in the assessable pleural regions. The costophrenic angles are sharp, with no visible pleural fissure widening or peripheral lung retraction. Only one projection is provided, so there are no inter-view conflicts to assess. A small or localized effusion may not be visible on this view.

**Q0 · 2 · LL · not_seen**

> Left lateral view: No pleural effusion is visible in the assessable thorax. There is no convincing pleural fissure widening, lung lobe retraction, or dependent pleural soft-tissue opacity. Only one projection is available, so there is no inter-view comparison. A small or localized effusion may not be visible on this view.

**Q0 · 2 · VD · not_seen**

> VD: No pleural effusion is visible in the adequately assessed regions. The costophrenic angles are sharp, with no visible pleural fissure widening or lung lobe retraction. Only one projection is available, so there is no inter-view comparison. A small or localized effusion may not be visible on this view.

**Q0 · 3 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the adequately assessed regions. The cardiac and diaphragmatic margins remain distinct, with no widened pleural fissures or lung lobe retraction. Superimposition limits assessment of the cranial thorax, and a small or localized effusion may be occult on a single lateral view. No additional view is available to assess for disagreement.

**Q0 · 3 · VD · not_seen**

> VD: No pleural effusion is visible in the adequately assessed portions of the pleural space. The costophrenic angles are sharp bilaterally, with no visible pleural fissure widening or peripheral lung lobe retraction. Only one projection is available, so there is no inter-view comparison. A small or localized effusion is not excluded.


### Case-007

**Q0-Joint · 1 · LL + VD · not_seen**

> LL: No pleural fissure widening, lung lobe retraction, or dependent pleural fluid opacity is visible. Forelimb superimposition limits assessment of the cranial thorax. VD: Aerated lung extends to the lateral chest walls, and the costophrenic angles are sharp, without visible pleural fluid. Mild obliquity limits assessment of subtle changes. The views are concordant. No effusion is seen in the adequately assessed regions; trace fluid is not excluded.

**Q0-Joint · 2 · LL + VD · not_seen**

> LL: No visible ventral pleural fluid opacity, widened interlobar fissures, or lung lobe retraction. VD: The costophrenic angles are sharp, with no peripheral pleural opacity or lung margin retraction. The views agree. Mild obliquity and forelimb overlap limit assessment of the cranial thorax, but the remaining pleural regions are adequately assessed. Trace effusion may not be visible radiographically.

**Q0-Joint · 3 · LL + VD · not_seen**

> LL: No visible pleural fluid, widened interlobar fissures, or lung margin retraction in the assessable thorax. Forelimb superimposition limits assessment of the cranial thorax. VD: The caudolateral costophrenic angles remain sharp, without pleural fluid opacity or peripheral lung retraction. Mild obliquity limits assessment for subtle changes. The views are concordant; a trace effusion is not excluded.

**Q0 · 1 · LL · not_seen**

> LL: No visible pleural effusion in the assessable thorax. The caudoventral lung remains aerated to the costophrenic recess, with no visible pleural fissure widening or lung margin retraction. Only one projection is available, so there is no inter-view comparison. A small or localized effusion is not excluded.

**Q0 · 1 · VD · not_seen**

> VD: No pleural effusion is visible. The costophrenic angles are sharp, with no pleural fissure widening or lung retraction from the thoracic wall. Mild obliquity and the lack of an orthogonal view limit detection of small volumes of fluid. No other views are available for comparison; nonvisualization does not exclude a small effusion.

**Q0 · 2 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the assessable thorax. There are no widened pleural fissures, lung lobe retraction, or dependent pleural soft-tissue opacity. The cardiac and diaphragmatic margins remain distinct. Forelimb and shoulder superimposition limits assessment of the cranial thorax. No orthogonal view is available for comparison, so there is no inter-view conflict to assess. A small or localized effusion is not excluded.

**Q0 · 2 · VD · not_seen**

> VD view: No pleural effusion is visible in the assessable pleural space. The costophrenic angles remain sharp, with no visible pleural fissure widening or lung lobe retraction. Positioning is asymmetric, and only a single projection is available, so a small or localized effusion is not excluded. No additional views are available to assess for conflict.

**Q0 · 3 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the adequately assessed thorax. There are no widened pleural fissures, lung lobe retraction, or dependent pleural opacity obscuring the cardiac or diaphragmatic margins. Forelimb and shoulder superimposition limits assessment of the cranial thorax. No orthogonal view is available for comparison, so there is no inter-view conflict to assess. A small or localized effusion is not excluded.

**Q0 · 3 · VD · not_seen**

> VD: No pleural effusion is visible in the adequately assessed regions. The costophrenic angles are sharp, with no visible pleural fissure widening or lung margin retraction. Positioning asymmetry and the single projection limit detection of small or localized effusions. No other view is available to assess for conflicting findings. Nonvisualization does not rule out effusion.


### Case-008

**Q0-Joint · 1 · LL + DV · present**

> LL: Ventral pleural soft-tissue opacity obscures the ventral cardiac margin and part of the diaphragmatic outline. DV: Bilateral peripheral pleural opacity and visible interlobar fissure lines support pleural effusion. The views are concordant. Image graininess and superimposition limit assessment of the volume of fluid.

**Q0-Joint · 2 · LL + DV · present**

> LL: Ventral pleural soft-tissue opacity partially obscures the cardiac and diaphragmatic margins, with the aerated lung displaced dorsally. DV: Bilateral pleural fissure lines and retraction of the lung margins from the lateral chest walls support pleural effusion. The views are concordant. Image grain and superimposition limit assessment of the volume and distribution of fluid.

**Q0-Joint · 3 · LL + DV · present**

> LL: Ventral pleural soft-tissue opacity partially obscures the cardiac and diaphragmatic margins, with the aerated lung displaced dorsally. DV: Bilateral peripheral pleural opacity and visible interlobar fissure lines support pleural effusion. Superimposition on the LL view and low soft-tissue contrast on both views limit assessment of the fluid volume. The views are concordant.

**Q0 · 1 · LL · present**

> LL: Ventral pleural soft-tissue opacity obscures the ventral cardiac border and part of the diaphragm. The aerated lung margins are retracted dorsally, supporting pleural effusion. Only one lateral projection is available, so the side and full extent of the effusion cannot be determined. There is no additional view for comparison.

**Q0 · 1 · DV · present**

> DV: Bilateral peripheral pleural soft-tissue opacity with inward retraction of the lung margins and poor definition of the cardiac and diaphragmatic silhouettes supports pleural effusion. The single DV view limits assessment of fluid volume and distribution. No other view is available to assess for discordant findings.

**Q0 · 2 · LL · present**

> LL: Ventral pleural soft-tissue opacity with retraction of the adjacent aerated lung margins and partial obscuration of the cardiac silhouette and ventral diaphragm supports pleural effusion. Only one lateral view is available, limiting assessment of the volume and side-to-side distribution. No other view is available for comparison.

**Q0 · 2 · DV · present**

> DV: Bilateral pleural soft-tissue opacity outlines mildly retracted lung lobes, with visible interlobar fissure lines and partial obscuration of the cardiac silhouette. These findings support pleural effusion. Only one projection is available, limiting assessment of fluid volume and distribution; there is no second view for comparison.

**Q0 · 3 · LL · present**

> LL: Ventral pleural soft-tissue opacity obscures the ventral cardiac and diaphragmatic margins, with retraction of the aerated lung from the ventral chest wall. These findings support pleural effusion. Only one projection is available, limiting assessment of side and distribution; there is no second view for comparison.

**Q0 · 3 · DV · present**

> DV: Bilateral pleural soft-tissue opacity and visible interlobar fissure lines, with poor definition of the cardiac and diaphragmatic silhouettes, support pleural effusion. Only the DV view is available, so the volume and distribution of fluid are difficult to assess. No second view is available for comparison.


### Case-009

**Q0-Joint · 1 · LL + VD · not_seen**

> LL: No convincing ventral pleural fluid opacity, interlobar fissure widening, or lung lobe retraction. Forelimb and shoulder superimposition limits assessment of the cranial thorax. VD: Both costophrenic angles are sharp, with no visible peripheral pleural fluid opacity or widened fissure lines. The views are concordant in the adequately assessed regions. Trace pleural fluid may not be visible radiographically.

**Q0-Joint · 2 · LL + VD · not_seen**

> LL: No definite pleural fissure widening, lung lobe retraction, or dependent pleural fluid opacity. The diaphragmatic margin remains distinct; forelimb and shoulder superimposition limits assessment of the cranial thorax. VD: Both costophrenic angles are sharp, with no peripheral pleural opacity or lung margin retraction. The views agree in the adequately assessed regions. Trace pleural fluid may not be visible radiographically.

**Q0-Joint · 3 · LL + VD · not_seen**

> LL: No definite pleural fluid stripe, widened interlobar fissures, or lung lobe retraction. Forelimb and shoulder superimposition limits assessment of the cranial thorax. VD: Both costophrenic angles are sharp, with no visible peripheral pleural opacity or fissural fluid. The views are concordant. Pleural effusion is not seen in the adequately assessed regions; a trace or localized effusion is not excluded.

**Q0 · 1 · LL · not_seen**

> Left lateral view: No definite pleural fissure widening, lung lobe retraction, or dependent fluid opacity in the assessable pleural space. Shoulder superimposition limits assessment of the cranial thorax. No additional view is available for comparison, so there is no inter-view conflict to assess. A small volume of pleural fluid may not be visible on this single projection.

**Q0 · 1 · VD · not_seen**

> VD: No pleural effusion is visible in the assessable regions. The costophrenic angles remain sharp, with no visible pleural fissure widening or peripheral lung lobe retraction. Only one projection is provided, so there is no inter-view comparison. A small or localized effusion is not excluded.

**Q0 · 2 · LL · not_seen**

> Left lateral (LL): No pleural effusion is visible in the assessable thorax. No pleural fissure widening or lung lobe retraction is seen, and the caudal cardiac and diaphragmatic margins remain distinct. Forelimb overlap limits assessment of the cranial thorax. No orthogonal view is provided to check for discordant findings. A small or localized effusion is not excluded.

**Q0 · 2 · VD · not_seen**

> VD: No pleural effusion is visible in the adequately assessed lateral and caudal pleural regions. The costophrenic angles are sharp, with no visible pleural fissure widening or peripheral lung-lobe retraction. Only one view is provided, so there is no cross-view comparison. Small or localized effusions may not be visible on this projection.

**Q0 · 3 · LL · not_seen**

> LL: No pleural effusion is visible in the assessable pleural space. There are no convincing pleural fissure lines, lung lobe retraction, or dependent fluid opacity. Shoulder superimposition limits assessment of the cranial thorax. No comparison view is available to assess for discordance. A small effusion is not excluded.

**Q0 · 3 · VD · not_seen**

> VD: No pleural effusion is visible in the adequately assessed regions. The costophrenic angles are sharp, with no pleural fissure widening or lung lobe retraction. Only one projection is available, so there is no inter-view comparison. A small or localized effusion is not excluded.


### Case-010

**Q0-Joint · 1 · LL + VD · present**

> The displayed order is reversed relative to the supplied labels: the frontal (VD) view is first and the lateral (LL) view is second. On the lateral view, ventral pleural soft-tissue opacity partially obscures the ventral cardiac and diaphragmatic margins, with mild retraction of the adjacent aerated lung. On the VD view, thin caudal interlobar fissure lines support pleural fluid, although there is little peripheral lung retraction. Superimposition limits assessment of the ventral pleural space on the lateral view. The effusion is less conspicuous on the VD view, but this does not negate the lateral findings.

**Q0-Joint · 2 · LL + VD · present**

> Pleural effusion is visible on the lateral projection (second displayed image): ventral pleural soft-tissue opacity retracts the adjacent lung margins and partially obscures the cardiac silhouette. On the frontal projection (first displayed image), pleural fluid is less conspicuous, with subtle caudolateral opacity but no definite broad pleural separation. Superimposition limits assessment on the frontal view, which does not negate the lateral finding. The displayed projections are reversed relative to the stated order.

**Q0-Joint · 3 · LL + VD · present**

> The displayed order appears reversed: the first image is VD and the second is lateral. On the lateral view, ventral pleural soft-tissue opacity retracts the ventral lung margins and partially obscures the cardiac silhouette, consistent with pleural effusion. Forelimb superimposition limits assessment of the cranial thorax. On the VD view, pleural fluid is less conspicuous, without definite peripheral lung retraction or a widened fissure. The VD view does not independently confirm the effusion, but this does not negate the lateral finding.

**Q0 · 1 · LL · not_seen**

> The single image is labeled LL in the request but appears to be a frontal projection. In the assessable pleural regions, aerated lung extends to the thoracic wall without convincing lung-lobe retraction, widened pleural fissures, or a peripheral fluid opacity. Diaphragmatic overlap limits assessment of the caudal pleural recesses. No second view is available to assess for conflicting findings. A small effusion is not excluded.

**Q0 · 1 · VD · present**

> The single supplied image is lateral, despite being listed as VD. On the lateral view, ventral pleural soft-tissue opacity retracts the aerated lung margins and partially obscures the cardiac silhouette, supporting pleural effusion. No VD view is available for comparison, so the side and full extent of the effusion cannot be determined. There is no second view to assess for discordance.

**Q0 · 2 · LL · not_seen**

> The single image is labeled LL but appears to be a frontal projection, not a left lateral view. In the assessable pleural regions, there is no convincing pleural fissure widening, lung lobe retraction, or peripheral fluid opacity. Caudal pleural assessment is limited by diaphragmatic overlap. No second view is available to corroborate or conflict with these findings. A small effusion is not excluded.

**Q0 · 2 · VD · present**

> The single supplied image is a lateral projection, despite the VD label. Ventral pleural soft-tissue opacity separates the aerated lung margins from the sternum and partially obscures the cardiac silhouette, consistent with pleural effusion. Superimposition on the lateral view limits assessment of the volume and side-to-side distribution. No orthogonal view is available for comparison.

**Q0 · 3 · LL · not_seen**

> The single image is a frontal projection, despite the supplied LL label. No definite pleural fissure widening or lung margin retraction is visible in the assessable portions of the pleural space. Superimposition at the caudal costophrenic recesses limits assessment for a small effusion. No orthogonal view is available for comparison. Nonvisualization does not exclude a small effusion.

**Q0 · 3 · VD · present**

> The supplied image is a lateral projection, despite the VD label. On this view, ventral pleural soft-tissue opacity retracts the ventral lung margins and partially obscures the cardiac silhouette, consistent with pleural effusion. Superimposition on this single lateral view limits assessment of side and extent. No VD image is available for comparison.


### Case-011

**Q0-Joint · 1 · LL + DV · present**

> LL: Ventral pleural soft-tissue opacity separates rounded, retracted lung margins from the chest wall and partially obscures the cardiac and diaphragmatic margins, consistent with pleural effusion. Superimposition limits assessment of its extent. DV: The pleural opacity is less conspicuous, but there is mild peripheral blunting and a short fissural opacity that support the lateral finding. The DV view does not clearly establish the amount or side predominance of the fluid and does not contradict the positive LL finding.

**Q0-Joint · 2 · LL + DV · present**

> LL: Ventral pleural soft-tissue opacity separates the rounded, retracted lung margins from the thoracic wall and partially obscures the ventral cardiac silhouette. DV: A small interlobar fissure opacity and asymmetric peripheral soft-tissue opacity support pleural effusion, though the fluid is less conspicuous than on the LL view. Superimposition limits assessment of the cranial pleural space and precise localization of the fluid. The views do not conflict.

**Q0-Joint · 3 · LL + DV · present**

> LL: Ventral pleural soft-tissue opacity outlines rounded, retracted lung margins and partially obscures the ventral cardiac silhouette, supporting pleural effusion. DV: There is asymmetric soft-tissue opacity in the left cranial to mid hemithorax, but adjacent lung opacity and superimposition make the pleural component difficult to separate on this view. The effusion is more conspicuous on the LL view; the less definitive DV appearance does not negate the LL finding. Fluid volume and laterality cannot be reliably determined from these views.

**Q0 · 1 · LL · present**

> LL: Ventral pleural soft-tissue opacity retracts and rounds the adjacent lung margins and partially obscures the ventral cardiac and diaphragmatic silhouettes, consistent with pleural effusion. Only one projection is available, limiting assessment of laterality and volume. No additional view is available for comparison.

**Q0 · 1 · DV · present**

> DV: A soft-tissue opacity widens toward the lateral chest wall along an interlobar fissure on the left side of the image, consistent with a small amount of pleural fluid. The caudal lung fields remain largely aerated, which does not negate the focal finding. Only one projection is available, so fluid distribution and volume are difficult to assess; there is no orthogonal view for comparison.

**Q0 · 2 · LL · present**

> Left lateral (LL): Ventral pleural soft-tissue opacity retracts and rounds the adjacent aerated lung margins and partially obscures the ventral cardiac silhouette, consistent with pleural effusion. Only one projection is available; superimposition limits assessment of the fluid's extent and laterality. No additional view is available to assess for discordance.

**Q0 · 2 · DV · present**

> DV: A thin, tapered soft-tissue opacity extends inward from the lateral chest wall at the mid-thorax, consistent with fluid in an interlobar fissure. The caudal pleural margins show no large fluid accumulation. Only one projection is available, so the volume and distribution are difficult to assess and there is no orthogonal view for comparison.

**Q0 · 3 · LL · present**

> LL: Ventral pleural soft-tissue opacity separates rounded, retracted lung margins from the thoracic wall and partially obscures the ventral cardiac silhouette, consistent with pleural effusion. The dorsal lung remains aerated. Only one lateral view is available; superimposition limits assessment of laterality and extent. No additional view is available for comparison.

**Q0 · 3 · DV · uncertain**

> DV: A subtle peripheral soft-tissue opacity in the mid-thorax could represent a small amount of fluid in an interlobar fissure, but it overlaps the ribs and is not definitive. There is no convincing lung-lobe retraction or broad pleural fluid opacity. Only one projection is available, so there is no inter-view comparison. Trace or dependent fluid may not be visible on this view.


### Case-012

**Q0-Joint · 1 · LL + VD · present**

> LL: Ventral pleural soft-tissue opacity separates the aerated lung margins from the chest wall and partially obscures the cardiac silhouette, consistent with pleural effusion. VD: Peripheral pleural opacity and mild lung-margin retraction are most apparent along the left hemithorax, supporting the LL finding. Rotation on the VD view and superimposition on the LL view limit assessment of the amount and side-to-side distribution. No material conflict between views.

**Q0-Joint · 2 · LL + VD · present**

> LL: Ventral pleural soft-tissue opacity retracts the adjacent lung margins and partially obscures the cardiac and ventral diaphragmatic silhouettes, consistent with pleural effusion. VD: Subtle peripheral pleural opacity and blunting of the costophrenic recesses support the LL finding. Rotation on the VD view and superimposition on the LL view limit assessment of fluid volume and side predominance. The effusion is less conspicuous on VD, but the views do not conflict.

**Q0-Joint · 3 · LL + VD · present**

> LL: Ventral pleural soft-tissue opacity retracts and rounds the adjacent lung margins and partly obscures the cardiac and diaphragmatic silhouettes. VD: Peripheral pleural opacity and blunting of the costophrenic angles support the lateral finding. Rotation on the VD view and superimposition on the LL view limit assessment of fluid volume and side-to-side distribution. No material conflict between views.

**Q0 · 1 · LL · present**

> Left lateral (LL): Ventral pleural soft-tissue opacity separates the rounded, retracted lung margins from the thoracic wall and partially obscures the cardiac silhouette, consistent with pleural effusion. Only one projection is available, limiting assessment of the amount and distribution of fluid. No additional view is available to assess for conflicting findings.

**Q0 · 1 · VD · present**

> VD: Thin peripheral soft-tissue opacity separates the aerated lung margins from the thoracic wall, with blunting of the caudal costophrenic recesses, consistent with a small volume of pleural effusion. Mild rotation and the single projection limit assessment of its volume and distribution. No other view is available for comparison.

**Q0 · 2 · LL · present**

> Left lateral (LL): Ventral pleural soft-tissue opacity retracts the aerated lung margins from the chest wall and partially obscures the cardiac silhouette, consistent with pleural effusion. Only one projection is available, limiting assessment of the fluid's distribution and volume. No additional view is available to assess for conflicting findings.

**Q0 · 2 · VD · present**

> VD: Peripheral soft-tissue opacity separates the lung margins from the thoracic wall, with mild rounding of the caudolateral lung margins and blunting of the costophrenic angles. These findings support pleural effusion. Rotation and superimposition limit assessment of its volume and distribution. No additional view is available to assess for conflict.

**Q0 · 3 · LL · present**

> LL: Ventral pleural soft-tissue opacity separates the rounded, retracted lung margins from the thoracic wall and partially obscures the cardiac silhouette and ventral diaphragm, consistent with pleural effusion. Only one projection is available, limiting assessment of fluid volume and side-to-side distribution. No additional view is available to assess for conflict.

**Q0 · 3 · VD · present**

> VD: Peripheral soft-tissue opacity separates the lung margins from the lateral thoracic wall and blunts the caudal costophrenic recesses, consistent with pleural effusion. Rotation and forelimb superimposition limit assessment of the cranial pleural space. No other view is provided for comparison.
