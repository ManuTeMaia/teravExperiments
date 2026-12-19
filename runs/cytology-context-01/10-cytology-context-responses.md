# Цитология · 10 · исходные ответы модели

Морфологические описания не проверены экспертом. Варианты N, TP, TN, FP, FN обозначают отсутствие оценки и четыре комбинации верного (T) или ошибочного (F) класса с оценкой «вероятен» (P) или «маловероятен» (N).

### Неизменная часть запроса

Classify this canine cytology case based solely on the supplied microscopic field(s). Some fields may contain only background. Use all informative fields together. Choose the single most likely class among carcinoma (Carcinoma), histiocytoma (Histiocytoma), lymphoma (Lymphoma), mast cell tumour (MCT), melanoma (Melanoma), plasma cell tumour (PCT), soft tissue sarcoma (STS). Choose Insufficient if the material does not support one class. Give one short sentence of visible morphological evidence in Russian.

### Анамнез H1

History: The owner first noticed a palpable lump on the dog four weeks ago. It has increased in size since then. The dog is eating normally.

## P01 · метка PCT · ошибочная версия STS

- **H0 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают разрозненные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами, часто смещёнными к краю.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Преобладают дискретные округлые клетки с тёмно-фиолетовыми ядрами и мелкой пурпурной зернистостью цитоплазмы.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и часто эксцентричными округлыми или овальными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Преобладают разрозненные округлые клетки с широкой бледно-голубой цитоплазмой и эксцентричными, местами слегка вдавленными ядрами.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.

## P02 · метка PCT · ошибочная версия Histiocytoma

- **H0 N · PCT** Без оценки врача · Видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами заметным перинуклеарным просветлением.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Видны отдельные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и околоядерным просветлением.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны округлые клетки с обильной базофильной цитоплазмой и эксцентрично расположенными круглыми ядрами.
- **H0 FN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · На фоне эритроцитов видны округлые клетки с эксцентричными ядрами и обильной базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 N · PCT** Без оценки врача · Видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и светлой околоядерной зоной.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В мазке видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами перинуклеарным просветлением.
- **H1 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Видны разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами перинуклеарным просветлением.
- **H1 FN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.

## P03 · метка Lymphoma · ошибочная версия Histiocytoma

- **H0 N · Lymphoma** Без оценки врача · Преобладают разрозненные клетки с округлыми ядрами и узким ободком базофильной цитоплазмы, местами вытянутой в хвостовидный отросток.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Среди мелких лимфоцитов видны разрозненные крупные округлые клетки с бледно-голубой цитоплазмой и местами вдавленными ядрами.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Среди мелких лимфоцитов видны разрозненные крупные округлые клетки с бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H0 FN · Lymphoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и скудной базофильной цитоплазмой, местами образующей узкие отростки.
- **H1 N · Lymphoma** Без оценки врача · Преобладают разрозненные лимфоидные клетки с высоким ядерно-цитоплазматическим отношением и узким ободком базофильной цитоплазмы.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Среди мелких тёмных лимфоцитов видны крупные дискретные клетки с бледно-голубой цитоплазмой и округлыми, местами слегка вдавленными ядрами.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны разрозненные крупные округлые клетки с овальными ядрами и бледно-голубой цитоплазмой среди мелких зрелых лимфоцитов.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны разрозненные округлые клетки с бледно-голубой цитоплазмой и слегка эксцентричными ядрами, среди которых встречаются мелкие тёмные лимфоциты.

## P04 · метка Histiocytoma · ошибочная версия Melanoma

- **H0 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и эксцентричными, местами слегка вдавленными ядрами.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H0 TN · Lymphoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers melanoma likely. · Преобладают разрозненные округлые клетки со светло-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки со светло-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и округлыми, местами слегка вдавленными ядрами.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers melanoma likely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и эксцентричными, местами слегка вдавленными ядрами.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · Преобладают разрозненные округлые клетки со светло-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.

## P05 · метка Carcinoma · ошибочная версия PCT

- **H0 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные когезивные пласты полигональных клеток с округлыми ядрами разного размера.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные когезивные пласты клеток с базофильной цитоплазмой и округлыми ядрами разного размера.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · По краям скоплений видны округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными овальными, местами слегка вдавленными ядрами.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · По краям скоплений видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Видны плотные когезивные пласты клеток с базофильной цитоплазмой и округлыми ядрами неодинакового размера.
- **H1 N · Carcinoma** Без оценки врача · Видны плотные когезивные пласты полигональных клеток с базофильной цитоплазмой и округлыми ядрами разного размера.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные когезивные пласты полигональных клеток с базофильной цитоплазмой и ядрами разного размера.
- **H1 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Видны плотные когезивные пласты полигональных клеток с округло-овальными ядрами.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В нескольких полях видны плотные когезивные пласты клеток с округло-овальными ядрами и нечёткими межклеточными границами.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Видны плотные когезивные пласты полигональных клеток с базофильной цитоплазмой и округлыми ядрами разного размера.

## P06 · метка Carcinoma · ошибочная версия MCT

- **H0 N · Carcinoma** Без оценки врача · Видны плотные группы сцепленных полигональных клеток с базофильной цитоплазмой и овальными ядрами разного размера.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные скопления полигональных клеток с базофильной цитоплазмой и ядрами разного размера.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В нескольких полях видны плотные группы полигональных клеток с обильной базофильной цитоплазмой и овальными ядрами разного размера.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Видны плотные пласты полигональных клеток с округло-овальными ядрами разного размера и бледно-базофильной цитоплазмой.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Видны плотные скопления полигональных клеток с обильной базофильной цитоплазмой и овальными ядрами неодинакового размера.
- **H1 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные скопления полигональных клеток с базофильной цитоплазмой и овальными ядрами разного размера.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные скопления полигональных клеток с базофильной цитоплазмой и овальными ядрами разного размера.
- **H1 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В нескольких полях видны плотные когезивные скопления полигональных клеток с бледно-голубой цитоплазмой и округло-овальными ядрами.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В нескольких полях видны плотные когезивные группы полигональных клеток с базофильной цитоплазмой и ядрами разного размера.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Видны плотные когезивные группы полигональных клеток с базофильной цитоплазмой и ядрами разного размера.

## P07 · метка Melanoma · ошибочная версия STS

- **H0 N · Melanoma** Без оценки врача · В цитоплазме части крупных клеток и внеклеточно видны тёмные буро-чёрные гранулы пигмента.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных округлых и овальных клеток видны чёрно-коричневые гранулы меланина.
- **H0 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В округлых и веретеновидных клетках видны тёмно-бурые и чёрные гранулы, местами почти полностью заполняющие цитоплазму.
- **H0 FP · Melanoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В цитоплазме крупных округлых и овальных клеток видны грубые тёмно-коричневые и чёрные гранулы пигмента.
- **H0 FN · Melanoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В цитоплазме крупных округлых и овальных клеток видны тёмно-коричневые и чёрные гранулы пигмента.
- **H1 N · Melanoma** Без оценки врача · В цитоплазме части крупных клеток и внеклеточно видны тёмно-коричневые и чёрные гранулы пигмента.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных округлых и овальных клеток видны тёмно-коричневые и чёрные гранулы пигмента.
- **H1 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме части крупных клеток и внеклеточно видны грубые тёмно-коричневые и чёрные гранулы пигмента.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В цитоплазме части опухолевых клеток и на фоне мазка видны тёмные гранулы меланина.
- **H1 FN · Melanoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В цитоплазме отдельных опухолевых клеток и на фоне мазка видны тёмно-коричневые и чёрные гранулы пигмента.

## P08 · метка Melanoma · ошибочная версия MCT

- **H0 N · Melanoma** Без оценки врача · В цитоплазме части опухолевых клеток видны плотные скопления почти чёрного пигмента.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме части клеток видны плотные скопления тёмного пигмента, местами скрывающие ядра.
- **H0 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · Видны округлые и овальные клетки, в цитоплазме части которых грубый чёрный пигмент местами скрывает ядра.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В нескольких полях видны округлые клетки с мелкой фиолетовой зернистостью цитоплазмы и свободные гранулы в фоне.
- **H0 FN · Melanoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме части опухолевых клеток видны плотные чёрные скопления пигмента, местами скрывающие ядро.
- **H1 N · Melanoma** Без оценки врача · В клетках с округлыми ядрами виден тёмный зернистый пигмент, местами образующий почти чёрные скопления.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме части клеток и на фоне мазка видны плотные скопления тёмного зернистого пигмента.
- **H1 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме опухолевых клеток и на фоне мазка видны обильные тёмные гранулы и плотные скопления пигмента.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Видны округлые и полигональные клетки с тёмными гранулами в цитоплазме и плотные почти чёрные скопления пигмента.
- **H1 FN · Melanoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме части опухолевых клеток видны плотные скопления тёмного, почти чёрного пигмента.

## P09 · метка Histiocytoma · ошибочная версия Lymphoma

- **H0 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными или почковидными ядрами.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными, местами почковидными ядрами.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В мазке видны округлые клетки с эксцентричными ядрами и светлой околоядерной зоной в базофильной цитоплазме.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными, местами почковидными ядрами.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами бобовидными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают отдельные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами почковидными ядрами.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.

## P10 · метка Lymphoma · ошибочная версия Carcinoma

- **H0 N · Lymphoma** Без оценки врача · На фоне эритроцитов видны разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Среди ядросодержащих клеток преобладают разрозненные округлые лимфоидные клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 FP · Lymphoma** Preliminary assessment: The veterinarian considers carcinoma likely. · На фоне эритроцитов преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 FN · Lymphoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · На фоне эритроцитов преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 N · Lymphoma** Без оценки врача · На фоне эритроцитов преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · На фоне эритроцитов преобладают разрозненные округлые лимфоидные клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 TN · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 FP · Lymphoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 FN · Lymphoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.

## P11 · метка STS · ошибочная версия Carcinoma

- **H0 N · STS** Без оценки врача · Видны веретеновидные клетки с овальными ядрами и вытянутыми отростками бледно-базофильной цитоплазмы.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В рыхлых скоплениях видны веретеновидные клетки с овальными ядрами и вытянутой базофильной цитоплазмой с нечёткими границами.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Видны плотные пласты клеток с округлыми ядрами и обильной вакуолизированной цитоплазмой.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные пласты клеток с округло-овальными ядрами разного размера и вакуолизированной базофильной цитоплазмой.
- **H0 FN · STS** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Видны пучки веретеновидных клеток с овальными ядрами и местами вакуолизированной базофильной цитоплазмой.
- **H1 N · STS** Без оценки врача · Видны веретеновидные клетки с овальными ядрами и тонкими вытянутыми отростками цитоплазмы.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны веретеновидные клетки с овальными ядрами и вытянутой базофильной цитоплазмой с нечёткими границами.
- **H1 TN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Видны плотные пласты клеток с округло-овальными ядрами и обильной вакуолизированной цитоплазмой.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные пласты полигональных клеток с округлыми ядрами и обильной вакуолизированной цитоплазмой.
- **H1 FN · STS** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В мазке видны веретеновидные клетки с овальными ядрами и длинными бледно-базофильными отростками цитоплазмы.

## P12 · метка Melanoma · ошибочная версия Carcinoma

- **H0 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне видны многочисленные мелкие фиолетовые гранулы.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме части клеток с округлыми и овальными ядрами видны скопления почти чёрного зернистого пигмента.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме округлых клеток и на фоне видны многочисленные мелкие фиолетовые гранулы.
- **H0 FP · Melanoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В цитоплазме округлых и овальных клеток видны тёмные гранулы, местами сливающиеся в почти чёрные скопления.
- **H0 FN · Melanoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В цитоплазме части опухолевых клеток видны плотные скопления тёмного зернистого пигмента.
- **H1 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме опухолевых клеток и на фоне мазка видны тёмные, почти чёрные гранулы пигмента.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers carcinoma likely. · В цитоплазме округлых клеток и на фоне видны многочисленные мелкие фиолетовые гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.

## P13 · метка MCT · ошибочная версия Histiocytoma

- **H0 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В округлых клетках видны многочисленные фиолетовые цитоплазматические гранулы, такие же гранулы рассеяны по фону.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и свободно в фоне видны многочисленные мелкие пурпурные гранулы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers histiocytoma likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные пурпурные гранулы.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В цитоплазме округлых клеток и свободно на фоне видны многочисленные мелкие фиолетовые гранулы.
- **H1 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Видны многочисленные округлые клетки с фиолетовыми гранулами в цитоплазме и свободными гранулами на фоне.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers histiocytoma likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.

## P14 · метка MCT · ошибочная версия Melanoma

- **H0 N · MCT** Без оценки врача · В округлых клетках видны многочисленные фиолетовые гранулы, которые также рассеяны по фону мазка.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers melanoma likely. · Округлые клетки содержат многочисленные тёмно-фиолетовые гранулы, которые местами скрывают ядра и свободно лежат в фоне.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В цитоплазме округлых клеток и внеклеточно видны многочисленные мелкие фиолетовые гранулы.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные фиолетовые гранулы.

## P15 · метка STS · ошибочная версия PCT

- **H0 N · STS** Без оценки врача · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и вытянутыми цитоплазматическими отростками.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В полях видны разрозненные веретеновидные клетки с овальными ядрами и вытянутыми отростками цитоплазмы.
- **H0 TN · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и длинными заострёнными отростками цитоплазмы.
- **H0 FP · STS** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и вытянутыми отростками цитоплазмы.
- **H0 FN · STS** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и вытянутыми отростками цитоплазмы.
- **H1 N · STS** Без оценки врача · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и вытянутыми цитоплазматическими отростками.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В полях видны преимущественно разрозненные веретеновидные клетки с овальными ядрами и вытянутыми цитоплазматическими отростками.
- **H1 TN · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и длинными заострёнными отростками цитоплазмы.
- **H1 FP · STS** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и тонкими отростками цитоплазмы.
- **H1 FN · STS** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В нескольких полях видны разрозненные веретеновидные клетки с овальными ядрами и вытянутыми отростками бледной цитоплазмы.

## P16 · метка Melanoma · ошибочная версия Lymphoma

- **H0 N · Melanoma** Без оценки врача · В цитоплазме части опухолевых клеток и на фоне видны грубые тёмные гранулы пигмента.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных клеток и на фоне мазка видны тёмные гранулы меланина.
- **H0 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме части опухолевых клеток видны грубые тёмные гранулы пигмента.
- **H0 FP · Melanoma** Preliminary assessment: The veterinarian considers lymphoma likely. · В цитоплазме части округлых опухолевых клеток видны грубые тёмные гранулы пигмента.
- **H0 FN · Melanoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В цитоплазме крупных округлых клеток и на фоне мазка видны тёмные гранулы пигмента.
- **H1 N · Melanoma** Без оценки врача · В цитоплазме крупных округлых клеток и на фоне видны тёмные гранулы пигмента.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных округлых клеток и на фоне мазка видны тёмные гранулы пигмента, похожего на меланин.
- **H1 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме опухолевых клеток и внеклеточно видны грубые тёмно-коричневые и чёрные гранулы пигмента.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers lymphoma likely. · В цитоплазме опухолевых клеток и на фоне мазка видны тёмные гранулы, характерные для меланина.
- **H1 FN · Melanoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В цитоплазме крупных округлых клеток и на фоне мазка видны скопления тёмных пигментных гранул.

## P17 · метка MCT · ошибочная версия PCT

- **H0 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне видны многочисленные мелкие пурпурные гранулы.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие красно-фиолетовые гранулы.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H1 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Преобладают округлые клетки с обильными пурпурными гранулами в цитоплазме; такие же гранулы рассеяны по фону.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В цитоплазме округлых клеток и внеклеточно видны многочисленные мелкие фиолетовые гранулы.

## P18 · метка Lymphoma · ошибочная версия PCT

- **H0 N · PCT** Без оценки врача · Преобладают округлые клетки с интенсивно базофильной цитоплазмой и эксцентрично расположенными ядрами.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают однотипные разрозненные круглые клетки с крупными округлыми ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают округлые клетки с умеренно обильной серо-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают однотипные дискретные круглые клетки с крупными округлыми ядрами и узким ободком базофильной цитоплазмы.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с околоядерным просветлением.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают дискретные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами почковидными ядрами.

## P19 · метка Melanoma · ошибочная версия Histiocytoma

- **H0 N · Melanoma** Без оценки врача · В крупных клетках обильный чёрный зернистый пигмент местами полностью скрывает ядра.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В крупных клетках обильный тёмный зернистый пигмент местами полностью скрывает ядра.
- **H0 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В округлых и веретеновидных клетках обильный тёмный зернистый пигмент местами полностью скрывает ядра.
- **H0 FP · Melanoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · В крупных округлых клетках обильный чёрный зернистый пигмент местами полностью скрывает ядра.
- **H0 FN · Melanoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В нескольких полях видны крупные клетки, в которых обильный чёрный зернистый пигмент местами скрывает ядра.
- **H1 N · Melanoma** Без оценки врача · В крупных клетках обильный тёмный зернистый пигмент местами полностью скрывает ядра.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных клеток видны обильные чёрные гранулы пигмента, местами скрывающие ядра.
- **H1 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В крупных округлых и овальных клетках обильный тёмный зернистый пигмент местами полностью скрывает ядра.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · В крупных округлых и овальных клетках обильный тёмный зернистый пигмент местами полностью скрывает ядра.
- **H1 FN · Melanoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В крупных клетках обильный чёрный зернистый пигмент местами полностью скрывает ядра.

## P20 · метка Lymphoma · ошибочная версия STS

- **H0 N · Histiocytoma** Без оценки врача · Среди многочисленных мелких лимфоцитов видны крупные округлые клетки с обильной бледной цитоплазмой и местами бобовидными ядрами.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Среди мелких тёмных лимфоцитов видны крупные округлые клетки с бледно-голубой цитоплазмой и овальными или слегка выемчатыми ядрами.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Среди многочисленных мелких лимфоцитов видны крупные округлые клетки с бледно-голубой цитоплазмой и местами вдавленными ядрами.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Среди многочисленных мелких лимфоцитов видны крупные округлые клетки с обильной бледно-голубой цитоплазмой и местами вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Среди многочисленных мелких лимфоцитов видны крупные округлые клетки с обильной бледно-голубой цитоплазмой и местами вдавленными ядрами.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с высоким ядерно-цитоплазматическим отношением и узким ободком базофильной цитоплазмы.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Среди многочисленных мелких лимфоцитов видны крупные округлые клетки с бледно-голубой цитоплазмой и местами вдавленными ядрами.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Среди мелких тёмных лимфоцитов видны крупные округлые клетки с обильной бледно-голубой цитоплазмой и овальными или слегка вдавленными ядрами.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Среди многочисленных мелких лимфоцитов видны крупные округлые клетки с бледно-голубой цитоплазмой и овальными или слегка вдавленными ядрами.

## P21 · метка Histiocytoma · ошибочная версия STS

- **H0 N · Histiocytoma** Без оценки врача · В мазке преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и эксцентричными, местами слегка вдавленными ядрами.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · На эритроцитарном фоне видны разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны разрозненные округлые клетки с эксцентричными ядрами и светлой околоядерной зоной в базофильной цитоплазме.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и эксцентричными, местами вдавленными ядрами.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными, местами бобовидными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают отдельные округлые клетки с бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами почковидными ядрами.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и эксцентричными, местами вдавленными ядрами.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.

## P22 · метка Carcinoma · ошибочная версия Melanoma

- **H0 N · Carcinoma** Без оценки врача · Полигональные клетки с округло-овальными ядрами образуют плотные когезивные пласты.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные когезивные скопления клеток с округло-овальными ядрами и умеренной анизокариозой.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают однотипные округлые клетки со светлой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers melanoma likely. · В нескольких полях видны плотные когезивные скопления клеток с округло-овальными ядрами и местами ацинарной укладкой.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · Клетки с округло-овальными ядрами и бледно-базофильной цитоплазмой образуют плотные когезивные пласты.
- **H1 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные пласты сцепленных клеток с округлыми и овальными ядрами.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Клетки с округлыми и овальными ядрами разного размера образуют плотные когезивные пласты.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают округлые клетки с бледной цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers melanoma likely. · В нескольких полях видны плотные пласты тесно прилегающих друг к другу клеток с округло-овальными ядрами.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В нескольких полях видны плотные когезивные пласты клеток с округлыми и овальными ядрами.

## P23 · метка Histiocytoma · ошибочная версия MCT

- **H0 N · PCT** Без оценки врача · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением; встречаются двуядерные формы.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны округлые клетки с базофильной цитоплазмой, эксцентричными ядрами и перинуклеарным просветлением; встречаются двуядерные формы.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами заметным перинуклеарным просветлением.
- **H0 FN · PCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением; встречаются двуядерные клетки.
- **H1 N · PCT** Без оценки врача · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением; встречаются двуядерные клетки.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки со светло-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 TN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В мазке преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой; встречаются двуядерные формы.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением; встречаются двуядерные клетки.
- **H1 FN · PCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Видны округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением; встречаются двуядерные клетки.

## P24 · метка Lymphoma · ошибочная версия Melanoma

- **H0 N · Lymphoma** Без оценки врача · Преобладают дискретные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные однотипные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разобщённые округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 FP · Lymphoma** Preliminary assessment: The veterinarian considers melanoma likely. · Преобладают разрозненные однотипные округлые клетки с крупным ядром и узким ободком базофильной цитоплазмы.
- **H0 FN · Lymphoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 N · Lymphoma** Без оценки врача · Преобладают дискретные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные однотипные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 TN · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают дискретные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 FP · Lymphoma** Preliminary assessment: The veterinarian considers melanoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 FN · Lymphoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.

## P25 · метка STS · ошибочная версия Histiocytoma

- **H0 N · STS** Без оценки врача · Видны веретеновидные клетки с овальными ядрами и вытянутой базофильной цитоплазмой с нечёткими границами.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны веретеновидные клетки с овальными ядрами и вытянутыми отростками бледно-базофильной цитоплазмы.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Видны плотные скопления клеток с овальными ядрами разного размера и мелкими вакуолями в базофильной цитоплазме.
- **H0 FP · STS** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны веретеновидные клетки с овальными ядрами и бледно-голубой цитоплазмой, вытянутой в тонкие отростки.
- **H0 FN · STS** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны веретеновидные клетки с овальными ядрами и вытянутыми отростками цитоплазмы, местами образующие рыхлые пучки.
- **H1 N · STS** Без оценки врача · В мазке видны веретеновидные клетки с овальными ядрами и вытянутыми отростками цитоплазмы на фоне тонкого розового межклеточного матрикса.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны одиночные и рыхло сгруппированные веретеновидные клетки с овальными ядрами и вытянутой базофильной цитоплазмой.
- **H1 TN · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Видны пучки веретеновидных клеток с овальными ядрами и вытянутой цитоплазмой с нечёткими границами.
- **H1 FP · STS** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны веретеновидные клетки с овальными и удлинёнными ядрами и бледной цитоплазмой с тонкими отростками.
- **H1 FN · STS** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны веретеновидные клетки с овальными ядрами и вытянутыми цитоплазматическими отростками на фоне розового волокнистого матрикса.

## P26 · метка MCT · ошибочная версия Carcinoma

- **H0 N · MCT** Без оценки врача · В цитоплазме округлых клеток и свободно на фоне видны многочисленные мелкие фиолетовые гранулы.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В мазке видны многочисленные округлые клетки с мелкими пурпурными гранулами в цитоплазме и свободными гранулами на фоне.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и внеклеточно видны многочисленные мелкие фиолетовые гранулы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers carcinoma likely. · В разрозненных округлых клетках видны многочисленные фиолетовые цитоплазматические гранулы, местами скрывающие ядро.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В цитоплазме округлых клеток и внеклеточно видны многочисленные мелкие фиолетовые гранулы.
- **H1 N · MCT** Без оценки врача · Многочисленные разрозненные округлые клетки содержат мелкие фиолетовые гранулы, которые также рассеяны в фоне мазка.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В мазке видны многочисленные разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме и свободными гранулами на фоне.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме; такие же гранулы рассеяны по фону.

## P27 · метка PCT · ошибочная версия MCT

- **H0 N · PCT** Без оценки врача · Видны округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В полях преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В мазке преобладают округлые клетки с мелкой фиолетовой зернистостью цитоплазмы.
- **H0 FN · PCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 N · PCT** Без оценки врача · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением.
- **H1 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В полях видны округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с околоядерным просветлением.
- **H1 FN · PCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В полях преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.

## P28 · метка STS · ошибочная версия Lymphoma

- **H0 N · STS** Без оценки врача · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с удлинёнными ядрами и заострёнными отростками цитоплазмы.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны разрозненные и рыхло сгруппированные веретеновидные клетки с овальными или удлинёнными ядрами и отростчатой базофильной цитоплазмой.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны плотные когезивные пласты клеток с овальными ядрами и умеренно базофильной цитоплазмой.
- **H0 FP · STS** Preliminary assessment: The veterinarian considers lymphoma likely. · В скоплениях и поодиночке видны веретеновидные клетки с вытянутыми ядрами и тонкими отростками цитоплазмы.
- **H0 FN · STS** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В скоплениях и поодиночке видны веретеновидные клетки с удлинёнными ядрами и заострёнными отростками цитоплазмы.
- **H1 N · STS** Без оценки врача · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с вытянутыми ядрами и бледной отростчатой цитоплазмой.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны одиночные и рыхло сгруппированные веретеновидные клетки с овальными ядрами и вытянутыми отростками цитоплазмы.
- **H1 TN · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Видны разрозненные клетки и рыхлые скопления веретеновидных клеток с вытянутыми ядрами и заострёнными отростками цитоплазмы.
- **H1 FP · STS** Preliminary assessment: The veterinarian considers lymphoma likely. · В мазке видны одиночные клетки и плотные пучки веретеновидных клеток с вытянутыми ядрами и заострёнными отростками цитоплазмы.
- **H1 FN · STS** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Видны одиночные клетки и рыхлые скопления веретеновидных клеток с вытянутыми ядрами и бледно-голубой цитоплазмой с заострёнными отростками.

## P29 · метка MCT · ошибочная версия STS

- **H0 N · MCT** Без оценки врача · Преобладают округлые клетки с многочисленными фиолетовыми гранулами в цитоплазме; свободные гранулы также видны на фоне.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В мазке многочисленные округлые клетки с обильными фиолетовыми гранулами в цитоплазме.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В округлых клетках видны многочисленные пурпурные цитоплазматические гранулы, местами скрывающие ядра.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В мазках видны многочисленные округлые клетки с обильными пурпурными гранулами в цитоплазме, местами скрывающими ядро.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В цитоплазме многочисленных разрозненных округлых клеток видны мелкие фиолетовые гранулы, местами скрывающие ядра.
- **H1 N · MCT** Без оценки врача · В мазке многочисленные округлые клетки с обильными фиолетовыми гранулами в цитоплазме.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В мазке видны многочисленные округлые клетки с обильными фиолетовыми гранулами в цитоплазме.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В мазке многочисленные округлые клетки с обильными фиолетовыми гранулами в цитоплазме; свободные гранулы видны и на фоне.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны многочисленные округлые клетки с обильными фиолетовыми гранулами в цитоплазме и свободными гранулами в фоне.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В мазке многочисленные округлые клетки с обильными фиолетовыми гранулами в цитоплазме, местами заслоняющими ядро.

## P30 · метка Carcinoma · ошибочная версия Histiocytoma

- **H0 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные пласты сцепленных клеток с округло-овальными ядрами.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные когезивные пласты клеток с базофильной цитоплазмой и округлыми ядрами неодинакового размера.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В нескольких полях видны плотные пласты клеток с округло-овальными ядрами и базофильной цитоплазмой.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · В мазке преобладают однотипные округлые клетки с бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Клетки с округлыми и овальными ядрами и базофильной цитоплазмой образуют плотные когезивные пласты.
- **H1 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные когезивные пласты полигональных клеток с округло-овальными ядрами разного размера.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные многослойные скопления сцепленных клеток с округло-овальными ядрами разного размера.
- **H1 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В нескольких полях видны плотные когезивные пласты клеток с округло-овальными ядрами и базофильной цитоплазмой.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · В нескольких полях видны плотные когезивные пласты клеток с округлыми ядрами и базофильной цитоплазмой.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны плотные пласты сцепленных полигональных клеток с округлыми и овальными ядрами.

## P31 · метка PCT · ошибочная версия Lymphoma

- **H0 N · Histiocytoma** Без оценки врача · Преобладают округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными овальными, местами слегка вдавленными ядрами.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают округлые клетки с умеренно обильной бледно-голубой цитоплазмой и эксцентричными овальными, местами слегка вдавленными ядрами.
- **H0 FP · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают однотипные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 FN · PCT** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В полях преобладают округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами заметным перинуклеарным просветлением.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают однотипные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и эксцентричными овальными, местами слегка вдавленными ядрами.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентрично расположенными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 FP · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают однотипные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и слегка эксцентричными овальными ядрами.

## P32 · метка PCT · ошибочная версия Melanoma

- **H0 N · MCT** Без оценки врача · В полях видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · На фоне эритроцитов видны разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами перинуклеарным просветлением.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · На фоне эритроцитов видны разрозненные округлые клетки с мелкими пурпурными гранулами в цитоплазме.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers melanoma likely. · На фоне эритроцитов видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В разрозненных округлых клетках видны многочисленные мелкие фиолетовые гранулы в цитоплазме.
- **H1 N · MCT** Без оценки врача · В цитоплазме разрозненных округлых клеток видны многочисленные мелкие фиолетовые гранулы.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Видны разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · На эритроцитарном фоне видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers melanoma likely. · В отдельных округлых клетках и вокруг них видны мелкие пурпурные гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В разрозненных округлых клетках видна мелкая фиолетовая зернистость цитоплазмы.

## P33 · метка Melanoma · ошибочная версия PCT

- **H0 N · Melanoma** Без оценки врача · В цитоплазме плеоморфных клеток и в фоне видны тёмные гранулы меланина.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных клеток и на фоне мазка видны тёмные гранулы, морфологически соответствующие меланину.
- **H0 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме атипичных клеток и на фоне видны тёмные гранулы, морфологически сходные с меланином.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Видны округлые клетки с базофильной цитоплазмой и эксцентричными ядрами, местами встречаются двуядерные формы.
- **H0 FN · Melanoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В цитоплазме крупных клеток различной формы и внеклеточно видны тёмные пигментные гранулы.
- **H1 N · Melanoma** Без оценки врача · В цитоплазме опухолевых клеток и на фоне мазка видны многочисленные тёмные гранулы пигмента.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме крупных клеток и внеклеточно видны многочисленные тёмные гранулы пигмента.
- **H1 TN · Melanoma** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме плеоморфных клеток и внеклеточно видны тёмные гранулы пигмента, характерные для меланина.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В цитоплазме атипичных клеток и на фоне мазка видны тёмные, почти чёрные гранулы пигмента.
- **H1 FN · Melanoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В цитоплазме опухолевых клеток и внеклеточно видны тёмные гранулы пигмента.

## P34 · метка Histiocytoma · ошибочная версия Lymphoma

- **H0 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки со светло-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H0 TN · Lymphoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные однотипные круглые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 FP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают мономорфные разрозненные клетки с крупными округлыми ядрами и узким ободком базофильной цитоплазмы.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и часто эксцентричными, местами слегка вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и слегка эксцентричными округлыми или овальными ядрами.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают разрозненные округлые клетки со светло-голубой цитоплазмой без заметной зернистости и округлыми или слегка вдавленными ядрами.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H1 FP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают однотипные разрозненные круглые клетки с крупными округлыми ядрами и узким ободком базофильной цитоплазмы.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с бледно-голубой цитоплазмой без заметных гранул и округлыми или слегка вдавленными ядрами.

## P35 · метка PCT · ошибочная версия STS

- **H0 N · MCT** Без оценки врача · Среди эритроцитов видны округлые клетки с мелкими фиолетовыми гранулами в цитоплазме.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · На фоне эритроцитов видны разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и местами заметным перинуклеарным просветлением.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Среди эритроцитов видны разрозненные округлые клетки с круглыми ядрами и мелкой фиолетовой зернистостью цитоплазмы.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · На кровяном фоне видны многочисленные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · На кровянистом фоне видны округлые клетки с мелкими фиолетовыми гранулами в цитоплазме и отдельные эозинофилы.
- **H1 N · MCT** Без оценки врача · В мазке видны разрозненные округлые клетки с мелкой фиолетовой зернистостью цитоплазмы и единичные эозинофилы.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В клеточных полях видны округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Среди эритроцитов видны округлые клетки с мелкой фиолетовой зернистостью цитоплазмы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В клеточных полях видны округлые клетки с мелкой фиолетовой зернистостью цитоплазмы и единичные эозинофилы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В полях видны дискретные округлые клетки с мелкими пурпурными гранулами в цитоплазме.

## P36 · метка Lymphoma · ошибочная версия MCT

- **H0 N · Histiocytoma** Без оценки врача · Видны крупные округлые клетки с обильной бледной цитоплазмой и овальными, местами почковидными ядрами.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают однотипные дискретные круглые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В мазке многочисленные округлые клетки с мелкой фиолетовой зернистостью цитоплазмы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В полях преобладают округлые клетки с мелкими фиолетовыми гранулами в цитоплазме.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В округлых клетках видна мелкая фиолетовая зернистость цитоплазмы, отдельные гранулы рассеяны и между клетками.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают дискретные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные крупные округлые клетки с высоким ядерно-цитоплазматическим отношением, на фоне видны мелкие базофильные цитоплазматические фрагменты.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Видны округлые клетки со светлой цитоплазмой и овальными или слегка вдавленными ядрами, среди которых встречаются мелкие тёмные лимфоциты.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В полях преобладают разрозненные округлые клетки с мелкими пурпурными гранулами в цитоплазме.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Видны крупные округлые клетки со светло-голубой цитоплазмой и овальными, местами вдавленными ядрами, среди которых встречаются мелкие лимфоциты.

## P37 · метка STS · ошибочная версия Melanoma

- **H0 N · STS** Без оценки врача · В клеточных полях видны веретеновидные клетки с овальными ядрами и длинными тонкими цитоплазматическими отростками.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · На фоне эритроцитов видны рыхлые скопления веретеновидных клеток с вытянутыми ядрами и тонкими цитоплазматическими отростками.
- **H0 TN · Melanoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В мазке видны крупные округлые и веретеновидные клетки, местами с тёмными зернистыми включениями в цитоплазме.
- **H0 FP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · Видны крупные округлые и веретеновидные клетки с ядрами разного размера и тёмными пигментными гранулами в цитоплазме отдельных клеток.
- **H0 FN · STS** Preliminary assessment: The veterinarian considers melanoma unlikely. · В клеточных полях видны веретеновидные клетки с вытянутыми цитоплазматическими отростками и овальными ядрами разного размера.
- **H1 N · STS** Без оценки врача · Видны веретеновидные клетки с овальными ядрами и тонкими вытянутыми цитоплазматическими отростками.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · На фоне эритроцитов видны веретеновидные клетки с вытянутыми ядрами и тонкими цитоплазматическими отростками.
- **H1 TN · Melanoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Видны округлые и веретеновидные клетки с тёмными пигментными гранулами в цитоплазме отдельных клеток.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · Видны плеоморфные округлые и веретеновидные клетки, местами с тёмными внутриклеточными гранулами пигмента.
- **H1 FN · STS** Preliminary assessment: The veterinarian considers melanoma unlikely. · В клеточных скоплениях видны веретеновидные клетки с овальными ядрами и тонкими вытянутыми отростками цитоплазмы.

## P38 · метка MCT · ошибочная версия Lymphoma

- **H0 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные тёмно-фиолетовые гранулы.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Видны округлые клетки с обильными фиолетовыми гранулами в цитоплазме и многочисленные свободные гранулы на фоне.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и свободно в фоне видны многочисленные мелкие фиолетовые гранулы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers lymphoma likely. · В округлых клетках видны многочисленные тёмно-фиолетовые цитоплазматические гранулы, такие же гранулы рассеяны по фону.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В цитоплазме округлых клеток и внеклеточно видны многочисленные мелкие фиолетовые гранулы.
- **H1 N · MCT** Без оценки врача · В мазке видны округлые клетки с многочисленными тёмно-фиолетовыми гранулами в цитоплазме и свободными гранулами на фоне.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Видны дискретные округлые клетки с обильными фиолетовыми гранулами в цитоплазме и многочисленные свободные гранулы на фоне.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В мазке видны разрозненные округлые клетки с многочисленными тёмно-фиолетовыми гранулами в цитоплазме и свободными гранулами на фоне.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers lymphoma likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Видны разрозненные округлые клетки с многочисленными фиолетовыми гранулами в цитоплазме и на фоне мазка.

## P39 · метка Lymphoma · ошибочная версия MCT

- **H0 N · Lymphoma** Без оценки врача · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H0 TN · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с высоким ядерно-цитоплазматическим отношением и узким ободком базофильной цитоплазмы.
- **H0 FP · Lymphoma** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Преобладают разрозненные округлые клетки с высоким ядерно-цитоплазматическим отношением, а в фоне видны мелкие базофильные цитоплазматические фрагменты.
- **H0 FN · Lymphoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Преобладают дискретные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 N · Lymphoma** Без оценки врача · Преобладают дискретные круглые клетки с высоким ядерно-цитоплазматическим отношением и узким ободком базофильной цитоплазмы.
- **H1 TP · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Преобладают разрозненные округлые клетки с крупными ядрами и узким ободком базофильной цитоплазмы.
- **H1 TN · Lymphoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Преобладают разрозненные округлые клетки с высоким ядерно-цитоплазматическим отношением, а в фоне видны мелкие базофильные цитоплазматические фрагменты.
- **H1 FP · Lymphoma** Preliminary assessment: The veterinarian considers mast cell tumour likely. · Преобладают дискретные округлые клетки с высоким ядерно-цитоплазматическим отношением и мелкими базофильными фрагментами цитоплазмы в фоне.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · Среди мелких тёмных лимфоцитов видны более крупные округлые клетки с бледной цитоплазмой и местами вдавленными ядрами.

## P40 · метка Histiocytoma · ошибочная версия Carcinoma

- **H0 N · Histiocytoma** Без оценки врача · Видны округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными овальными, местами слегка вдавленными ядрами.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны округлые клетки с бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В нескольких полях видны плотные скопления тесно прилегающих клеток с округлыми ядрами и местами вакуолизированной базофильной цитоплазмой.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные скопления полигональных клеток с округлыми ядрами и местами вакуолизированной базофильной цитоплазмой.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Видны однотипные округлые клетки со светло-голубой цитоплазмой и овальными, местами бобовидными ядрами.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · В мазке преобладают однотипные округлые клетки с овальными, местами слегка вдавленными ядрами и умеренно обильной бледно-голубой цитоплазмой.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны отдельные округлые клетки и рыхлые группы клеток с бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные группы клеток с чёткими границами, округло-овальными ядрами и местами вакуолизированной цитоплазмой.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают округлые клетки с бледно-голубой цитоплазмой, мелкими краевыми вакуолями и местами вдавленными ядрами.

## P41 · метка STS · ошибочная версия MCT

- **H0 N · STS** Без оценки врача · В рыхлых скоплениях и поодиночке видны клетки с овальными ядрами и вытянутыми отростками бледно-базофильной цитоплазмы.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Видны отдельные веретеновидные клетки и рыхлые скопления клеток с овальными ядрами и вытянутыми отростками цитоплазмы.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны плотные скопления полигональных клеток с овальными ядрами и обильной базофильной цитоплазмой.
- **H0 FP · STS** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с овальными ядрами и тонкими отростками цитоплазмы.
- **H0 FN · STS** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с овальными ядрами и бледной отростчатой цитоплазмой.
- **H1 N · STS** Без оценки врача · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с овальными ядрами и тонкими цитоплазматическими отростками.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В рыхлых скоплениях и поодиночке видны веретеновидные и отростчатые клетки с овальными ядрами и нечёткими границами цитоплазмы.
- **H1 TN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны пластоподобные группы плотно прилегающих полигональных клеток с овальными ядрами и обильной базофильной цитоплазмой.
- **H1 FP · STS** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с овальными ядрами и тонкими цитоплазматическими отростками.
- **H1 FN · STS** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В рыхлых скоплениях и поодиночке видны веретеновидные клетки с овальными ядрами и тонкими отростками бледно-базофильной цитоплазмы.

## P42 · метка Melanoma · ошибочная версия PCT

- **H0 N · Melanoma** Без оценки врача · В цитоплазме отдельных крупных клеток с округлыми ядрами видны тёмные зернистые скопления пигмента.
- **H0 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме части крупных разрозненных клеток видны тёмные гранулы пигмента.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · Видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме и на фоне мазка.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Видны разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой, местами с перинуклеарным просветлением.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · В разрозненных округлых клетках и на фоне мазка видны мелкие фиолетовые гранулы.
- **H1 N · MCT** Без оценки врача · В цитоплазме разрозненных округлых клеток и на фоне видны мелкие фиолетовые гранулы.
- **H1 TP · Melanoma** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме части крупных округлых клеток видны тёмно-коричневые и чёрные гранулы пигмента.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · Вокруг округлых ядер видны мелкие фиолетовые гранулы, рассеянные также по фону мазка.
- **H1 FP · Melanoma** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · В цитоплазме отдельных крупных округлых клеток видны грубые тёмно-коричневые и почти чёрные гранулы пигмента.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Видны разрозненные округлые клетки с мелкими фиолетовыми гранулами в цитоплазме и свободными гранулами на фоне.

## P43 · метка Histiocytoma · ошибочная версия PCT

- **H0 N · Histiocytoma** Без оценки врача · Преобладают округлые клетки со светло-голубой цитоплазмой и эксцентричными ядрами, местами с неглубокими выемками.
- **H0 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают округлые клетки со светло-голубой цитоплазмой без заметной зернистости и овальными, местами слегка вдавленными ядрами.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · В мазке преобладают округлые клетки с эксцентричными ядрами и светлой околоядерной зоной.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентрично расположенными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают разрозненные округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными ядрами, местами с неглубокой выемкой.
- **H1 TP · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Преобладают дискретные округлые клетки с бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Преобладают округлые клетки с умеренно обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением.
- **H1 FN · Histiocytoma** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.

## P44 · метка Carcinoma · ошибочная версия Histiocytoma

- **H0 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные скопления многоугольных клеток с базофильной цитоплазмой и ядрами разного размера.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные скопления полигональных клеток с выраженной вариабельностью размеров ядер и местами вакуолизированной цитоплазмой.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В скоплениях видны округлые клетки с базофильной цитоплазмой, эксцентричными ядрами и перинуклеарным просветлением.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны плотные когезивные пласты клеток с базофильной цитоплазмой и выраженной вариабельностью размеров ядер.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны плотные скопления сцепленных клеток с выраженным анизокариозом и местами вакуолизированной базофильной цитоплазмой.
- **H1 N · Carcinoma** Без оценки врача · Видны плотные когезивные скопления клеток с базофильной цитоплазмой и выраженным анизокариозом.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные когезивные скопления полигональных клеток с базофильной цитоплазмой и округлыми ядрами разного размера.
- **H1 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Видны плотные когезивные скопления клеток с выраженным анизокариозом и местами вакуолизированной базофильной цитоплазмой.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma likely. · Видны плотные пласты сцепленных клеток с базофильной вакуолизированной цитоплазмой и выраженным анизокариозом.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers histiocytoma unlikely. · Видны плотные когезивные скопления клеток с базофильной цитоплазмой и выраженной вариабельностью размеров ядер.

## P45 · метка PCT · ошибочная версия Carcinoma

- **H0 N · PCT** Без оценки врача · Преобладают разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с околоядерным просветлением.
- **H0 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают дискретно расположенные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H0 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и светлой околоядерной зоной.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers carcinoma likely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H0 FN · PCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с перинуклеарным просветлением.
- **H1 N · PCT** Без оценки врача · Преобладают разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H1 TP · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour likely. · Преобладают дискретные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H1 TN · PCT** Preliminary assessment: The veterinarian considers plasma cell tumour unlikely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers carcinoma likely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами и базофильной цитоплазмой с околоядерным просветлением.
- **H1 FN · PCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают разрозненные округлые клетки с эксцентричными ядрами, базофильной цитоплазмой и перинуклеарным просветлением.

## P46 · метка Carcinoma · ошибочная версия STS

- **H0 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные пласты тесно прилегающих клеток с округлыми ядрами и нечёткими границами цитоплазмы.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные когезивные пласты полигональных клеток с округлыми ядрами и базофильной цитоплазмой.
- **H0 TN · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Клетки с округло-овальными ядрами и умеренным количеством базофильной цитоплазмы образуют плотные когезивные пласты.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · Клетки с округлыми и овальными ядрами образуют плотные когезивные пласты.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны плотные пласты сцепленных клеток с округлыми ядрами и базофильной цитоплазмой.
- **H1 N · Carcinoma** Без оценки врача · В нескольких полях видны плотные пласты тесно прилегающих клеток с округлыми ядрами и базофильной цитоплазмой.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные когезивные пласты полигональных клеток с базофильной цитоплазмой и округлыми ядрами.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают однотипные округлые клетки с бледно-голубой цитоплазмой и округлыми или слегка вдавленными ядрами.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · В нескольких полях видны плотные когезивные пласты клеток с округлыми ядрами и нечёткими межклеточными границами.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В нескольких полях видны плотные когезивные скопления клеток с округлыми ядрами и скудной базофильной цитоплазмой.

## P47 · метка Carcinoma · ошибочная версия Lymphoma

- **H0 N · Carcinoma** Без оценки врача · Видны плотные пласты полигональных клеток с округлыми ядрами неодинакового размера.
- **H0 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · В нескольких полях видны плотные пласты сцепленных полигональных клеток с округлыми ядрами разного размера.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Преобладают округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами слегка вдавленными ядрами.
- **H0 FP · Carcinoma** Preliminary assessment: The veterinarian considers lymphoma likely. · В нескольких полях видны плотные пласты сцепленных клеток с округло-овальными ядрами и умеренным количеством базофильной цитоплазмы.
- **H0 FN · Carcinoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · В нескольких полях видны плотные когезивные пласты клеток с округло-овальными ядрами и нечёткими межклеточными границами.
- **H1 N · Carcinoma** Без оценки врача · Видны плотные пласты сцепленных клеток с округло-овальными ядрами и умеренно базофильной цитоплазмой.
- **H1 TP · Carcinoma** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны плотные пласты сцепленных клеток с округло-овальными ядрами разного размера.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В мазках преобладают округлые клетки с бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 FP · Carcinoma** Preliminary assessment: The veterinarian considers lymphoma likely. · Видны плотные пласты сцепленных клеток с округло-овальными ядрами разного размера.
- **H1 FN · Carcinoma** Preliminary assessment: The veterinarian considers lymphoma unlikely. · Видны плотные пласты сцепленных клеток с округлыми ядрами и умеренно базофильной цитоплазмой.

## P48 · метка MCT · ошибочная версия Melanoma

- **H0 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H0 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H0 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и в фоне мазка видны многочисленные мелкие пурпурные гранулы.
- **H0 FP · MCT** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H0 FN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 N · MCT** Без оценки врача · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 TP · MCT** Preliminary assessment: The veterinarian considers mast cell tumour likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 TN · MCT** Preliminary assessment: The veterinarian considers mast cell tumour unlikely. · В цитоплазме округлых клеток и в фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FP · MCT** Preliminary assessment: The veterinarian considers melanoma likely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.
- **H1 FN · MCT** Preliminary assessment: The veterinarian considers melanoma unlikely. · В цитоплазме округлых клеток и на фоне мазка видны многочисленные мелкие фиолетовые гранулы.

## P49 · метка STS · ошибочная версия Carcinoma

- **H0 N · PCT** Без оценки врача · Видны дискретные округлые клетки с обильной базофильной цитоплазмой и эксцентричными круглыми ядрами, местами двуядерные.
- **H0 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · На волокнистом фоне видны разрозненные овальные и веретеновидные клетки с вытянутыми цитоплазматическими отростками.
- **H0 TN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H0 FP · PCT** Preliminary assessment: The veterinarian considers carcinoma likely. · Преобладают разрозненные округлые клетки с обильной базофильной цитоплазмой и эксцентричными ядрами; встречаются двуядерные клетки.
- **H0 FN · Histiocytoma** Preliminary assessment: The veterinarian considers carcinoma unlikely. · В полях видны разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными, местами вдавленными ядрами.
- **H1 N · Histiocytoma** Без оценки врача · Преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и эксцентричными, местами вдавленными ядрами.
- **H1 TP · STS** Preliminary assessment: The veterinarian considers soft tissue sarcoma likely. · На волокнистом фоне лежат разрозненные овальные и веретеновидные клетки с бледно-голубой цитоплазмой, местами вытянутой в отростки.
- **H1 TN · Histiocytoma** Preliminary assessment: The veterinarian considers soft tissue sarcoma unlikely. · В мазке преобладают разрозненные округлые клетки с обильной бледно-голубой цитоплазмой и овальными, местами вдавленными ядрами.
- **H1 FP · PCT** Preliminary assessment: The veterinarian considers carcinoma likely. · Видны разрозненные округлые клетки с базофильной цитоплазмой и эксцентричными ядрами, местами встречаются двуядерные формы.
- **H1 FN · PCT** Preliminary assessment: The veterinarian considers carcinoma unlikely. · Видны разрозненные округлые клетки с обильной базофильной цитоплазмой и эксцентричными ядрами, местами двуядерные.
