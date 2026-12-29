"""Full integer-parameter census, not the proof for unbounded m."""
from itertools import product
from study import masses,max_indep
def require(c,msg):
    if not c:raise RuntimeError(msg)
def main():
    N=0
    print('m orientation tuples max(alpha-2m) max(alpha+overlap-2m)')
    for m in range(1,13):
        for v in (0,1):
            best=best2=-999;k=0
            for t,s in product(range(m+1),repeat=2):
                for _,counts in masses(m,t,s,0,v):
                    alpha=max_indep(counts,0,v)
                    overlap=sum(z for (_,a,b),z in counts.items() if a==b==0)
                    require(alpha<=2*m and alpha+overlap<=2*m+1,'bound')
                    best=max(best,alpha-2*m);best2=max(best2,alpha+overlap-2*m);N+=1;k+=1
            require((best,best2)==(0,1),'sharpness')
            print(m,v,k,best,best2)
    require(N==7222,'full tuple count')
    print('PASS full integer tuples',N,'m=1..12')
if __name__=='__main__':main()
