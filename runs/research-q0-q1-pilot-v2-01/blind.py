from pathlib import Path
import json,re,hashlib
d=Path(__file__).resolve().parent
def key(x):return hashlib.sha256(x['id'].encode()).hexdigest()[:6]
def events():return [json.loads(l) for l in (d/'calls.jsonl').read_text().splitlines()]
def review():
 a=events();done=[x for x in a if x['kind']=='done'];q={key(x):x['result']['answer']['report'] for x in done if '/Q1/' in x['id']}
 assert len(q)==sum('/Q1/' in x['id'] for x in done)
 scores={}
 for line in (d/'manual.txt').read_text().splitlines():
  for k in line.split()[1:]:
   assert k in q and k not in scores and line[0] in '+-?x',k
   scores[k]=line[0]
 for k,s in q.items():
  if k in scores:continue
  end=re.split(r'(?i)impression\s*[:—–-]?\s*',s)[-1].lower().strip()
  if re.match(r'(?:no (?:visible |radiographic evidence of |radiographically visible |evidence of |appreciable |evident |overt )*(?:pleural (?:effusion|fluid|abnormality|disease|change)|pneumothorax or pleural effusion))',end) and not re.search(r'(?i)equivocal|possible|suspici|questionable|suggests|favor|likely|may represent|could represent|opacity (?:may|could)|obscur|indeterminate|cannot distinguish|not assessable|unclear|uncertain (?:trace|small|pleural)|compatible with',s):scores[k]='-'
 print('done',len(done),'pending',len(a)-len(done)*2,'cost',round(sum(x['usd'] for x in done),4),'Q1',len(q),'scored',len(scores))
 return q,scores
if __name__=='__main__':
 import sys
 q,scores=review()
 for k,s in sorted(q.items()):
  if len(sys.argv)>1:
   if k in sys.argv:print(k,s)
  elif k not in scores:print(k,re.split(r'(?i)impression\s*[:—–-]?\s*',s)[-1].replace('\n',' ')[:155])
