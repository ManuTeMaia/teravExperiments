import json,collections
ev=list(map(json.loads,open('calls.jsonl')))
start={x['id']:x['start'] for x in ev if x['kind']=='start'}
done={x['id']:x for x in ev if x['kind']=='done'}
assert len(start)+len(done)==len(ev)
plan=json.load(open('plan.json'))
for rep in [1,2,3]:
 counts=collections.Counter()
 for c in plan['group']:
  for f in 'AB':
   a,b=[[start.get(f'{c}/{f}{v}/{rep}/{j}') for j in [0,1]] for v in [1,2]]
   if all(a+b):
    assert max(a)<min(b) or max(b)<min(a)
    counts[f+('1' if min(a)<min(b) else '2')]+=1
 print(rep,sum(k.split('/')[2]==str(rep) for k in done),counts)
print('done',len(done),'pending',len(start)-len(done),'USD',round(sum(x['usd'] for x in done.values()),4))
