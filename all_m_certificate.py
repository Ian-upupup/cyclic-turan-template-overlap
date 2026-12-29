"""A small integer certificate of the all-m two-template overlap inequality."""
from itertools import product, combinations
from collections import Counter
# A role is (class, outgoing-active in template 1, outgoing-active in template 2).
# These encode the three rectangles exactly in cyclic order.
def linked(role1,role2,template,orientation):
    c=role1[0];d=role2[0];a=role1[template+1];b=role2[template+1]
    if c==d:return a*b==0
    if (d-c)%3!=1:
        c,d,a,b=d,c,b,a
    i=(c-orientation)%3
    return [a==1 and b==0,a==1,True][i]
def common(x,y,v):
    return linked(x,y,0,0) and linked(x,y,1,v)
def vertex_roles(v):
    # Generate all possible types, including types whose occupancy can be zero.
    if v==0:return [(c,a,b) for c in (0,1) for a,b in product((0,1),repeat=2)]+[(2,1,1)]
    return [(0,a,1) for a in (0,1)]+[(1,a,b) for a,b in product((0,1),repeat=2)]+[(2,1,b) for b in (0,1)]
def generators(v):
    if v==0:
        g=[Counter([(0,a,b),(1,1-a,1-b),(2,1,1)]) for a,b in product((0,1),repeat=2)]
        # P/Q with equal margins: two diagonal cells in P vs two off-diagonal in Q, or vice versa.
        g.extend([Counter([(0,0,0),(0,1,1),(1,1,0),(1,0,1),(2,1,1),(2,1,1)]),
                  Counter([(0,0,1),(0,1,0),(1,1,1),(1,0,0),(2,1,1),(2,1,1)])])
        return g
    return [Counter([(0,1-a,1),(1,a,b),(2,1,1-b)]) for a,b in product((0,1),repeat=2)]
def require(test,msg):
    if not test:raise RuntimeError(msg)
def mass(n):
    by=[sum(k for x,k in n.items() if x[0]==c) for c in range(3)]
    require(by[0]==by[1]==by[2],'balanced generator')
    return by[0]
def overlap(n):return sum(k for x,k in n.items() if x[1:]==(0,0))
def linear(n,S,v,lam):
    return sum(n[x] for x in S if not common(x,x,v))+lam*overlap(n)-2*mass(n)
def score(n,S,v,lam):
    return linear(n,S,v,lam)+sum(n[x]>0 for x in S if common(x,x,v))
def cert(v):
    roles=vertex_roles(v);g=generators(v)
    sets=[]
    for m in range(1<<len(roles)):
        S=tuple(x for i,x in enumerate(roles) if (m>>i)&1)
        if not any(common(x,y,v) for x,y in combinations(S,2)):
            sets.append(S)
    require((len(roles),len(sets),len(g))==((9,50,6) if v==0 else (8,45,4)), "complete enumeration counts")
    best={0:-10**9,1:-10**9};N=0
    for S in sets:
        # Unbounded generator directions: linear slopes are all nonpositive.
        for h in g:
            for lam in (0,1):
                require(linear(h,S,v,lam)<=0,('positive slope',v,S,h,lam))
                N+=1
        for pat in range(1,1<<len(g)):
            n=Counter()
            for i,h in enumerate(g):
                if pat>>i&1:n.update(h)
            for lam,bound in [(0,0),(1,1)]:
                f=score(n,S,v,lam)
                require(f<=bound,('bad truncated coefficient vector',v,S,pat,lam,f))
                best[lam]=max(best[lam],f)
    require(best=={0:0,1:1},('sharp upper maxima',best))
    print('orientation',v,'roles',len(roles),'compatible sets',len(sets),'generators',len(g),'slope checks',N,'truncated checks',2*len(sets)*((1<<len(g))-1),'max m',sum(mass(h) for h in g),'sharp scores',best)
if __name__=='__main__':
    cert(0);cert(1);print('PASS all-m certificate')
