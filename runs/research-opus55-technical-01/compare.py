from pathlib import Path
import json,csv,math,collections,statistics
d=Path(__file__).resolve().parent
g=Path('runs/research-direct-technical-01')
def read(p):return json.loads(p.read_text())
def lines(p):return list(map(json.loads,p.read_text().splitlines()))
def table(p):
 ev=lines(p/'calls.jsonl')
 start={x['id']:(x['promptHash'],x['vision']) for x in ev if x['kind']=='start'}
 done={x['id']:x for x in ev if x['kind']=='done'}
 assert len(ev)==216 and len(start)==len(done)==108 and start.keys()==done.keys()
 return start,done
s,a=table(g);t,b=table(d);assert s==t
for k in ['pairs','audit','directPrompt','effort']:assert read(g/'config.json')[k]==read(d/'config.json')[k]
truth={r['pair_key']:r['class'] for r in csv.DictReader(open('private/pair_keys.csv',encoding='utf-8-sig'))}
labels={r['code']:truth[r['pair_key']] for r in lines(Path('private/technical.audit.jsonl'))}
assert len(labels)==12
states={'not_seen':'−','present':'+','uncertain':'?','not_assessable':'н/о'}
out=['# Terav · GPT-6.2 Sol и Claude Opus 5.5','', 'Техническая серия VetXRay · 12 пар, 3 повтора каждого режима. Группы P (метка выпота), N1 (другие изменения), N2 (без находок) взяты из таблицы. Эталон не подтверждён экспертом. Для 9 пар, включая все P, требуется проверка сеанса.','', 'Сверены 108 хэшей запросов, файлы PNG и порядок кадров. Q0 объединяет результаты двух отдельных вызовов. Q0-Joint получает оба снимка сразу. Использован medium и предел 3000 выходных токенов. Внутренняя обработка изображений и рассуждения у провайдеров различаются.','', '**Поправка к отчёту GPT.** В 004 и 010 первой передана фронтальная проекция, второй боковая, вопреки подписям. В 010 GPT отмечал выпот на втором, боковом кадре. Показаны также итоги без этих пар.','', 'Обозначения по порядку повторов. «+» обнаружен, «−» не замечен, «?» сомнение, «н/о» неоценимо. После трёх повторов указан итог большинства. Сомнение не засчитывается как правильный отрицательный ответ.','', '|Случай|Группа|GPT Q0|Opus Q0|GPT Joint|Opus Joint|','|---|---|---|---|---|---|']
data={};arms=['singleViews','joint']
for code,tag in labels.items():
 row=[code,tag]
 for arm in arms:
  for p in (g,d):
   r=read(p/(code+'.json'))[arm];data[p,arm,code]=r
   row.append(' '.join(states[x] for x in r['repeats'])+' → '+states[r['majority']])
 print(*row);out.append('|'+'|'.join(row)+'|')
for exclude in [False,True]:
 codes=[k for k in labels if not exclude or k not in ['Case-004','Case-010']]
 out+=['','## '+('Без 004 и 010' if exclude else 'Все случаи'),'','Число совпадений с меткой по каждой группе. Стабильность означает одинаковый итог трёх повторов на уровне пары.','', '|Модель|Режим|Правило|P|N1|N2|Ложные +|Сомнение|Стабильность|','|---|---|---|---|---|---|---|---|---|']
 for p,name in [(g,'GPT'),(d,'Opus')]:
  for arm in arms:
   for rule in ['single','majority','unanimous','anyPositive']:
    y={k:data[p,arm,k][rule] for k in codes}
    row=[name,'Q0' if arm==arms[0] else 'Joint',rule]
    for group in ['P','N1','N2']:
     bag=[v for k,v in y.items() if labels[k]==group]
     row.append(str(bag.count('present' if group=='P' else 'not_seen'))+'/'+str(len(bag)))
    row.extend([str(sum(v=='present' and labels[k]!='P' for k,v in y.items())),str(list(y.values()).count('uncertain')),str(sum(data[p,arm,k]['stable'] for k in codes))+'/'+str(len(codes))])
    if rule=='majority':print(*row)
    out.append('|'+'|'.join(row)+'|')
out+=['','## Расходы и время','', 'Оценка по базовым ставкам за миллион токенов, без скидок и наценок кеша. Фактическую сумму определяет провайдер. Длительность одного запроса включает передачу данных.','', '|Модель|Вход|Выход|USD|p50, с|p95, с|','|---|---|---|---|---|---|']
for z,name,price in [(a,'GPT',2),(b,'Opus',4)]:
 vals=[e['result'] for e in z.values()]
 assert len({r['model'] for r in vals})==1
 ts=sorted(e['ms']/1000 for e in z.values())
 i,o=[sum(r[k] for r in vals) for k in ('input','output')]
 row=f'|{name}|{i}|{o}|{(i+5*o)*price/1e6:.4f}|{statistics.median(ts):.2f}|{ts[math.ceil(len(ts)*.95)-1]:.2f}|'
 print(row);out.append(row)
out+=['','## Ответы обоих провайдеров','','Исследовательские ответы без редактирования. Индексы 0 и 1 означают фактический порядок кадров.']
for k in sorted(a):
 out+=['','### '+k,'']
 for name,z in [('GPT',a),('Opus',b)]:
  ans=z[k]['result']['answer']
  out+=['**'+name+' · '+ans['state']+'**','','> '+ans['report'].replace('\n','\n> '),'']
(d/'comparison.md').write_text('\n'.join(out))

