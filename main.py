import bisect,glob
f,=glob.glob('/input/*')
o=open('/out'+f[3:-2]+'out','w')
a=map(int,open(f).read().split())
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):x=next(a);i=bisect.bisect(d,x);d[i:i+1]=x+1,
 print(len(d),file=o)