from blind import *
def get():
 out={}
 for line in Path(__file__).with_name('scores.txt').read_text().splitlines():
  if not line:continue
  for k in line.split()[1:]:
   assert k not in out,k
   out[k]=line[0]
 return out
if __name__=='__main__':
 data=collect();seen=get()
 print('results',len(data),'reviewed',len(seen))
 for k,(n,x) in sorted(data.items()):
  if k not in seen:print(k,excerpt(x['report'] or 'FAILED')[:260])
