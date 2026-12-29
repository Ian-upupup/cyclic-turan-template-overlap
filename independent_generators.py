"""Independent verification of finite proof certificate on actual vertices.
Constructs literal templates from abstract bit tables, not the macro adjacency.
"""
from itertools import combinations,product
from collections import Counter
from independent_literal import make,independence,require
def complete(n,edges,keep):
    remap={v:i for i,v in enumerate(sorted(keep))}
    return independence(len(keep),{tuple(sorted((remap[x],remap[y]))) for x,y in edges if x in keep and y in keep})
def build(first,second,v):
    # Same orientation: first & second are lists of A/Q common-margin two-bit records.
    # Distinct orientation: first is the B joint active-status list; second ignored.
    m=len(first);C=[set(range(c*m,(c+1)*m)) for c in range(3)]
    if v==0:
        A0={x for x,(a,b) in enumerate(first) if a}
        A1={x for x,(a,b) in enumerate(first) if b}
        T0={m+x for x,(a,b) in enumerate(second) if a}
        T1={m+x for x,(a,b) in enumerate(second) if b}
    else:
        A0={x for x,(a,b) in enumerate(first) if not a}
        T0={m+x for x,(a,b) in enumerate(first) if not a}
        A1={m+x for x,(a,b) in enumerate(first) if b}
        T1={2*m+x for x,(a,b) in enumerate(first) if b}
    L,I=make(C,0,A0,T0)
    K,J=make(C,v,A1,T1)
    require(len(A0)==len(T0) and len(A1)==len(T1),'balanced finite templates')
    return m,L&K,I&J
def run(v):
    bits=list(product((0,1),repeat=2))
    gens=[([z],[z]) for z in bits]
    if v==0:gens += [([(0,0),(1,1)],[(0,1),(1,0)]), ([(0,1),(1,0)],[(0,0),(1,1)])]
    s=0;u=0;best=(-999,-999)
    for A,B in gens:
        m,E,I=build(A,B,v)
        a=complete(3*m,E,set(range(3*m))-I)
        require(a<=2*m and a+len(I)<=2*m,'nonpositive generator slopes, literal')
        s+=2
    for pat in range(1,1<<len(gens)):
        A=[];B=[]
        for i,(a,b) in enumerate(gens):
            if (pat>>i)&1:A+=a;B+=b
        m,E,I=build(A,B,v);a=independence(3*m,E);o=len(I)
        require(a<=2*m and a+o<=2*m+1,('literal truncated check',v,pat,m,a,o))
        best=max(best[0],a-2*m),max(best[1],a+o-2*m)
        u+=2
    require(best==(0,1),'sharp literal inequality')
    require((s,u)==((12,126) if v==0 else (8,30)),'literal generated counts')
    print('orientation',v,'literal generator slope checks',s,'literal truncated checks',u,'maxima',best)
if __name__=='__main__':
    run(0);run(1);print('PASS independent literal certificate')
