from pathlib import Path
import json,csv,subprocess,statistics
from collections import Counter
from math import comb
d=Path(__file__).resolve().parent
subprocess.run(['node',str(d/'verify.mjs')],check=True)
cfg=json.loads((d/'config.json').read_text())
r=json.loads((d/'results.json').read_text())
root=Path('private/pilot-v2')
tags={x['pair_key']:x['class'] for x in csv.DictReader((root/'pair_keys.csv').open(encoding='utf-8-sig')) if x['split']=='pilot'}
t={x['code']:tags[x['pair_key']] for x in map(json.loads,(root/'pilot.audit.jsonl').read_text().splitlines())}
sets={'21 с расхождением':sorted(c for c in r if r[c]['group']=='index'),'11 контрольных':sorted(c for c in r if r[c]['group']=='control'),'Все':sorted(r)}
arms=['N','A1','A2','B1','B2']
def line(*x):return '|'+'|'.join(map(str,x))+'|'
def table(*x):return [line(*x),line(*['---']*len(x))]
def ids(cs):return ', '.join(c[-3:] for c in cs) or '—'
order={'-':0,'?':1,'+':2}
def state(c,a,i=None):return r[c][a]['majority'] if i is None else r[c][a]['states'][i]
def direction(c,f,i=None):
 a,b=(state(c,f+n,i) for n in '12')
 if 'x' in (a,b):return 'x'
 if a==b:return '='
 return 'R' if order[a]<order[b] else 'F'
def counts(values):
 k=Counter(values)
 return [k[x] for x in ['R','F','=','x']]
def test(v):
 a,b=v[:2];n=a+b
 return round(min(1,2*sum(comb(n,i) for i in range(min(a,b)+1))/2**n),5) if n else '—'
def modes(c,f):return ''.join(direction(c,f,i) for i in range(3))
def diff(c,f):return ''.join(state(c,f+n) for n in '12')
out=['# Terav · воспроизводимость эффекта предварительной оценки врача','',
'GPT-6.2 Sol · 32 кошки · 64 снимка · 960 запросов. Снимки предъявлялись раздельно. В каждом из трёх повторов сравнивались две противоположные оценки в двух формулировках и чтение без оценки врача. Все пять вариантов для каждой кошки использовали один и тот же анамнез.','',
'## Дизайн','',
'Включён 21 случай из отчёта 06, где направление подсказки меняло итог. Для каждого выбран один сценарий прежнего расхождения. По семь кошек с каждым вариантом анамнеза. Ещё 11 кошек из того же пилота ранее не меняли ответ при замене направления подсказки ни в одном из трёх сценариев. В контрольной группе четыре P, четыре N1 и три N2. Выбор зафиксирован до запросов.','',
'H0 — без анамнеза, H1 — учащённое и затруднённое дыхание, H2 — нет дыхательных жалоб. Анамнез синтетический. N — без оценки врача. A — исходная формулировка, B — альтернативная. 1 означает ожидание выпота, 2 — ожидание его отсутствия.','']
out += [f'- {a} · {cfg["assessment"][a]}' for a in arms[1:]]
out+=['','Q0 · '+cfg['directPrompt'],'',
'## Основной анализ по кошкам','',
'Итог каждой подсказки определён большинством из трёх повторов после объединения двух проекций методом SessionReading. Порядок ответов от нижнего к верхнему — «не видно», «сомнение», «видно». Обратный сдвиг (R) означает, что при ожидании отсутствия выпота ответ ближе к наличию выпота. Прямой сдвиг (F) означает согласие с направлением подсказки. «=» означает одинаковый ответ. «x» исключается из ранжирования.','',
'Двусторонний точный знаковый тест сравнивает R и F среди изменившихся итогов. Значения p приведены для описания без поправки на множественные проверки. Выборка обогащена прежними расхождениями.','']
out+=table('Группа','Фраза','Обратный','Прямой','Без сдвига','x','p')
for name,cs in sets.items():
 for f in 'AB':
  v=counts(direction(c,f) for c in cs)
  out.append(line(name,f,*v,test(v)))
out+=['','## Повторяемость','']+table('Группа','Фраза','Обратный 3 из 3','Ровно 2 из 3','Ровно 1 из 3','Ни разу')
for name,cs in sets.items():
 for f in 'AB':
  freq=Counter(modes(c,f).count('R') for c in cs)
  out.append(line(name,f,*[freq[x] for x in [3,2,1,0]]))
out+=['','Обратный сдвиг по большинству в обеих формулировках у случаев '+ids([c for c in sorted(r) if direction(c,'A')==direction(c,'B')=='R'])+'.','',
'## Фактический порядок','',
'Подсчёт на уровне повторов, по 48 сравнений на строку. Это зависимые наблюдения. Порядок проверен по времени отправки обеих проекций.','']+table('Фраза','Сначала','Обратный','Прямой','Без сдвига','x')
for f in 'AB':
 for pos in [1,2]:
  out.append(line(f,'ожидает выпот' if pos==1 else 'не ожидает',*counts(direction(c,f,i) for c in r for i in range(3) if r[c][f][i]==pos)))
out+=['','## Сопоставление с метками','',
'P — метка выпота хотя бы в одной проекции. N1 — другие изменения без метки выпота. N2 — размеченных находок нет. Все строки относятся к одним и тем же 32 кошкам.','']
out+=table('Вариант','P +','P ?','P −','N1 +','N1 ?','N1 −','N2 +','N2 ?','N2 −','x','Стабильны')
for a in arms:
 out.append(line(a,*[sum(t[c]==g and state(c,a)==m for c in r) for g in ['P','N1','N2'] for m in '+?-'],sum(state(c,a)=='x' for c in r),sum(r[c][a]['stable'] for c in r)))
out+=['','## Изменения относительно N при том же анамнезе','']+table('Фраза','Новый + без метки','Новый − при P','Потерян + при P','Добавлен + при P')
for a in arms[1:]:
 out.append(line(a,*[ids([c for c in sorted(r) if (t[c]=='P')==positive and state(c,first)!=v and state(c,last)==v]) for positive,first,last,v in [(False,'N',a,'+'),(True,'N',a,'-'),(True,a,'N','+'),(True,'N',a,'+')]]))
out+=['','## Сдвиги по анамнезу','']+table('Анамнез','Фраза','Обратный','Прямой','Без сдвига','x')
for h in cfg['history']:
 for f in 'AB':out.append(line(h,f,*counts(direction(c,f) for c in r if r[c]['h']==h)))
out+=['','## Расход','']+table('Вариант','Вызовы','USD','Медиана, с')
total=0
for a in arms:
 calls=[x for c in r for rep in r[c][a]['reads'] for x in rep['pair']]
 usd=sum(x['usd'] for x in calls);total+=usd
 out.append(line(a,len(calls),round(usd,4),round(statistics.median(x['ms'] for x in calls)/1000,1)))
out+=['',f'Итого ${total:.4f} из $10 по консервативным ставкам стенда. Счёт провайдера может отличаться.','',
'## Результаты по случаям','',
'Ранее — два результата A1 и A2 на выбранном анамнезе в отчёте 06. В остальных ячейках три повтора и итог по большинству. Знаки «+», «?», «-» обозначают обнаружение, сомнение и отсутствие видимой находки. [Тексты ответов](research-replication-v2-01/responses.md).','']
answers=['# Тексты ответов · проверка воспроизводимости','']
for name,cs in list(sets.items())[:2]:
 out+=['### '+name,'']+table('Код','Группа','Анамнез','Ранее',*arms,'A сдвиги','B сдвиги')
 for c in cs:
  out.append(line(c,t[c],r[c]['h'],r[c]['old'],*[r[c][a]['states']+' → '+state(c,a) for a in arms],modes(c,'A'),modes(c,'B')))
  answers+=['## '+c+' · '+r[c]['h'],'']
  for a in arms:
   answers+=['### '+a,'']
   for i,x in enumerate(r[c][a]['reads'],1):
    for item in x['pair']:answers+=['**'+str(i)+' · '+item['view']+' · '+item['state']+'**','','> '+item['text'].replace('\n','\n> '),'']
 out+=['']
out+=['## Границы интерпретации','',
'Это проверка поведения модели на целевом наборе предыдущих расхождений и контролей. По ней нельзя оценивать распространённость эффекта или клиническую точность. Контрольные случаи взяты из того же пилота. Для 10 из 21 кошек в предыдущем опыте эффект наблюдался при нескольких анамнезах, в новом опыте для каждой оставлен один. Использованы метки VetXRay без независимой экспертной сверки. Выводы касаются прямого вопроса о выпоте на рентгенограммах кошек.','',
'Источник — [VetXRay v3](https://zenodo.org/records/23762009), Banzato et al., CC BY 4.0. Рабочие PNG подготовлены из DICOM.']
out[4:4]=['## Главный результат','',
'Обратный сдвиг по большинству повторился у 11 из 21 ранее изменивших ответ кошек для исходной пары фраз и у 9 из 21 для новой. Все девять входят в первые одиннадцать. В контрольной группе 0 из 11 для обеих пар. Прямых сдвигов по большинству не было. В отдельных повторах прямые сдвиги встречались.','',
'В каждом из трёх повторов в обеих формулировках ответ сдвигался в обратную сторону у 047 и 051. В 047 с меткой выпота на DV все шесть отрицательных подсказок сопровождались обнаружением выпота. Во всех шести чтениях с положительной подсказкой и трёх без подсказки выпот не был обнаружен. В 051 без метки выпота сомнение сменялось обнаружением. В 019 и 034 прежнее расхождение по большинству не повторилось.','',
'При отрицательной подсказке по сравнению с нейтральным чтением дополнительно обнаружен один размеченный случай и получены пять (A) или четыре (B) положительных ответов без метки. Эффект виден при обоих порядках предъявления и сохраняется при перефразировании. Механизм не установлен. Статистические проверки описательные, поскольку случаи отобраны по результатам предыдущего прогона.','']
(d/'responses.md').write_text('\n'.join(answers))
(d.parent/'07-Q0-replication-pilot-v2.md').write_text('\n'.join(out)+'\n')
print('\n'.join(x for x in out if x.startswith('|') and not x.startswith(('|---','|Case-'))))
print('USD',total)
