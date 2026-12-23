# (1.1),(1.2),(1.3),3.3 distance claims, all starts, ground-truth BFS on full state graph
import sys
from collections import deque
N=int(sys.argv[1]);lo=int(sys.argv[2]);hi=int(sys.argv[3])
cnt={};nb=0
def chk(n,ok,info):
    global nb
    cnt[n]=cnt.get(n,0)+1
    if not ok:
        nb+=1
        if nb<30:print("FAIL",n,info,flush=True)
def run(Ai,Bi,Ci,T):
    cap=(Ai*N,Bi*N,Ci*N);A,B,C=cap;S=A+B+C;info=(Ai,Bi,Ci,T)
    st=[(a,b,T-a-b) for a in range(min(A,T)+1) for b in range(min(B,T-a)+1) if T-a-b<=C]
    def mv(s):
        r=[]
        for x in range(3):
            for y in range(3):
                m=min(s[x],cap[y]-s[y]) if x!=y else 0
                if m>0:
                    v=list(s);v[x]-=m;v[y]+=m;r.append((3-x-y,tuple(v)))
        return r
    M={s:mv(s) for s in st}
    # "raised": state content T of a jug with cap T counts as not full
    def ext(s):return [i for i in range(3) if s[i]==0 or (s[i]==cap[i] and not s[i]==T)]
    EX={s:ext(s) for s in st}
    reg=[s for s in st if len(EX[s])==1]
    # chords: from regular or mixed corner
    adj={}
    for s in st:
        e=EX[s]
        if len(e)==1:adj[s]=[v for i,v in M[s] if i!=e[0]]; chk("regular 2 chords",len(adj[s])==2,(info,s)); chk("non-chord -> corner",all(len(EX[v])>=2 for i,v in M[s] if i==e[0]),(info,s))
        elif len(e)==2 and (s[e[0]]==0)!=(s[e[1]]==0):
            f=3-e[0]-e[1];adj[s]=[v for i,v in M[s] if i==f];chk("mixed 1 chord",len(adj[s])==1,(info,s));chk("mixed: others->corner",all(len(EX[v])>=2 for i,v in M[s] if i!=f),(info,s))
        elif len(e)>=2:adj[s]=[];chk("iso: all pours->corner",all(len(EX[v])>=2 for i,v in M[s]),(info,s))
    comp={};sz={};ty={}
    for s in adj:
        if s in comp:continue
        q=[s];comp[s]=s
        for u in q:
            for v in adj[u]:
                if v not in comp:comp[v]=s;q.append(v)
        sz[s]=len(q);ty[s]='path' if any(len(EX[u])>=2 for u in q) else 'cyc'
        if len(q)==1:ty[s]='iso'
    small=set()
    if A<T<B+C:
        for s in reg:
            o=[i for i in range(3) if i!=EX[s][0]]
            if s[EX[s][0]]==0 and all(T-C<s[i]<C for i in o):small.add(s)
            if s[EX[s][0]]!=0 and all(S-T-C<cap[i]-s[i]<C for i in o):small.add(s)
    E=len(adj)-len(small)
    for s in st:
        d={s:0};q=deque([s])
        while q:
            u=q.popleft()
            for i,v in M[u]:
                if v not in d:d[v]=d[u]+1;q.append(v)
        interior=len(EX[s])==0
        for t in adj:
            if len(EX[t])>=2:chk("(1.2)",d.get(t,99)<=2,(info,s,t))
        for t,x in d.items():
            if t==s:continue
            chk("t boundary",t in adj,(info,s,t))
            n=sz[comp[t]];k=ty[comp[t]]
            if k=='cyc':
                chk("cycle entered from itself/interior",interior or comp.get(s)==comp[t],(info,s,t))
                chk("(1.1)",x<=((n+1)//2 if interior else n//2),(info,s,t,x,n))
            elif k=='path':chk("(1.3)",2*x<=n+3,(info,s,t,x,n))
            if N==1 and A>B>C and A<T<B+C:chk("2dist<=E-4",2*x<=E-4,(info,s,t,x,E))
            if A>B==C and A<T<B+C and k=='path':chk("3.5 path dist<=3",x<=3,(info,s,t,x))
            if T<=C:chk("T<=C dist<=3",x<=3,info)
for Ai in range(lo,hi+1):
    for Bi in range(1,Ai+1):
        for Ci in range(1,Bi+1):
            for T in range(0,N*(Ai+Bi+Ci)+1):
                if T<=N*Ai or T<N*(Bi+Ci):run(Ai,Bi,Ci,T)
print("N",N,lo,hi,"fails",nb,cnt)
