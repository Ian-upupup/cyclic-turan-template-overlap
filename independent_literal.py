"""Independent labelled-vertex oracle of two-template intersections (m <= 3)."""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
# Do not use study.edge or certificate.common to build the literal graphs.
def pairs(X,Y=None):
    if Y is None:return {tuple(sorted(e)) for e in combinations(X,2)}
    return {tuple(sorted((a,b))) for a in X for b in Y if a!=b}
def make(C,r,A0,T):
    A,B,D=[C[(r+i)%3] for i in range(3)]
    A0,T=set(A0),set(T)
    L=(pairs(A)-pairs(A0)) | (pairs(B)-pairs(B-T)) | pairs(D,A) | pairs(A0,T) | pairs(B-T,D)
    return L,(A-A0)|T
def opts(C,r):
    m=len(C[0])
    for t in range(m+1):
        for A0,T in product(combinations(sorted(C[r]),t),combinations(sorted(C[(r+1)%3]),t)):
            yield make(C,r,A0,T)
def old_system(C):
    A,B,D=C
    E={tuple(sorted(t)) for t in product(A,B,D)}
    for X,Y in ((A,B),(B,D),(D,A)):
        for x in combinations(X,2):
            for y in Y:E.add(tuple(sorted((*x,y))))
    return E
def independence(n,edges):
    adj=[0]*n
    for a,b in edges:adj[a]|=1<<b;adj[b]|=1<<a
    @lru_cache(None)
    def f(mask):
        if not mask:return 0
        # Use maximum degree pivot and branch by include/exclude on literal vertices.
        i=max((i for i in range(n) if mask>>i&1),key=lambda j:(adj[j]&mask).bit_count())
        rem=mask^(1<<i)
        return max(f(rem),1+f(rem&~adj[i]))
    return f((1<<n)-1)
def require(c,msg):
    if not c:raise AssertionError(msg)
def checks(m):
    from study import max_indep
    C=[set(range(i*m,(i+1)*m)) for i in range(3)]
    E=old_system(C)
    for r in (0,1,2):
        Ls=list(opts(C,r))
        for L,I in Ls:
            require(len(L)==(5*m*m-m)//2 and len(I)==m,'template link count')
            require(all(not all(e in L for e in combinations(t,2)) for t in E),'forbidden base triangle')
    for v in (0,1,2):
        counts=Counter();N=0
        for (L,I),(K,J) in product(opts(C,0),opts(C,v)):
            al=independence(3*m,L&K)
            joint=Counter((c,int(x not in I),int(x not in J)) for c in range(3) for x in C[c])
            require(al==max_indep(joint,0,v),'literal/macro mismatch')
            require(al<=2*m and al+len(I&J)<=2*m+1,'bound failed')
            counts[al,len(I&J)]+=1;N+=1
        require(max(a for a,b in counts)==2*m and max(a+b for a,b in counts)==2*m+1,'sharpness')
        require(N=={1:4,2:36,3:400}[m],'labelled pair count')
        print('m',m,'relative orientation',v,'labelled pairs',N,'distinct alpha/overlap combinations',len(counts))
    # Explicit witness that changing both-inactive diagonal to edgeless invalidates overlap formula.
    L,I=make(C,0,(),())
    bad=L-{e for e in L if set(e)<=I}
    require(independence(3*m,bad)>=2*m,'negative control')
    if m>1:require(independence(3*m,bad)+m>2*m+1,'negative control fails to detect lost cap')
if __name__=='__main__':
    for m in (1,2,3):checks(m)
    print('PASS independent labelled-vertex oracle; negative control rejects missing clique cap')
