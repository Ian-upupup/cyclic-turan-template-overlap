from itertools import product
# Each orientation r has split active subset in class r, split inactive subset in next,
# and all active in third. Bit a=1 means active in that template.
# Outgoing rectangles: C -> A, A0 -> T, (B\\T) -> C.
def edge(c,a,d,b,r):
    if c==d:return not (a and b)   # including self-pairs of types, not vertex loops
    if (d-c)%3!=1:c,a,d,b=d,b,c,a
    k=(c-r)%3
    if k==0:return a==1 and b==0
    if k==1:return a==1
    return True
# joint type (class,active1,active2)
def masses(m,t,s,r,v):
    def count(c,p,rot):
        k=(c-rot)%3
        return (p,m-p,m)[k]
    active=[(count(c,t,r),count(c,s,v)) for c in range(3)]
    intervals=[range(max(0,a+b-m),min(a,b)+1) for a,b in active]
    for intersections in product(*intervals):
        cells={}
        for c,((a,b),j) in enumerate(zip(active,intersections)):
            for u,w,q in [(1,1,j),(1,0,a-j),(0,1,b-j),(0,0,m-a-b+j)]:
                if q:cells[c,u,w]=q
        yield intersections,cells
def common(x,y,r,v):
    c,a,b=x;d,g,h=y
    return edge(c,a,d,g,r) and edge(c,b,d,h,v)
def max_indep(cells,r,v):
    types=list(cells);n=len(types);w=[1 if common(x,x,r,v) else cells[x] for x in types]
    adj=[sum(1<<j for j,y in enumerate(types) if i!=j and common(x,y,r,v)) for i,x in enumerate(types)]
    def dp(mask):
        if not mask:return 0
        b=mask&-mask;i=b.bit_length()-1;rem=mask^b
        return max(dp(rem), w[i]+dp(rem&~adj[i]))
    return dp((1<<n)-1)
def run(M):
    for m in range(1,M+1):
        for v in (0,1):
            best=-1;arg=None;N=0
            for t,s in product(range(m+1),repeat=2):
                for ij,cells in masses(m,t,s,0,v):
                    N+=1; val=max_indep(cells,0,v)
                    if val>best:best=val;arg=(t,s,ij,cells)
            print(m,v,N,best,'excess',best-2*m,'arg',arg,flush=True)
if __name__=='__main__':
    run(12)
