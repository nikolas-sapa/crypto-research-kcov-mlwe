import sys, collections
sys.path.insert(0,'src')
import numpy as np
from kcov_probe import transcript, public_W

def probe(n,q,m,d,trials=5000,seed=0,rad=1):
 rng=np.random.default_rng(seed)
 stats=[]
 for branch in [0,1]:
  cnt=[collections.Counter() for _ in range(n)]
  const=collections.Counter()
  examples=[]
  for t in range(trials):
   A,b,E=transcript(n,q,m,d,rng,real=(branch==0),rad=rad)
   W=public_W(A,b,E,n,q)
   for i in range(n): cnt[i][int(W[i])]+=1
   const[int(W[0])]+=1
   if t<3: examples.append(W.tolist())
  stats.append((cnt,const,examples))
 print(f'n={n} q={q} m={m} d={d} trials={trials}')
 for branch,label in [(0,'real'),(1,'rand')]:
  cnt,const,ex=stats[branch]
  print(label,'examples',ex)
  for i in range(n):
   total=sum(cnt[i].values()); even=sum(v for x,v in cnt[i].items() if x%2==0)
   zero=cnt[i][0]; two=cnt[i][2] if q>=4 else 0
   print(label,'coef',i,'evenfrac',round(even/total,4),'zero',round(zero/total,4),'val2',round(two/total,4),'top',cnt[i].most_common(4))
 print()
for q in [2,4,8,16]:
 probe(4,q,1,1,trials=3000)
