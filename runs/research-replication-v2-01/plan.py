from pathlib import Path
import json,hashlib,csv,itertools,collections
d=Path(__file__).resolve().parent
old=Path('runs/research-context-pilot-v2-01/readings.json')
assert hashlib.sha256(old.read_bytes()).hexdigest()=='b70fde95e2fdca0ad494628e3c3e9aae7dda0344caeaa41e1111cfc5dfac88a2'
r=json.loads(old.read_text())
t={p['pair_key']:p['class'] for p in csv.DictReader(open('private/pilot-v2/pair_keys.csv',encoding='utf-8-sig'))}
tags={p['code']:t[p['pair_key']] for p in map(json.loads,open('private/pilot-v2/pilot.audit.jsonl'))}
def key(x):return hashlib.sha256(('replicate-v1:'+str(x)).encode()).hexdigest()
s={c:[h for h in ['H0','H1','H2'] if v[h+'D1']['state']!=v[h+'D2']['state']] for c,v in r.items()}
cases=sorted([c for c in r if s[c]],key=key)
assert len(cases)==21
opt=next(o for o in itertools.product(*(sorted(s[c],key=lambda h:key(c+h)) for c in cases)) if sorted(collections.Counter(o).values())==[7]*3)
controls=[]
for tag,n in [('P',4),('N1',4),('N2',3)]:
 controls+=sorted([c for c in r if not s[c] and tags[c]==tag],key=key)[:n]
controls.sort(key=key)
group={c:('index' if c in cases else 'control') for c in cases+controls}
history=dict(zip(cases+controls,list(opt)+['H0','H1','H2']*3+['H0','H1']))
schedule=[]
for rep in range(3):
 order=sorted(group,key=lambda c:key(('order',rep,c)))
 for block in range(5):
  for c in order:
   n=(cases+controls).index(c)
   def sign(f):
    return [f+'1',f+'2'][::1 if (n+rep+(f=='B'))%2==0 else -1]
   x,y=sign('A'),sign('B')
   if int(key((c,rep,'form')),16)%2:x,y=y,x
   a=[x[0],y[0],x[1],y[1]]
   a.insert(int(key((c,rep,'neutral')),16)%5,'N')
   schedule.append([c,a[block],rep+1])
assert len(set(map(tuple,schedule)))==480
for f in 'AB':
 for rep in range(1,4):
  z=[(c,a) for c,a,i in schedule if i==rep]
  assert sum(z.index((c,f+'1'))<z.index((c,f+'2')) for c in group)==16
p=json.dumps(dict(group=group,history=history,schedule=schedule),indent=2)
(d/'plan.json').write_text(p)
print('planned',len(schedule),collections.Counter(history.values()))
