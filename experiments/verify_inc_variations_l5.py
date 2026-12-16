import json
def qmul(x,y,L):
 out=0;yy=y;m=(1<<L)-1
 while x:
  if x&1:out^=yy&m
  x>>=1;yy<<=1
 return out
def psig(x,y,L):return (x^qmul(2,y,L),y)
def pmul(x,y,u,v,L):
 yv=qmul(y,v,L);qyv=qmul(2,yv,L)
 return (qmul(x,u,L)^qyv, qmul(x,v,L)^qmul(y,u,L)^qyv)
def pnorm(x,y,L):
 return qmul(x,x,L)^qmul(2,qmul(x,y,L),L)^qmul(2,qmul(y,y,L),L)
L=5;wl=4;mw=(1<<wl)-1
d={}
for ax in range(1<<L):
 for ay in range(1<<L):
  sx,sy=psig(ax,ay,L)
  na=pnorm(ax,ay,L)
  for bx in range(1<<L):
   for by in range(1<<L):
    y0,y1=pmul(sx,sy,bx,by,L)
    key=(na,y0&mw,y1&mw,pnorm(bx,by,L))
    d[key]=d.get(key,0)+1
def Winc(chiH,chiA,chiB,chiD):
 tot=0
 for (na,y0,y1,nb),cnt in d.items():
  e=(bin(chiH&na).count("1")+bin(chiA&y0).count("1")+bin(chiB&y1).count("1")+bin(chiD&nb).count("1"))%2
  tot+=(1 if e==0 else -1)*cnt
 return tot
def ex(c):
 if c==0:return '0'
 s='-' if c<0 else '+'
 return s+'2^%d'%(abs(c).bit_length()-1)
dt=1<<(L-1)
base=Winc(0,0,0,dt)
out={'L':L,'base':str(ex(base)),'B':{},'A':{},'H':{},'D':{}}
for p in range(wl):
 out['B'][p]=str(ex(Winc(0,0,1<<p,dt)))
 out['A'][p]=str(ex(Winc(0,1<<p,0,dt)))
for p in range(L):
 out['H'][p]=str(ex(Winc(1<<p,0,0,dt)))
for p in range(L-1):
 out['D'][p]=str(ex(Winc(0,0,0,dt|(1<<p))))
print(json.dumps(out))
open('results/inc_piece_variations_l5.json','w').write(json.dumps(out,indent=1))
