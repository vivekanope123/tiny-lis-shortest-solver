from bisect import*
import os
for f in os.scandir(os.environ['MAKEFUN_INPUT_DIR']):
 _,*a=map(int,open(f).read().split())
 o=open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+f.name[:-2]+'out','w')
 while a:
  n,*a=a;t=[]
  for v in a[:n]:
   j=bisect_left(t,v);t[j:j+1]=v,
  a=a[n:];print(len(t),file=o)