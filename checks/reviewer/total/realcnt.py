# real contents = multiples of 1/D: every numerical statement of the subsection "Real contents"
import sys
from multiprocessing import Pool
from collections import Counter
from cnt import comps
def cl(x): return -((-x)//1)
def job(a):
    A,D=a;bad=[];n=0
    for B in range(1,A+1):
        for C in range(1,B+1):
            S=A+B+C
            for T in range(1,S*D//2+1):   # T in units 1/D
                n+=1;cap=(A*D,B*D,C*D);ce=(T+D-1)//D
                def B_(w): bad.append(((A,B,C),T,D,w))
                if T<=A*D:
                    # convention: a jug with capacity>=T is never full
                    cc=tuple(c if c<T else 10**9 for c in cap)
                    continue_=False
                    V,iso,K=comps2(cc,cap,T)
                    for ps,P,L in K:
                        cs={tuple(sorted(y%D for y in x)) for x in P}
                        if len(cs)!=1: B_("classes")
                        z=list(cs.pop());z.remove(0);u,v=z;N=len(P)
                        if u!=v and u and v:
                            if ps==0 or N>4*ce+2: B_("T<=A diff")
                        elif u!=v:
                            if N>4*(T//D)+2 or T%D==0: B_("T<=A one integer class")
                        elif N>2*ce+2: B_("T<=A equal")
                        if ps==0 and T%D==0 and N>2*ce+2: B_("T<=A path T integer")
                        if (N+(3 if ps==0 else 1))//2>2*ce+1: B_("T<=A final")
                    continue
                V,iso,K=comps(cap,T)
                if iso: B_("iso")
                X=Counter();FX=Counter()
                for x,e in V.items():
                    key=tuple(sorted(y%D for y in x));X[key]+=1;FX[key]+=sum(1 for q in e if q<0)
                r=ce*D-T;de=S*D-2*T
                if (de-2*r)%D: B_("integer")
                for ps,P,L in K:
                    key=tuple(sorted(y%D for y in P[0]));N=len(P)
                    if any(tuple(sorted(y%D for y in x))!=key for x in P): B_("K in X")
                    if X[key] not in(S,2*S): B_("X size")
                    if X[key]==S: 
                        if N>S: B_("N>S")
                        continue
                    if FX[key]*D>2*(T-de)+6*r: B_("full count")
                    if N*D>4*T+2*de: B_("b1")
                    if ps==1 and N*D>4*(T-de)+12*r+6*D: B_("b2")
                    if ps==0 and (N*D>4*T+2*de-4*D or N*D>4*(T-de)+12*r+4*D or N>4*ce): B_("path")
                    if ps==1 and N>4*ce+2: B_("cyc")
    return n,bad
def comps2(cc,cap,T):
    # contents never exceed T, so capacities >=T can be replaced by a very large number
    A,B,C=[min(c,T) for c in cap]
    V={}
    for a in range(A+1):
        for b in range(B+1):
            c=T-a-b
            if 0<=c<=C:
                x=(a,b,c);e=[(-1 if x[i]==cc[i] else 1) if x[i] in(0,cc[i]) else 0 for i in range(3)]
                if any(e): V[x]=e
    def nb(x,last):
        e=V[x]
        if sum(map(bool,e))>2 or (sum(map(bool,e))==2 and sum(e)!=0): return None
        for i in range(3):
            if e[i] or i==last: continue
            j,k=[q for q in range(3) if q!=i]
            for s,t in((j,k),(k,j)):
                m=min(x[s],cc[t]-x[t])
                if m: y=list(x);y[s]-=m;y[t]+=m;return i,tuple(y)
        return None
    seen=set();out=[];iso=[x for x in V if nb(x,None) is None]
    for ps in(0,1):
        for x in V:
            if x in seen or x in iso or (sum(map(bool,V[x]))==2)!=(ps==0): continue
            P=[x];L=[];seen.add(x);cur=x;last=None
            while True:
                r=nb(cur,last)
                if r is None: break
                last,cur=r;L.append(last)
                if cur==x: break
                P.append(cur);seen.add(cur)
            out.append((ps,P,L))
    return V,iso,out
if __name__=="__main__":
    J=[(A,D) for D,m in((1,24),(2,17),(3,14),(4,11),(5,10),(7,8),(11,6)) for A in range(1,m+1)]
    J.sort(key=lambda t:-(t[0]**5*t[1]**3))
    with Pool(8) as p: R=p.map(job,J,1)
    b=[x for r in R for x in r[1]]
    print("systems",sum(r[0] for r in R),"bad",len(b),Counter(x[3] for x in b),b[:8])
