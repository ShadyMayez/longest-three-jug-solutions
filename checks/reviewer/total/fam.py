from collections import deque
def bfs(cap,s):
    d={s:0};q=deque([s])
    while q:
        x=q.popleft()
        for i in range(3):
            for j in range(3):
                if i!=j:
                    m=min(x[i],cap[j]-x[j])
                    if m:
                        y=list(x);y[i]-=m;y[j]+=m;y=tuple(y)
                        if y not in d:d[y]=d[x]+1;q.append(y)
    return d
bad=0
for m in range(3,151):
    for T,cap in((2*m,(2*m-1,m+1,m)),(2*m+1,(2*m,m+2,m+1))):
        A,B,C=cap; d=bfs(cap,(m,0,C)); assert T>A and 2*T<=sum(cap)
        if max(d.values())!=2*m-2: bad+=1;print("a",T,max(d.values()))
        if d[(A,0,1)]!=1 or d[(0,B,T-B)]!=2: bad+=1;print("ends",T)
for T in range(1,60):
    for D,u in((3,1),(5,2),(7,1)):
        d=bfs((T*D,T*D,D),(0,T*D-u,u))
        if max(d.values())!=2*T+1: bad+=1;print("b",T,D,max(d.values()))
for T in range(2,150):
    cap=(T,T,2 if T%2 else 1)
    if max(bfs(cap,(T,0,0)).values())!=2*((T+1)//2): bad+=1;print("c",T)
print("families bad",bad)
