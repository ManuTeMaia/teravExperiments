from score import *
from collections import Counter
from statistics import median
from math import ceil
from html import escape
d=Path(__file__).resolve().parent
r=Path.cwd()
rows=collect();scores=get()
assert len(scores)==len(rows)==288 and scores.keys()==rows.keys()
config=json.loads((d/'config.json').read_text())
result={}
for k,(name,x) in rows.items():
 assert (x['valid'] and scores[k] in '+-?x') or (not x['valid'] and scores[k]=='!' and x['status']=='max_tokens')
 n=name.split('-')[0];c,a,i,v=x['id'].split('/')
 result[n,c,a,int(i),int(v)]=(scores[k],x)
def merge(a,b):
 if '!' in (a,b):return '!'
 if '+' in [a,b]:return '+'
 if '?' in [a,b]:return '?'
 return '-' if a==b=='-' else 'x'
def vote(s):
 if '!' in s:return [s[0],'!','!','!']
 yes,no=s.count('+'),s.count('-')
 fallback='?' if (yes and no) or '?' in s else 'x'
 def threshold(i):return '+' if yes>=i else '-' if no>=i else fallback
 return [s[0],threshold(2),threshold(3),'+' if yes else threshold(3)]
def load(p):return json.loads(p.read_text())
def lines(p):return list(map(json.loads,p.read_text().splitlines()))
import csv
truth={x['pair_key']:x['class'] for x in csv.DictReader(open('private/pair_keys.csv',encoding='utf-8-sig'))}
tags={x['code']:truth[x['pair_key']] for x in lines(r/'private/technical.audit.jsonl')}
groups=['P','N1','N2']
old=['research-direct-technical-01','research-opus55-technical-01']
providers=['GPT','Opus']
arms=['Q0','Q1','Q3']
values={}
out=['# Terav · Q1 и Q3 на технической выборке VetXRay','', 'GPT-6.2 Sol и Claude Opus 5.5 · 12 кошек · 24 PNG · три повтора · 288 новых запросов. Исследовательская серия без экспертного подтверждения. Для девяти пар, включая все четыре P, нужна проверка сеанса.','', 'Q0 — прямой вопрос о выпоте из предыдущего запуска. Q1 — оценка плевральной полости. Q3 — полное описание по 12 областям. Все три режима читают проекции раздельно. В Q1 и Q3 исправлен порядок изображений 004 и 010. Латеральность и DV/VD по таблице независимо не подтверждены.','', 'Извлечение по тексту отчётов до сопоставления с метками, без раскрытия имени провайдера и случая при разборе фрагментов. Оценка ассистента, без независимого рентгенолога. «+» означает утверждение или наиболее вероятный выпот, «−» — явное отрицание или описание нормальной плевры, «?» — сомнение, «x» — невозможность оценки или пропуск. Общая оговорка о чувствительности не меняет явного отрицания. При объединении двух снимков приоритет у положительного ответа, далее сомнение. Для отрицания нужны два отрицательных ответа.','', 'P — метка выпота, N1 — другие изменения без метки выпота, N2 — без размеченных находок. Показано совпадение с меткой, а не клиническая точность.','', 'Знак «!» обозначает технический сбой. Opus Q3, Case-011, третий повтор LL достиг лимита 3000 токенов. Этот случай исключён из расчётов с тремя повторами только для Opus Q3. Стабильны те случаи, где результат совпал во всех трёх повторах. В Q0 статус структурированный, в Q1 и Q3 он извлечён из текста.','', '## Что показал пилот','','GPT в Q3 пропустил Case-008 и Case-010 по меткам. В Q1 Case-008 был положительным трижды, Case-010 остался сомнительным по большинству. В обоих случаях Q3 ни разу не дал положительного ответа. Opus в Q3 дал положительные ответы на Case-001 и Case-004 вопреки меткам. В Q1 остался один такой случай, Case-004. Сначала стоит проверить у эксперта эти четыре пары.','','Во всех 144 сопоставлениях между моделями совпали хеши снимка и текста запроса. Новая серия оценивается в $8,02, из них GPT $1,61 и Opus $6,40. Q0 в расход не входит.','','## Результаты по случаям','', '|Код|Метка|GPT Q0|GPT Q1|GPT Q3|Opus Q0|Opus Q1|Opus Q3|','|---|---|---|---|---|---|---|---|']
for c in tags:
 row=[c,tags[c]]
 for n,src in zip(providers,old):
  for a in arms:
   if a=='Q0':
    s=''.join({'present':'+','not_seen':'-','uncertain':'?','not_assessable':'x'}[v] for v in load(r/'runs'/src/(c+'.json'))['singleViews']['repeats'])
   else:s=''.join(merge(*[result[n,c,a,i,v][0] for v in range(2)]) for i in (1,2,3))
   values[n,c,a]=s
   row.append(s+' → '+vote(s)[1])
 print(*row);out.append('|'+'|'.join(row)+'|')
for ix,title in [(1,'Большинство'),(0,'Первый повтор'),(2,'Единогласно'),(3,'Хотя бы одно обнаружение')]:
 for exclude in [False,True] if ix==1 else [False]:
  cc=[c for c in tags if not exclude or c not in ['Case-004','Case-010']]
  out+=['','## '+title+(' без 004 и 010' if exclude else ''),'','|Модель|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|Сбой|','|---|---|---|---|---|---|---|---|---|---|']
  for n in providers:
   for a in arms:
    vs={c:vote(values[n,c,a])[ix] for c in cc}
    bad=sum(v=='!' for v in vs.values())
    vs={c:v for c,v in vs.items() if v!='!'}
    row=[n,a]
    for t in groups:
     vv=[vs[c] for c in vs if tags[c]==t]
     row.append(str(vv.count('+' if t=='P' else '-'))+'/'+str(len(vv)))
    row+=list(map(str,[sum(vs[c]=='+' and tags[c]!='P' for c in vs),list(vs.values()).count('?'),list(vs.values()).count('x'),sum(len(set(values[n,c,a]))==1 for c in vs),bad]))
    out.append('|'+'|'.join(row)+'|')
    if ix==1:print(*row)
out+=['','## Новые запросы и расход','', 'Стоимость по ставкам стенда с запасом на запись кеша GPT. Показаны задержки одного запроса.','', '|Модель|Вариант|Вызовы|Вход|Выход|USD|p50, с|p95, с|','|---|---|---|---|---|---|---|---|']
prev=None
for n in providers:
 ev=lines(d/(n+'.jsonl'))
 start={e['id']:(e['h'],e['promptHash']) for e in ev if e['kind']=='start'}
 assert len(start)==144 and len(ev)==288
 if prev:assert prev==start
 prev=start
 for a in arms[1:]:
  tests=[e for e in ev if e['kind']=='done' and e['arm']==a]
  assert len(tests)==72
  ms=sorted(e['ms']/1000 for e in tests)
  ii,oo=[sum(e['usage'][k] for e in tests) for k in ['input_tokens','output_tokens']]
  row=f"|{n}|{a}|72|{ii}|{oo}|{sum(e['usd'] for e in tests):.4f}|{median(ms):.1f}|{ms[ceil(len(ms)*.95)-1]:.1f}|"
  print(row);out.append(row)
out+=['','## Полные ответы в порядке случаев','']
for p in config['pairs']:
 c=p['pair_key'];out+=['### '+c,'']
 for a in arms[1:]:
  for i in (1,2,3):
   for v in (0,1):
    for n in providers:
     label,e=result[n,c,a,i,v]
     out+=['**'+n+' · '+a+' · '+str(i)+' · '+p['views'][v]+' · '+label+'**','','> '+escape(e['report'] or 'max_tokens, ответ исключён').replace('\n','\n> '),'']
(d/'comparison.md').write_text('\n'.join(out))
