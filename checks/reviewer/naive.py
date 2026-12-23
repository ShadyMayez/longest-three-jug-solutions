# fully naive: BFS from every state over all states, pour rule only
import sys
from collections import deque
def D_all(A,B,C,T):
    cap=(A,B,C)
    states=[(a,b,T-a-b) for a in range(min(A,T)+1) for b in range(min(B,T-a)+1) if 0<=T-a-b<=C]
    best=0
    for s in states:
        d={s:0};q=deque([s])
        while q:
            u=q.popleft()
            for x in range(3):
                for y in range(3):
                    if x!=y:
                        m=min(u[x],cap[y]-u[y])
                        if m>0:
                            v=list(u);v[x]-=m;v[y]+=m;v=tuple(v)
                            if v not in d:d[v]=d[u]+1;q.append(v)
        best=max(best,max(d.values()))
    return best
A0,A1=int(sys.argv[1]),int(sys.argv[2])
for A in range(A0,A1+1):
    for B in range(1,A+1):
        for C in range(1,B+1):
            for T in range(A+B+C+1):
                print(A,B,C,T,D_all(A,B,C,T))
