# Tests, with contents multiples of 1/N (everything scaled by N): caps A,B,C integers, any order of sizes, 2T<=S.
# (1) canonical orientation, (2) |M|<=4 paths, <=6 cycles, (3) reduction (A,B,C,T)->(A-C,B-C,C,T-C) keeps the list of M values
import sys
from collections import Counter
from multiprocessing import Pool
def comps(cap,T):
    A,B,C=cap; full=[c if c<T else None for c in cap]   # a jug with capacity>=T is never called full
    V=set()
    def st(i): return lambda x:0
    def isx(x,i): return x[i]==0 or (full[i] is not None and x[i]==full[i])
    for a in range(0,min(A,T)+1):
        for b in ({0,B,T-a,T-a-C} if a not in(0,A) else range(0,min(B,T-a)+1)):
            c=T-a-b
            if 0<=b<=B and 0<=c<=C: V.add((a,b,c))
    V=[x for x in V if any(isx(x,i) for i in range(3))]
    def nb(x):
        r=[]
        for i in range(3):
            if isx(x,i): continue
            j,k=[q for q in range(3) if q!=i]; s=x[j]+x[k];lo=max(0,s-cap[k]);hi=min(cap[j],s)
            y=list(x); y[j]=hi if x[j]==lo else lo; y[k]=s-y[j]; y=tuple(y)
            if y!=x: r.append((i,y))
        return r
    G={x:nb(x) for x in V}; seen=set(); out=[]
    for x in sorted(V,key=lambda x:(sum(isx(x,i) for i in range(3))<2,x)):
        if x in seen: continue
        seen.add(x);P=[x];L=[];cur=x;prev=None;ne=sum(isx(x,i) for i in range(3))
        corner=ne>=2
        while True:
            nx=[(i,y) for i,y in G[cur] if not L or i!=L[-1]]
            if not nx: break
            i,y=nx[0];L.append(i)
            if y==x: break
            if y in seen: return None
            seen.add(y);P.append(y);cur=y
        if not L: out.append(("iso",0,1,tuple(P)));continue
        M=0;ty="path" if corner else "cyc";sg=set()
        for idx,y in enumerate(P):
            ex=[i for i in range(3) if isx(y,i)]
            if len(ex)==1:
                e=1 if y[ex[0]]==0 else -1; M+=e
                l2=L[idx] if idx<len(L) else L[0]; l1=L[idx-1] if idx>0 else L[-1]
                sg.add(e*(1 if (l2-l1)%3==1 else -1))
        if len(sg)>1: return None
        if abs(M)>(4 if ty=="path" else 6): return None
        out.append((ty,M,len(P),tuple(P)))
    return out
def job(a):
    A,N=a;bad=0;n=0;red=0;vals=Counter()
    for B in range(1,A+1):
        for C in range(1,B+1):
            S=(A+B+C)*N;cap=(A*N,B*N,C*N)
            for T in range(1,S//2+1):
                o=comps(cap,T);n+=1
                if o is None: bad+=1;print("BAD",A,B,C,T,N);continue
                for c in o: vals[c[0],c[1]]+=1
                if B>C and T>C*N:
                    red+=1;Cn=C*N
                    n2=comps((cap[0]-Cn,cap[1]-Cn,Cn),T-Cn)
                    keep=Counter()
                    for ty,M,L,P in o:
                        if ty=="iso": continue
                        if any(0 in y and max(y)<=Cn for y in P) and all(max(y)<=Cn for y in P): continue      # small cycles and boundary triangle, T<=2C
                        k=[N*x for x in (A,B,C)];Q=[tuple(k[i]-y[i] for i in range(3)) for y in P]
                        if all(0 in y and max(y)<=Cn for y in Q): continue
                        keep[ty,M]+=1
                    new=Counter((ty,M) for ty,M,L,P in n2 if ty!="iso")
                    if keep!=new: bad+=1;print("REDUCTION",A,B,C,T,N,dict(keep-new),dict(new-keep))
    return bad,n,red,vals
if __name__=="__main__":
    J=[(A,1) for A in range(1,int(sys.argv[1])+1)]+[(A,2) for A in range(1,int(sys.argv[2])+1)]+[(A,3) for A in range(1,int(sys.argv[3])+1)]+[(A,5) for A in range(1,int(sys.argv[4])+1)]
    J.sort(key=lambda j:-(j[0]**4*j[1]**2));b=n=r=0;V=Counter()
    with Pool(8) as p:
        for x in p.imap_unordered(job,J): b+=x[0];n+=x[1];r+=x[2];V+=x[3]
    print("systems",n,"reductions",r,"failures",b);print(sorted(V.items()))
