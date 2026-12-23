# non-chord pours from corners; A>B=C integer distances; C=1 A=B real sizes; T<=A real distance split by class
exec(open('p2.py').read().split('# 1 comparison')[0]); 
src=open('p2.py').read();exec(src[src.index('def pr('):src.index('# 2 (eq')]);exec(src[src.index('def ext('):src.index('for N,hi in')])
from math import ceil
for N,hi in((1,9),(3,5),(5,4)):
  for A in range(1,hi+1):
    for B in range(1,A+1):
      for C in range(1,B+1):
        cap=(A*N,B*N,C*N);S=sum(cap)
        for T in range(1,S//2+1):
          st=[(a,b,T-a-b) for a in range(min(cap[0],T)+1) for b in range(min(cap[1],T-a)+1) if T-a-b<=cap[2]]
          for s in st:
            e=ext(s,cap,T)
            for i,v in mv(s,cap):
                if i in e:chk("pour with extreme third jug ends in corner",len(ext(v,cap,T))>=2,(cap,T,s,v))
          if A==B and C==1 and cap[0]<T<cap[1]+cap[2]:
            for k,P,L in comps(cap,T):
                n=len(P);chk("C=1: cycle<=4A+4, path<=4A+2",n<=(4*A+4 if k=='cyc' else 4*A+2),(cap,T,k,n))
          if A>B==C and cap[0]<T<cap[1]+cap[2] and A>=3 and N==1:
            k=A//3;lim=max(4*k-[5,4,3][A%3],3)
            chk("B=C bound",max(max(bfs(s,cap).values()) for s in st)<=lim,(cap,T))
print(cn)
