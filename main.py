from bisect import *
import os
for e in os.listdir(os.environ['MAKEFUN_INPUT_DIR']):
 _,*x=map(int,open(os.environ['MAKEFUN_INPUT_DIR']+'/'+e).read().split())
 w=open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+e[:-2]+'out','w')
 while x:
  m,*x=x;s=[]
  for y in x[:m]:
   i=bisect_left(s,y);s[i:i+1]=y,
  x=x[m:];print(len(s),file=w)
