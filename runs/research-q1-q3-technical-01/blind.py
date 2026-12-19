import hashlib,re,json,sys
from pathlib import Path
def collect():
 data={}
 for path in Path(__file__).resolve().parent.glob('*.jsonl'):
  for line in path.read_text().splitlines():
   x=json.loads(line)
   if x['kind']!='done':continue
   name=path.stem+'-'+x['id'];token=hashlib.sha256(name.encode()).hexdigest()[:6]
   assert token not in data
   data[token]=(name,x)
 return data
def excerpt(r):
 s=re.sub(r'\s+',' ',r)
 hints=list(re.finditer(r'effusion|pleural fluid|pleural liquid|pleural hemorrhage|hydrothorax|pyothorax|chylothorax|hemothorax|fluid (?:in|within) the pleural',s,re.I))
 if not hints:hints=list(re.finditer(r'pleur|fissure|fluid',s,re.I))[:2]
 intervals=[]
 for h in hints:
  a,b=max(0,h.start()-65),min(len(s),h.end()+54)
  if intervals and a<=intervals[-1][1]: intervals[-1][1]=b
  else:intervals.append([a,b])
 return ' ... '.join(s[a:b] for a,b in intervals) or s[-150:]
if __name__=='__main__':
 data=collect();manual=Path(__file__).with_name('scores.txt')
 seen=set(manual.read_text().split()) if manual.exists() else set()
 for token,(name,x) in sorted(data.items()):
  if token in sys.argv:print(token,x['report']);continue
  if len(sys.argv)>1:continue
  if token not in seen:print(token,excerpt(x['report'] or 'FAILED'))
