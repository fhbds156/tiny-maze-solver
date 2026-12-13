import os
a=os.getenv('MAKEFUN_INPUT_DIR','/input')
b=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(a)[0];q=iter(open(a+'/'+f).read().split())
next(q);z=''
for v in q:
 R=int(v);w=int(next(q))+1
 g='#'.join(next(q)for _ in' '*R)+'#'*w
 s=u={g.find('S')}
 e=g.find('E');c=0
 while e not in u and u:
  c+=1;u={p+x for p in u for x in(1,-1,w,-w)if g[p+x]>'#'}-s;s|=u
 z+=str(c if e in u else-1)+'\n'
open(b+'/'+f[:-2]+'out','w').write(z)
