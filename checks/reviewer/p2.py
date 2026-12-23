from collections import deque
from math import floor,ceil
# 1 comparison of terms
f=lambda A:2*((A+1)//2);g=lambda A:2*((2*A-4)//3)
print("equal:",[A for A in range(3,400) if f(A)==g(A)],"first larger:",[A for A in range(3,400) if f(A)>g(A)])
D=lambda A:max(f(A),g(A))
print("D>4/3(A-2):",[A for A in range(3,400) if 3*D(A)>4*(A-2)])
print("equality not 2 mod 3 or missing:",[A for A in [8]+list(range(10,400)) if (3*D(A)==4*(A-2))!=(A%3==2)])
def pr(s,cap,x,y):
    m=min(s[x],cap[y]-s[y])
    if m<=0:return None
    v=list(s);v[x]-=m;v[y]+=m;return tuple(v)
def mv(s,cap):return [(3-x-y,pr(s,cap,x,y)) for x in range(3) for y in range(3) if x!=y and pr(s,cap,x,y)]
def bfs(s,cap):
    d={s:0};q=deque([s])
    while q:
        u=q.popleft()
        for i,v in mv(u,cap):
            if v not in d:d[v]=d[u]+1;q.append(v)
    return d
def chord(s,cap,i):
    r=[v for j,v in mv(s,cap) if j==i];assert len(r)==1,(s,cap,i,r);return r[0]
# 2 (eq:three),(eq:five) as printed
b3=b5=n3=n5=n5fix=0;ex=None
for A in range(3,16):
  for B in range(1,A):
    for C in range(1,B):
      for T in range(A+1,B+C):
        if 2*T>A+B+C:continue
        al,be=T-A,T-B;cap=(A,B,C)
        for b in range(be+1,C):
            s=(T-b,b,0);w=[]
            for i in(0,2,1):s=chord(s,cap,i);w.append(s)
            n3+=1;b3+=w!=[(T-b,0,b),(0,T-b,b),(b,T-b,0)]
        for b in range(C+1,C+al):
            s=(T-b,b,0);w=[];bp=C+al-b
            for i in(0,1,2,0,1):s=chord(s,cap,i);w.append(s)
            n5+=1;base=[(T-b,b-C,C),(A,b-C,bp),(be-bp,B,bp),(be-bp,B+bp-C,C)]
            assert w[:4]==base
            if w[4]!=(be-C+b,B+al-b,0):
                b5+=1;ex=ex or (cap,T,b,w[4],(be-C+b,B+al-b,0))
            n5fix+=w[4]!=(be-al+b,B+al-b,0)
print("eq3 cases",n3,"bad",b3,"| eq5 cases",n5,"printed last state bad",b5,"with beta-alpha+b bad",n5fix,"example",ex)
# 3 figure
d=bfs((5,0,5),(8,7,5));print("figure: d(415)",d[(4,1,5)],"ends",d[(8,0,2)],d[(0,7,3)],"max",max(d.values()))
# 4 orientation etc. for paths and class/length counts in 5.1
def ext(s,cap,T):return [i for i in range(3) if s[i]==0 or (s[i]==cap[i] and cap[i]<T)]
cn={}
def chk(n,ok,i):
    c=cn.setdefault(n,[0,0]);c[0]+=1
    if not ok:
        c[1]+=1
        if c[1]<4:print("FAIL",n,i)
def comps(cap,T):
    bd=[(a,b,T-a-b) for a in range(min(cap[0],T)+1) for b in range(min(cap[1],T-a)+1) if T-a-b<=cap[2]]
    bd=[s for s in bd if ext(s,cap,T)];mix=[s for s in bd if len(ext(s,cap,T))==2 and sum(s[i]==0 for i in ext(s,cap,T))==1]
    seen=set()
    for c in mix:
        if c in seen:continue
        i=3-sum(ext(c,cap,T));P=[c];L=[]
        while True:
            n=chord(P[-1],cap,i);L.append(i);P.append(n);e=ext(n,cap,T)
            if len(e)==2:break
            i=3-i-e[0]
        seen.update(P);yield 'path',P,L
    for s in bd:
        if s in seen or len(ext(s,cap,T))!=1:continue
        i=(ext(s,cap,T)[0]+1)%3;P=[s];L=[]
        while True:
            n=chord(P[-1],cap,i);L.append(i)
            if n==s:break
            P.append(n);i=3-i-ext(n,cap,T)[0]
        seen.update(P);yield 'cyc',P,L
for N,hi in((1,11),(3,6),(4,5),(5,5),(7,4)):
  for A in range(1,hi+1):
    for B in range(1,A+1):
      for C in range(1,B+1):
        cap=(A*N,B*N,C*N)
        for T in range(1,A*N+1):
          for k,P,L in comps(cap,T):
            if k=='path':
                z=[j for j,s in enumerate(P) if s[0]==0]
                if cap[2]<T<cap[1]+cap[2] and cap[1]<T:
                    fw=[(L[j-1] if j else None,L[j] if j<len(L) else None) for j in z]
                    ok1=all(x in(None,2) and y in(None,1) for x,y in fw);ok2=all(x in(None,1) and y in(None,2) for x,y in fw)
                    chk("path orientation",ok1 or ok2,(cap,T,P[0],fw))
                    Q=P if ok1 else P[::-1]
                    for j,s in enumerate(Q):
                        if s==(0,T-cap[2],cap[2]):chk("c-full corner first",j==0,(cap,T))
                        if s==(0,cap[1],T-cap[1]):chk("b-full corner last",j==len(Q)-1,(cap,T))
            cl=[tuple(sorted(x%N for x in s)) for s in P];chk("classes constant",len(set(cl))==1,(cap,T,P[0]))
            u,v=None,None
            c=list(cl[0]);c.remove(0);u,v=c
            t=ceil(T/N);fl=T//N;n=len(P)
            chk("path has integer class",k=='cyc' or 0 in(u,v),(cap,T))
            if u!=v and 0 not in(u,v):chk("4ceil+2",n<=4*t+2 and k=='cyc',(cap,T,n))
            elif u!=v:chk("4floor+2",n<=4*fl+2 and T%N,(cap,T,n))
            else:chk("2ceil+2",n<=2*t+2,(cap,T,n))
print(cn)
