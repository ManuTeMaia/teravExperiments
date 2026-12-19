from score import *
from collections import Counter
def neg(r):
 s=re.sub(r'\s+',' ',r.lower())
 clear=re.search(r'\bno (?:visible |appreciable |obvious |overt |evidence of |radiographic evidence of |gross |significant |definite |evident |clear )*(?:pleural (?:effusion|fluid|abnormality)|effusion)',s)
 concern=re.search(r'(?:possible|suggests?|suspect|favor|likely|compatible|suspicious|consistent|concern|questionable|equivocal|may (?:be|represent)|could (?:be|represent)|indicative|mild|trace|scant|early|small|moderate|subtle|cannot distinguish|consider)[^.;]{0,75}(?:effusion|pleural fluid)|(?:effusion|pleural fluid)[^.;]{0,50}(?:favored|suspect|possible|likely|present|questionable|probable|equivocal|suspic)|(?:effusion|pleural fluid)\\s*[:–-]\\s*(?:yes|seen)',s)
 return bool(clear and not concern and len(re.findall(r'effusion|pleural fluid',s))<=2)
if __name__=='__main__':
 data=collect();seen=get()
 print('results',len(data),'reviewed',len(seen),'spent',round(sum(x['usd'] for n,x in data.values()),3))
 for k,(n,x) in sorted(data.items()):
  if k not in seen and not neg(x['report'] or ''):print(k,excerpt(x['report'] or 'FAILED')[:215])
