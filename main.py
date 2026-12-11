from bisect import*;from glob import*
p=glob('/i*/*')[0];a=map(int,open(p).read().split());n=next;r=''
for _ in[0]*n(a):
 d=[]
 for x in[n(a)for _ in[0]*n(a)]:j=bisect_left(d,x);d[j:j+1]=x,
 r+=f'{len(d)}\n'
open(p.replace('in','out'),'w').write(r)
