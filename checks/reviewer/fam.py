import sys
from collections import deque
from math import floor
def mv(s,cap):
    for x in range(3):
        for y in range(3):
            if x!=y:
                m=min(s[x],cap[y]-s[y])
                if m>0:
                    v=list(s);v[x]-=m;v[y]+=m;yield 3-x-y,tuple(v)
def bfs(s,cap):
    d={s:0};q=deque([s])
    while q:
        u=q.popleft()
        for i,v in mv(u,cap):
            if v not in d:d[v]=d[u]+1;q.append(v)
    return d
def ext(s,cap):return [i for i in range(3) if s[i] in(0,cap[i])]
def path(c,cap):
    # walk chords from corner; returns states and chord letters
    f=[i for i in range(3) if i not in ext(c,cap)][0]
    P=[c];w='';i=f;cur=c
    while True:
        nx=[v for j,v in mv(cur,cap) if j==i];assert len(nx)==1
        cur=nx[0];P.append(cur);w+='abc'[i]
        e=ext(cur,cap)
        if len(e)==2:return P,w
        assert len(e)==1
        i=3-i-e[0]
fails=0
def T(c,m):
    global fails
    if not c:fails+=1;print("FAIL",m)
for k in range(2,41):
    # family 1
    A,B,C,Tt=3*k+2,3*k+1,2*k+1,4*k+2;cap=(A,B,C);p,q,r=Tt-A,Tt-B,Tt-C
    T((p,q,r,A+B+C-2*Tt)==(k,k+1,2*k+1,0),("f1 pqr",k))
    P,w=path((A,0,p),cap)
    T(P[-1]==(0,B,q),("f1 end",k));T(len(w)==8*k-3,("f1 L",k,len(w)))
    exp='cab'+('acb'+'abcab')*(k-1)+'ac';T(w==exp,("f1 word",k,w,exp))
    bots=[s[1] for s in P if s[2]==0]
    eb=[]
    for j in range(k-1):eb+=[2*k-j,2*k+2+j]
    eb.append(k+1);T([b for b in bots if 0<b<B and True]==eb,("f1 bottoms",k,bots,eb))
    s=(2*k+1,0,2*k+1);d=bfs(s,cap);T(s not in P and d[P[0]]==1 and d[P[-1]]==2 and max(d[x] for x in P)==4*k==max(d.values()),("f1 dist",k,max(d.values())))
    if k>=3:
        A,B,C,Tt=3*k+1,3*k,2*k,4*k;cap=(A,B,C);p,q,r=Tt-A,Tt-B,Tt-C
        T((p,q,r,A+B+C-2*Tt)==(k-1,k,2*k,1),("f2 pqr",k))
        P,w=path((A,0,p),cap);T(P[-1]==(A,p,0) and len(w)==8*k-8,("f2",k,len(w)))
        exp='cab'+('acbabcab')*(k-2)+'acb'+'ab';T(w==exp,("f2 word",k,w,exp))
        s=(k,k,2*k);d=bfs(s,cap);T(s not in P and d[P[0]]==2==d[P[-1]] and max(d[x] for x in P)==4*k-2==max(d.values()),("f2 dist",k))
        T(set(v for i,v in mv(s,cap))=={(0,r,C),(r,0,C),(k,3*k,0),(3*k,k,0)},("f2 pours",k))
        A,B,C,Tt=3*k,3*k-1,2*k,4*k-1;cap=(A,B,C);p,q,r=Tt-A,Tt-B,Tt-C
        T((p,q,r,A+B+C-2*Tt)==(k-1,k,2*k-1,1),("f3 pqr",k))
        P,w=path((A,0,p),cap);T(P[-1]==(0,B,q) and len(w)==8*k-11,("f3",k,len(w)))
        exp='cab'+('acbabcab')*(k-2)+'ac';T(w==exp,("f3 word",k,w,exp))
        s=(2*k,0,2*k-1);d=bfs(s,cap);T(s not in P and d[P[0]]==1 and d[P[-1]]==2 and max(d[x] for x in P)==4*k-4==max(d.values()),("f3 dist",k))
    # sharpness
    for N in(3,4,5,7):
        A,B,C,Tt=(3*k+1)*N,3*k*N,2*k*N,4*k*N;cap=(A,B,C)
        for f in range(1,N):
            b=(k-1)*N+f
            s=(Tt-b,b,0);cur=s;i=0;cyc=[s]
            while True:
                nx=[v for j,v in mv(cur,cap) if j==i];cur=nx[0]
                if cur==s:break
                cyc.append(cur);i=3-i-ext(cur,cap)[0]
            half=2*f==N
            T(len(cyc)==(8*k+1 if half else 16*k+2),("sharp size",k,N,f,len(cyc)))
            if not half and k<=14:
                d=bfs(s,cap);T(d[cyc[8*k+1]]==8*k+1==floor((8*(3*k+1))/3-1+1e-9),("sharp dist",k,N,f,d[cyc[8*k+1]]))
# lower family T<=A
for A in range(3,60):
    A1=A if A%2 else A-1;cap=(A,A1,2);d=bfs((A1,0,0),cap);T(max(d.values())==A1+1==2*((A+1)//2),("low",A))
# small k in families 2/3
for k in(2,):
    print("k=2 fam2/3 validity only")
print("fails",fails)
