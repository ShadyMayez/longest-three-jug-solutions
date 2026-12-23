# plain BFS over ALL states (interior included), directly from the pouring rule; independent of the chord model
import sys
from collections import deque
from multiprocessing import Pool
def ecc(A,B,C,T,N=1):
    cap=(A,B,C); best=0
    st=[(T-b-c,b,c) for b in range(B+1) for c in range(C+1) if 0<=T-b-c<=A]; ix={x:i for i,x in enumerate(st)}
    nb=[]
    for x in st:
        l=set()
        for p in range(3):
            for q in range(3):
                if p!=q:
                    d=min(x[p],cap[q]-x[q])
                    if d: y=list(x);y[p]-=d;y[q]+=d;l.add(ix[tuple(y)])
        nb.append(tuple(l))
    for s in range(len(st)):
        d={s:0};q=deque([s])
        while q:
            u=q.popleft()
            for v in nb[u]:
                if v not in d: d[v]=d[u]+1;q.append(v)
        if d[u]>best: best=d[u]
    return best
def job(a):
    kind,A,B=a
    out=[]
    if kind=="int":
        for C in range(1,B+1):
            for T in range(1,A+B+C): # no symmetry assumed
                out.append((A,B,C,T,ecc(A,B,C,T)))
    else:
        N=kind
        for C in range(1,B+1):
            for T in range(1,N*(A+B+C)//2+1): out.append((A,B,C,T/N,ecc(N*A,N*B,N*C,T)))
    return kind,A,out
if __name__=="__main__":
    jobs=[("int",A,B) for A in range(2,15) for B in range(1,A+1)]+[(3,A,B) for A in range(3,6) for B in range(1,A+1)]+[(4,A,B) for A in range(3,5) for B in range(1,A+1)]
    jobs.sort(key=lambda j:-(j[1]*(1 if j[0]=="int" else j[0]))**4*j[2])
    mx={};eq={}
    with Pool(8) as p:
        for k,A,out in p.imap_unordered(job,jobs):
            for a,B,C,T,D in out:
                if D>mx.get((k,A),0): mx[k,A]=D
                if k=="int" and T<=A and D>T: eq.setdefault((B>=T,C,T%2,D-T),0); eq[(B>=T,C,T%2,D-T)]+=1
    for k,A in sorted(mx,key=str):
        f=max(2*((A+1)//2),2*((2*A-4)//3)) if k=="int" else 8*A/3-1
        print(k,A,mx[k,A],"formula/bound",round(f,2),"OK" if (mx[k,A]==f if k=="int" else mx[k,A]<=max(f,2*A+1)) else "BAD")
    print("T<=A with D>T: (B>=T, C, T mod 2, D-T) ->count",eq)
