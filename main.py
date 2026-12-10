from bisect import*
import os
f=os.listdir('/input')[0]
_,*a=map(int,open('/input/'+f).read().split())
d=[];r=[];n=0
for v in a+[0]:
 if n:
  n-=1;j=bisect_left(d,v);d[j:j+1]=[v]
 else:
  r.append(str(len(d)));n=v;d=[]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(r[1:]))
