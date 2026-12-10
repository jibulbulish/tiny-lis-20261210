import os,bisect
# LIS length per test case, read from /input/<id>.in, written to /output/<id>.out.
# Guard: with no input files there is nothing to solve; exit quietly.
if not os.listdir('/input'): raise SystemExit
f=os.listdir('/input')[0]
i=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(i)):
 d=[]
 for _ in range(next(i)):x=next(i);j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 print(len(d),file=w)