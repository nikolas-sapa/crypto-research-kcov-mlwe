import random,sys,time,json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from affine_hull import affine_hull_public_x, common_linear_functionals
from xcyclotomic import xmul,xnorm

def rank(rows):
    bas={}
    for x in rows:
        y=x
        while y:
            i=y.bit_length()-1
            if i not in bas:bas[i]=y;break
            y^=bas[i]
    return len(bas)

def in_span(x,rows):
    bas={}
    for v in rows:
        y=v
        while y:
            i=y.bit_length()-1
            if i not in bas:bas[i]=y;break
            y^=bas[i]
    while x:
        i=x.bit_length()-1
        if i not in bas:return False
        x^=bas[i]
    return True

def bits(n,rng,p):
    if p==0.5:return rng.getrandbits(n)
    out=0
    for i in range(n):out|=int(rng.random()<p)<<i
    return out

def real_case(n,m,rng,p):
    s=bits(n,rng,p);E=xnorm(s,n);A=[];B=[]
    for _ in range(m):
        a=rng.getrandbits(n);e=bits(n,rng,p)
        A.append(a);B.append(xmul(a,s,n)^e);E^=xnorm(e,n)
    return s,A,B,E

def eval_x(A,B,E,z,n):
    out=xnorm(z,n)
    for a,b in zip(A,B):out^=xnorm(b^xmul(a,z,n),n)
    return out^E

def trial(n,m,p,rng):
    s,A,B,E=real_case(n,m,rng,p)
    res,meta=affine_hull_public_x(A,B,E,n)
    if res is None:return {'consistent':False}
    z0,direction=res
    valid=eval_x(A,B,E,z0,n)==0
    true_in=in_span(s^z0,direction)
    dim=len(direction)
    lin_dim=n-dim if dim or n else n
    funcs=common_linear_functionals(direction,z0,n)
    allones=(1<<n)-1
    aug_fixed=in_span(allones,[f for f,c in funcs])
    correct=all((((f&s).bit_count()&1)==c) for f,c in funcs)
    return {'consistent':True,'valid':valid,'true_in':true_in,'dim':dim,'linear_dim':lin_dim,'aug_fixed':aug_fixed,'correct':correct,'branch':meta.get('branch')}

rows=[]
for n,trials in [(8,200),(16,100),(32,40)]:
 for m in [1,2,4]:
  for p in [0.212901562805201,0.5,2/3]:
   rng=random.Random(12345+n*100+m*7+int(p*1000));t=time.time();rs=[trial(n,m,p,rng) for _ in range(trials)]
   good=[r for r in rs if r['consistent']]
   row={'n':n,'m':m,'p_odd':p,'trials':trials,'consistent':len(good),
        'invalid':sum(not r['valid'] for r in good),'true_out':sum(not r['true_in'] for r in good),
        'wrong_constants':sum(not r['correct'] for r in good),
        'mean_linear_dim':sum(r['linear_dim'] for r in good)/len(good),
        'positive_linear_rate':sum(r['linear_dim']>0 for r in good)/len(good),
        'aug_fixed_rate':sum(r['aug_fixed'] for r in good)/len(good),
        'branch_counts':{b:sum(r['branch']==b for r in good) for b in sorted(set(r['branch'] for r in good))},
        'seconds':round(time.time()-t,2)}
   rows.append(row);print(row)
(ROOT / 'results' / 'affine_security_probe_corrected.json').write_text(json.dumps(rows,indent=2) + '\n')
