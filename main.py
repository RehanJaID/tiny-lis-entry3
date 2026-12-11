import bisect as B,os
f,=os.listdir('/input');a=iter(map(int,open('/input/'+f).read().split()))
next(a);o=[]
for n in a:
 d=[]
 for _ in range(n):x=next(a);j=B.bisect_left(d,x);d[j:j+1]=x,
 o+=len(d),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))