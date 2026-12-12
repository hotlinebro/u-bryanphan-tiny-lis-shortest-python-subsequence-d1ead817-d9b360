from bisect import*
import os
f='/input/'+os.listdir('/input')[0]
a=iter(map(int,open(f).read().split()));next(a);o=''
for n in a:
 t=[]
 for _ in[0]*n:x=next(a);j=bisect_left(t,x);t[j:j+1]=x,
 o+=str(len(t))+'\n'
open(f.replace('in','out'),'w').write(o)