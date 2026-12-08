import numpy as np

# Negacyclic ring arithmetic in R_q = F_q[X]/(X^n+1), coefficients mod q.
def trim(a, n, q):
    return np.array(a[:n], dtype=np.int64) % q

def radd(a,b,q): return (a+b)%q
def rsub(a,b,q): return (a-b)%q
def rneg(a,q): return (-a)%q

def rmul(a,b,n,q):
    # convolution then reduction x^n = -1
    c=np.zeros(2*n-1,dtype=np.int64)
    for i,ai in enumerate(a%q):
        if ai:
            c[i:i+n]=(c[i:i+n]+ai*(b%q))%q
    r=np.zeros(n,dtype=np.int64)
    for i,x in enumerate(c):
        if i<n: r[i]=(r[i]+x)%q
        else: r[i-n]=(r[i-n]-x)%q
    return r%q

def rconj(a,n,q):
    z=np.zeros(n,dtype=np.int64)
    z[0]=a[0]
    if n>1: z[1:]=-(a[:0:-1])
    return z%q

def dot_conj(u,v,n,q):
    # u^* v = sum conj(u_i) v_i
    acc=np.zeros(n,dtype=np.int64)
    for x,y in zip(u,v): acc=radd(acc,rmul(rconj(x,n,q),y,n,q),q)
    return acc

def mat_det_ring(M,n,q):
    # recursive determinant over commutative ring; only practical for tiny matrices
    k=M.shape[0]
    if k==1: return M[0,0].copy()
    if k==2: return rsub(rmul(M[0,0],M[1,1],n,q),rmul(M[0,1],M[1,0],n,q),q)
    acc=np.zeros(n,dtype=np.int64)
    for j in range(k):
        minor=np.delete(np.delete(M,0,axis=0),j,axis=1)
        term=rmul(M[0,j],mat_det_ring(minor,n,q),n,q)
        acc=radd(acc,term,q) if j%2==0 else rsub(acc,term,q)
    return acc

def poly_eval_mod(a,x,q):
    out=0
    for c in reversed(a%q): out=(out*x+int(c))%q
    return out

def primitive_root(q):
    for g in range(2,q):
        seen=set(); x=1
        for _ in range(q-1):
            x=(x*g)%q; seen.add(x)
            if x==1: break
        if len(seen)==q-2 and pow(g,q-1,q)==1:
            # simpler verification order
            if all(pow(g,(q-1)//p,q)!=1 for p in sorted({p for p in range(2,q) if (q-1)%p==0 and all((q-1)//p%pp for pp in [])})):
                pass
        # fallback brute
        order=1; x=g%q
        while x!=1 and order<q:
            x=(x*g)%q; order+=1
        if order==q-1: return g
    raise ValueError('no root')

def split_roots(n,q):
    # roots of X^n+1 when q=1 mod 2n
    N=2*n
    g=primitive_root(q)
    z=pow(g,(q-1)//N,q)  # primitive N-th root
    return sorted(pow(z,k,q) for k in range(1,N,2))

def sample_secret(shape,n,rad=1,rng=None):
    rng=rng or np.random.default_rng()
    return rng.integers(-rad,rad+1,size=shape+(n,),dtype=np.int64)

def transpose_conj_matrix(A,n,q):
    # returns A^* = conjugate transpose object array shape swapped
    B=np.empty(A.shape[::-1],dtype=object)
    for idx in np.ndindex(A.shape): pass
    for i in range(A.shape[0]):
        for j in range(A.shape[1]):
            B[j,i]=rconj(A[i,j],n,q)
    return B

def vec_conj(u,n,q): return np.array([rconj(x,n,q) for x in u],dtype=object)

def ringeye(k,n):
    M=np.empty((k,k),dtype=object)
    for i in range(k):
        for j in range(k):
            z=np.zeros(n,dtype=np.int64); z[0]=1 if i==j else 0; M[i,j]=z
    return M

def zeros_ring(shape,n):
    return np.zeros(shape,dtype=np.int64)

def object_matrix(rows,cols,n,fillzero=True):
    M=np.empty((rows,cols),dtype=object)
    for i in range(rows):
        for j in range(cols): M[i,j]=np.zeros(n,dtype=np.int64)
    return M

def outer(u,v,n,q):
    # u column m, v row d -> m x d products
    M=object_matrix(len(u),len(v),n)
    for i,x in enumerate(u):
        for j,y in enumerate(v): M[i,j]=rmul(x,y,n,q)
    return M

def gram_matrix(A,b,E,n,q):
    # A object (m,d), b object (m,), E ring; Gamma=(I+A A*) b; b* E
    m,d=A.shape
    G=object_matrix(m+1,m+1,n)
    # identity
    for i in range(m):
        z=np.zeros(n,dtype=np.int64); z[0]=1; G[i,i]=z
    # A A*
    for i in range(m):
        for j in range(m):
            acc=np.zeros(n,dtype=np.int64)
            for ell in range(d): acc=radd(acc,rmul(A[i,ell],rconj(A[j,ell],n,q),n,q),q)
            G[i,j]=radd(G[i,j],acc,q)
        G[i,m]=b[i]
    for j in range(m): G[m,j]=rconj(b[j],n,q)
    G[m,m]=E
    return G

def covariance(s,e,n,q):
    acc=np.zeros(n,dtype=np.int64)
    for x in s: acc=radd(acc,rmul(x,rconj(x,n,q),n,q),q)
    for x in e: acc=radd(acc,rmul(x,rconj(x,n,q),n,q),q)
    return acc

def random_A(m,d,n,q,rng):
    A=object_matrix(m,d,n)
    for i in range(m):
        for j in range(d): A[i,j]=rng.integers(0,q,size=n,dtype=np.int64)
    return A

def matvec_ring(A,s,n,q):
    out=np.empty(A.shape[0],dtype=object)
    for i in range(A.shape[0]):
        acc=np.zeros(n,dtype=np.int64)
        for j in range(A.shape[1]): acc=radd(acc,rmul(A[i,j],s[j],n,q),q)
        out[i]=acc
    return out

def transcript(n,q,m,d,rng,real=True,rad=1):
    A=random_A(m,d,n,q,rng)
    s=sample_secret((d,),n,rad,rng)
    e=sample_secret((m,),n,rad,rng)
    E=covariance(s,e,n,q)
    x=matvec_ring(A,s,n,q)
    if real:
        b=np.empty(m,dtype=object)
        for i in range(m): b[i]=radd(x[i],e[i],q)
    else:
        b=np.empty(m,dtype=object)
        for i in range(m): b[i]=rng.integers(0,q,size=n,dtype=np.int64)
    return A,b,E

def public_W(A,b,E,n,q):
    G=gram_matrix(A,b,E,n,q)
    return mat_det_ring(G,n,q)

def probe(n,q,m,d,trials=20000,seed=0,rad=1):
    rng=np.random.default_rng(seed)
    roots=split_roots(n,q)
    # pair alpha, alpha^-1; dedupe because alpha^-1 also appears
    pairs=[]; used=set()
    for a in roots:
        if a in used: continue
        ai=pow(a,-1,q); pairs.append((a,ai)); used.add(a); used.add(ai)
    stats={(r,rr):[[0,0],[0,0]] for r,rr in pairs}
    wdist={(r,rr):[{0:0,1:0},{0:0,1:0}] for r,rr in pairs}
    for t in range(trials):
        # same hidden covariance style but independent samples for real/random; exact game does not require same s/e across branches
        for branch in [0,1]:
            A,b,E=transcript(n,q,m,d,rng,real=(branch==0),rad=rad)
            W=public_W(A,b,E,n,q)
            for pair in pairs:
                val=poly_eval_mod(W,pair[0],q)
                stats[pair][branch][1]+=1
                stats[pair][branch][0]+=int(val==0)
    out=[]
    for pair,(r,rr) in stats.items():
        zr,tr=r; zz,tz=rr
        pr=zr/tr; pz=zz/tz
        out.append((pair,pr,pz,pr-pz,zr,zz,tr))
    return out

if __name__=='__main__':
    import sys,time
    n=int(sys.argv[1]) if len(sys.argv)>1 else 4
    q=int(sys.argv[2]) if len(sys.argv)>2 else 17
    m=int(sys.argv[3]) if len(sys.argv)>3 else 1
    d=int(sys.argv[4]) if len(sys.argv)>4 else 1
    trials=int(sys.argv[5]) if len(sys.argv)>5 else 2000
    t=time.time()
    rows=probe(n,q,m,d,trials)
    print(f'n={n} q={q} m={m} d={d} trials={trials} elapsed={time.time()-t:.2f}s')
    for pair,pr,pz,delta,zr,zz,tr in rows:
        print(f'rootpair={pair} P0_real={pr:.5f} P0_rand={pz:.5f} delta={delta:+.5f} zeros={zr}/{zz}')
