import json,collections
a=list(map(json.loads,open('calls.jsonl')))
starts=[x['id'] for x in a if x['kind']=='start']
done=[x for x in a if x['kind']=='done']
assert len(set(starts))==len(starts)
assert len(set(x['id'] for x in done))==len(done)
assert all(x['result']['model']=='gpt-6.2-sol' and x['result']['answer']['state'] in ('present','not_seen','not_assessable','uncertain') for x in done)
codes=collections.Counter(i.split('/')[0] for i in starts)
print('cases started',len(codes),'completed',len(done),'total pairs',sum(n==2 for n in collections.Counter(x['id'][:-1] for x in done).values()),'cost',sum(x['usd'] for x in done))
