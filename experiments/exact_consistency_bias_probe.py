import random,sys,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from exact_consistency import exact_consistency
from xcyclotomic import xmul,xnorm

def bits(n,rng,p):
 out=0
 for i in range(n):
  out |= int(rng.random()<p)<<i
 return out

def case(n,m,rng,p,real):
 s=bits(n,rng,p);E=xnorm(s,n);A=[];B=[]
 for _ in range(m):
  a=rng.getrandbits(n);e=bits(n,rng,p)
  A.append(a);E^=xnorm(e,n);B.append(xmul(a,s,n)^e if real else rng.getrandbits(n))
 return A,B,E
rows=[]
for n in [8,16]:
 for m in [1,2,4]:
  for p in [0.212901562805201,0.415203799161379,0.5,2/3]:
   rng=random.Random(int(p*1e9)+n*100+m);trials=1000;vals=[]
   t=time.time()
   for real in [True,False]:
    acc=0
    for _ in range(trials):
     A,B,E=case(n,m,rng,p,real);acc+=exact_consistency(A,B,E,n)
    vals.append(acc/trials)
   row={'n':n,'m':m,'p_odd':p,'real':vals[0],'random':vals[1],'advantage':vals[0]-vals[1],'trials':trials,'seconds':round(time.time()-t,2)}
   rows.append(row);print(row)
open(ROOT/'results'/'exact_consistency_bias_probe.json','w').write(json.dumps(rows,indent=2))
