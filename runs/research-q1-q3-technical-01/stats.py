from score import *
from collections import Counter
for n in ['GPT','Opus']:
 ev=[json.loads(l) for l in Path(n+'.jsonl').read_text().splitlines()]
 d=[x for x in ev if x['kind']=='done']
 print(n,len(d),'pending',len(ev)-len(d)*2,Counter(x['status'] for x in d),[round(sum(x['usd'] for x in d if x['arm']==arm),3) for arm in ['Q1','Q3']])
