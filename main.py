from bisect import*
import os
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
_,*a=map(int,open(i+'/'+f).read().split())
d=[];r=[];n=0
for v in a+[0]:
 if n:
  n-=1;j=bisect_left(d,v);d[j:j+1]=[v]
 else:
  r.append(str(len(d)));n=v;d=[]
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(r[1:]))
