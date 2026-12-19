from blind import *
import csv,math,statistics,subprocess
q,sc=review()
assert len(sc)==len(q)==360
(d/'scores.json').write_text(json.dumps(sc,sort_keys=True))
subprocess.run(['node',str(d/'evaluate.mjs')],check=True)
base=Path('private/pilot-v2')
people={p['pair_key']:p for p in csv.DictReader((base/'pair_keys.csv').open(encoding='utf-8-sig')) if p['split']=='pilot'}
labels={x['code']:people[x['pair_key']] for x in map(json.loads,(base/'pilot.audit.jsonl').read_text().splitlines())}
rows=json.loads((d/'readings.json').read_text())
def tag(r):return labels[r['code']]['class']
groups=['P','N1','N2']
assert [sum(tag(r)==g for r in rows) for g in groups]==[20]*3
mark=dict(present='+',not_seen='−',uncertain='?',not_assessable='x')
arms=['Q0','Q1']
def get(r,a,key='majority'):return mark[r[a][key]]
def correct(r,a):return get(r,a)==('+' if tag(r)=='P' else '−')
def line(*cols):return '|'+'|'.join(map(str,cols))+'|'
def table(*cols):return [line(*cols),line(*(['---']*len(cols)))]
def ci(k,n):
 z=1.96;p=k/n
 mid=(p+z*z/(2*n))/(1+z*z/n);delta=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
 return f'{k}/{n} ({100*(mid-delta):.0f}–{100*(mid+delta):.0f}%)'
out=['# Terav · GPT-6.2 Sol · Q0 и Q1 · пилот v2','',
'60 кошек, 120 PNG, 720 вызовов. Для каждой кошки модель читала снимки раздельно в трёх повторах. В Q0 задан прямой вопрос о выпоте. В Q1 модель описывала плевральную полость без названия диагноза. Параметры detail high и effort medium.','',
'P — есть метка выпота как минимум на одном кадре. N1 — другие изменения без метки выпота. N2 — нет размеченных находок. Результат сравнивается с метками VetXRay, без экспертной верификации. 16 пар с согласованными заголовками и 44 условно принятые пары с разными Study UID. Case-011 заменена до запуска. Источник — [VetXRay v3](https://zenodo.org/records/23762009), Banzato et al., CC BY 4.0, изображения преобразованы из DICOM.','',
'## Большинство из трёх повторов','',
'В скобках 95% интервалы Уилсона. Сомнения и невозможность оценки остаются в знаменателях. Стабильность означает одинаковый ответ во всех трёх повторах, включая одинаковую неопределённость.','']
for key,title in [('majority',''),('single','Первый повтор'),('unanimous','Единогласие'),('anyPositive','Хотя бы один положительный ответ')]:
 if title:out+=['','### '+title,'']
 out+=table('Режим','P +','N1 −','N2 −','P −','N1 +','N2 +','?','x','Стабильны')
 for a in arms:
  def count(g,m):return sum((not g or tag(r)==g) and get(r,a,key)==m for r in rows)
  nums=[count(g,m) for g,m in zip(groups,'+−−')]
  out.append(line(a,*[ci(n,20) if not title else f'{n}/20' for n in nums],*[count(g,m) for g,m in zip(groups,'−++')],count(None,'?'),count(None,'x'),sum(r[a]['stable'] for r in rows)))
out+=['','## Сравнение на одних и тех же кошках','']+table('Группа','Оба верны','Только Q0 верен','Только Q1 верен','Оба без совпадения')
for g in groups:
 out.append(line(g,*[sum(tag(r)==g and [correct(r,a) for a in arms]==v for r in rows) for v in [[True,True],[True,False],[False,True],[False,False]]]))
out+=['','## Дополнительные разрезы','', 'Для P учитывается число положительных решений, для N1 и N2 — отрицательных. Малые подгруппы показаны для разбора.','']+table('Подгруппа','P +','N1 −','N2 −')
for name,condition in [('Согласованные',lambda r:r['session']=='consistent_headers'),('Условные',lambda r:r['session']=='conditional'),('Без замены 011',lambda r:r['code']!='Case-011'),('Метка на двух кадрах',lambda r:tag(r)=='P' and all('pleural_effusion' in labels[r['code']][k] for k in ['ll_tags','frontal_tags'])),('Метка на одном кадре',lambda r:tag(r)=='P' and sum('pleural_effusion' in labels[r['code']][k] for k in ['ll_tags','frontal_tags'])==1)]:
 for a in arms:
  cells=[]
  for g in groups:
   sub=[r for r in rows if condition(r) and tag(r)==g]
   cells.append(str(sum(correct(r,a) for r in sub))+'/'+str(len(sub)) if sub else '—')
  out.append(line(name+' · '+a,*cells))
events_done=[x for x in events() if x['kind']=='done']
cost=sum(x['usd'] for x in events_done)
assert cost<=10
out+=['','## Расход','',f'Всего ${cost:.4f} из общих $10 по ставкам стенда с запасом на входные токены ($2,50 за миллион входных, $10 за миллион выходных). Точная сумма в биллинге может отличаться.','']+table('Режим','Запросы','Вход','Выход','USD','Медиана, с')
for a in arms:
 es=[x for x in events_done if '/'+a+'/' in x['id']]
 out.append(line(a,len(es),*[sum(x['result'][k] for x in es) for k in ('input','output')],round(sum(x['usd'] for x in es),4),round(statistics.median(x['ms'] for x in es)/1000,1)))
out+=['','## Как оценивались ответы','',
'Q0 возвращает статус напрямую. Для Q1 ассистент использовал автоматическое правило для однозначных отрицаний и разбор остальных заключений без кода случая и эталона. Явно указанный или наиболее вероятный выпот — «+», отрицание или нормальная плевра — «−», возможный выпот без уверенного предпочтения — «?», недоступность оценки — «x». Общая оговорка о малом объёме не отменяет отрицания. Различаются и текст запроса, и способ извлечения ответа.','',
'Положительная проекция имеет приоритет, затем сомнение. Для отрицания требуются две отрицательные проекции. Решения объединены по SessionReading стенда. Вариант «хотя бы один» требует трёх отрицаний для отрицательного вывода.','',
'## По случаям','', 'В каждой паре сначала LL, затем DV или VD. Три символа перед стрелкой — три результата по кошке. [Полные ответы](research-q0-q1-pilot-v2-01/responses.md).','']+table('Код','Метка','UID','Q0 кадры','Q0 итог','Q1 кадры','Q1 итог')
for r in rows:
 out.append(line(r['code'],tag(r),'≠' if r['session']=='conditional' else '=',*[x for a in arms for x in [' '.join(r[a]['views']),r[a]['reps']+' → '+get(r,a)]]))
out[4:4]=['## Главный результат','',
'Прямой вопрос Q0 выявил 19 из 20 случаев с меткой выпота. В Case-045 он трижды дал неопределённый ответ. В группе N1 при Q0 было семь неопределённых ответов и одно расхождение с меткой в сторону выпота. Это Case-032, где обе проекции во всех трёх повторах получили положительную оценку.','',
'Q1 выявил 15 из 20. В четырёх случаях (045, 047, 052, 057) он дал отрицательный итог, ещё в одном (060) остался неопределённым. Переход от Q1 к Q0 добавил четыре обнаружения (047, 052, 057, 060). На N1 у Q1 шесть дополнительных верных отрицаний. На N2 у обоих 20 из 20.','',
'Первый повтор дал такие же групповые показатели, как большинство. Q0 изменил решения по 044 и 051, Q1 не изменил ни одного. Перед расширением проверки приоритетны экспертная сверка 032, 045, 047, 052, 057 и 060 и проверка того, какие признаки на самом деле видны на каждом кадре.','']
(d.parent/'05-Q0-Q1-pilot-v2.md').write_text('\n'.join(out)+'\n')
print('\n'.join(x for x in out if x.startswith('|') and not x.startswith(('|---','|Case-'))))
