# integer contents, A>=B>=C, A<T, 2T<=S: every numerical statement of the subsection "Upper bound for integer contents"
import sys
from multiprocessing import Pool
def comps(cap,T):
    A,B,C=cap
    V={}
    for a in range(A+1):
        for b in range(B+1):
            c=T-a-b
            if 0<=c<=C:
                x=(a,b,c); e=[(-1 if x[i]==cap[i] else 1) if x[i] in(0,cap[i]) else 0 for i in range(3)]
                if any(e): V[x]=e
    def nb(x,last):
        e=V[x]
        if sum(map(bool,e))>2 or (sum(map(bool,e))==2 and sum(e)!=0): return None
        for i in range(3):
            if e[i] or i==last: continue
            j,k=[q for q in range(3) if q!=i]
            for s,t in((j,k),(k,j)):
                m=min(x[s],cap[t]-x[t])
                if m: y=list(x);y[s]-=m;y[t]+=m;return i,tuple(y)
        return None
    seen=set();out=[]
    iso=[x for x,e in V.items() if nb(x,None) is None]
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
def job(A):
    bad=[];n=0;st={}
    for B in range(1,A+1):
        for C in range(1,B+1):
            S=A+B+C
            for T in range(A+1,S//2+1):
                n+=1;cap=(A,B,C);V,iso,K=comps(cap,T);al,be,ga,de=T-A,T-B,T-C,S-2*T
                def B_(w): bad.append((cap,T,w))
                if iso: B_("iso")
                if len(V)!=S: B_("S")
                if not T<B+C: B_("T<B+C")
                f=[];M=[]
                for ps,P,L in K:
                    g=sum(1 for x in P if sum(map(bool,V[x]))==1 and sum(V[x])<0);c=sum(1 for x in P if sum(map(bool,V[x]))==2);e=len(P)-g-c
                    f.append(g+c/2);M.append(e-g)
                    if len(P)!=2*f[-1]+M[-1]: B_("NfM")
                if sum(f)!=T-de: B_("sum f")
                pa=[i for i in range(len(K)) if K[i][0]==0]
                if len(pa)!=3: B_("3 paths");continue
                c0=(0,ga,C)
                p0=[i for i in pa if c0 in K[i][1]][0]
                low=2*(T//2)-2
                sm=lambda P: all(0 in x and max(x)<C for x in P) or all(0 in(A-x[0],B-x[1],C-x[2]) and max(A-x[0],B-x[1],C-x[2])<C for x in P)
                if A>B>C:
                    for i in pa:
                        N=len(K[i][1]);o=sum(len(K[j][1]) for j in pa)-N;fo=sum(f[j] for j in pa)-f[i]
                        if N>2*T+de-o or N>2*T-2*de-2*fo+4: B_("eq two")
                        if N>6 and N>(2*T-8 if T%2 else 2*T-6): B_("eq goal")
                        if T>2*C and f[i]<2: B_("f>=2")
                        if T<=2*C:
                            if i==p0:
                                if f[i]!=1 or N!=(6 if T<2*C else 3) or (ga,0,C) not in K[i][1]: B_("c0c5")
                            elif f[i]<2: B_("f>=2 b")
                        if T>2*C and de==0 and o<8: B_("o8")
                        if T>2*C and de==1 and T%2 and o<9: B_("o9")
                        if N>6 and T==2*C and (o<6 or (de==1 and o<7) or fo<3): B_("T=2C")
                        if N>6 and T<2*C and (o<9 or fo<3 or (de==2 and T%2 and o<10)): B_("T<2C")
                        if N==4:
                            E={K[i][1][0],K[i][1][-1]}
                            if not((E=={c0,(A,al,0)} and A==2*C) or (E=={(ga,0,C),(be,B,0)} and B==2*C)): B_("4 states")
                    if sum(len(K[i][1])==4 for i in pa)>1: B_("two 4 paths")
                if A>B==C and sorted(len(K[i][1]) for i in pa)!=[2,4,4]: B_("244")
                for i,(ps,P,L) in enumerate(K):
                    if any(f[j]<1 for j in pa): B_("f>=1")
                    if ps and not sm(P) and A>B:
                        N=len(P);q=11 if B>C else 10
                        if N>2*T+de-q or N>2*T-2*de or N+1>2*T-5: B_("cycle")
                    if A==B:
                        r=sum(1 for l in L if l==2)
                        if r>(2 if ps else 1): B_("c-chords")
                        if len(P)>2*(2*A/C+3): B_("run")
                        if C==2 and (T!=A+1 or 2*len(P)and len(P)+3>max(A+4,5)): B_("C=2")
    return n,bad
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    with Pool(8) as p: R=p.map(job,range(hi,lo-1,-1),1)
    b=[x for r in R for x in r[1]]
    from collections import Counter
    print("A",lo,hi,"systems",sum(r[0] for r in R),"bad",len(b),Counter(x[2] for x in b),b[:8])
