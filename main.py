import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
h=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(d)[0];t=iter(open(d+'/'+n).read().split())
next(t);r=''
for x in t:
 R=int(x);w=int(next(t))+1
 g='#'.join(next(t)for _ in' '*R)+'#'*w
 s=f={g.find('S')}
 e=g.find('E');d=0
 while e not in f and f:
  d+=1;f={p+x for p in f for x in(1,-1,w,-w)if g[p+x]>'#'}-s;s|=f
 r+=str(d if e in f else-1)+'\n'
open(h+'/'+n[:-2]+'out','w').write(r)
