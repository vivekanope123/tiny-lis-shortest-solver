from bisect import*
from os import*;del open
i,o=[getenv('MAKEFUN_'+k+'_DIR','/'+k.lower())for k in('INPUT','OUTPUT')]
f,=listdir(i)
_,*a=map(int,open(i+'/'+f).read().split())
d=r=[];n=0
for v in a+[0]:
 if n:n-=1;j=bisect_left(d,v);d[j:j+1]=v,
 else:r+=str(len(d)),;n=v;d=[]
open(o+'/'+f[:-2]+'out','w').write('\n'.join(r[1:]))
