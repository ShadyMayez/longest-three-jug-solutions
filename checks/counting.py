# counting claims for A>B>C, A<T, 2T<=S, integer contents; f = full weight (corner 1/2), o = states of the other two paths
import sys
from multiprocessing import Pool
sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from balance import comps
def job(A):
    bad=[];n=0
    for B in range(2,A):
        for C in range(1,B):
            S=A+B+C
            for T in range(A+1,S//2+1):
                if T>=B+C: continue
                n+=1;d=S-2*T;o=comps((A,B,C),T);cap=(A,B,C)
                P=[c for c in o if c[0]=="path"]
                if len(P)!=3 or any(c[0]=="iso" for c in o): bad.append((A,B,C,T,"paths"));continue
                F=[sum((1 if sum(y[i] in(0,cap[i]) for i in range(3))==1 else .5) for y in c[3] if any(y[i]==cap[i] for i in range(3))) for c in P]
                Lp=[c[2] for c in P]
                if sum(c[2] for c in o)!=S: bad.append((A,B,C,T,"S"))
                c0=[i for i in range(3) if (0,T-C,C) in P[i][3]][0]
                for i in range(3):
                    if i==c0 and T<=2*C:
                        if F[i]!=1 or Lp[i]!=(6 if T<2*C else 3): bad.append((A,B,C,T,"c0"))
                    elif F[i]<2: bad.append((A,B,C,T,"f"))
                    N=Lp[i];oo=sum(Lp)-N;fo=sum(F)-F[i]
                    if N>2*T+d-oo or N>2*(T-d-fo)+4: bad.append((A,B,C,T,"I/II"))
                    if d==1 and T%2 and oo<9 and N>6: bad.append((A,B,C,T,"o9",oo))
                    if d==0 and T%2 and oo<8 and N>6: bad.append((A,B,C,T,"o8",oo))
                    if N>6 and N>(2*T-8 if T%2 else 2*T-6): bad.append((A,B,C,T,"N",N))
                for c in o:
                    if c[0]=="cyc" and c[2]>6:
                        N=c[2]
                        if N+1>(2*T-5 if T%2 else 2*T-3): bad.append((A,B,C,T,"cycN",N))
    return n,bad
if __name__=="__main__":
    with Pool(5) as p: R=p.map(job,range(int(sys.argv[1]),3,-1),1)
    print("systems",sum(r[0] for r in R),"bad",sum(len(r[1]) for r in R),[b for r in R for b in r[1]][:10])
