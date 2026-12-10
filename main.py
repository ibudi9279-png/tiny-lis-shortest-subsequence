import os,bisect
I=os.getenv('MAKEFUN_INPUT_DIR')
p=I+'/'+os.listdir(I)[0];a=map(int,open(p).read().split());o=open(p.replace('in','out'),'w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  x=next(a);d[(j:=bisect.bisect_left(d,x)):j+1]=x,
 print(len(d),file=o)
