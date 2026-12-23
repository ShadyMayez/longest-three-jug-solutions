# Note: FAIL lines about parity for equal residue classes are expected; the paper does not claim evenness there.
import sys
from math import ceil,floor
N,lo,hi=map(int,sys.argv[1:4])
cn={};ex=[]
def C_(n,ok,i):
    cn.setdefault(n,[0,0]);cn[n][0]+=1
    if not ok:
        cn[n][1]+=1
        if cn[n][1]<=4:print("FAIL",n,i)
def step(s,cap,i):
    j,k=[x for x in range(3) if x!=i]
    for x,y in((j,k),(k,j)):
        m=min(s[x],cap[y]-s[y])
        if m>0:v=list(s);v[x]-=m;v[y]+=m;return tuple(v)
def ext(s,cap,T):return [i for i in range(3) if s[i]==0 or (s[i]==cap[i] and s[i]!=T)]
mx={}
for Ai in range(lo,hi+1):
  for Bi in range(1,Ai+1):
    for Ci in range(1,Bi+1):
      cap=(Ai*N,Bi*N,Ci*N)
      for T in range(1,N*(Ai+Bi+Ci)//2+1):
        if not(T<=cap[0] or T<cap[1]+cap[2]):continue
        seen=set()
        for a in range(min(cap[0],T)+1):
          for b in range(min(cap[1],T-a)+1):
            s=(a,b,T-a-b)
            if s[2]>cap[2] or s in seen:continue
            e=ext(s,cap,T)
            if len(e)!=1:continue
            i=(e[0]+1)%3;cyc=[s];cur=s;path=False;letters=[]
            while True:
                cur=step(cur,cap,i);letters.append(i)
                e2=ext(cur,cap,T)
                if len(e2)>1:path=True;break
                if cur==s:break
                cyc.append(cur);i=3-i-e2[0]
            if path:continue
            seen.update(cyc)
            o=[s[x]%N for x in range(3) if x!=e[0]]
            reg='T<=A' if T<=cap[0] else 'mid'
            C_(reg+(' u!=v' if o[0]!=o[1] else ' u=v')+' cycle even',len(cyc)%2==0,(cap,T,s,len(cyc)))
            if Ai==Bi and reg=='mid':C_('A=B cycle has a c-chord',2 in letters,(cap,T,s))
            if reg=='T<=A':
                a0=[j for j,u in enumerate(cyc) if u[0]==0]
                # orientation: between consecutive a=0 states leaves by b(1) enters by c(2) or reversed
                for q in range(len(a0)):
                    x=a0[q];y=a0[(q+1)%len(a0)]
                    lv=letters[x];en=letters[(y-1)%len(cyc)]
                    C_('orientation b..c or c..b',{lv,en}=={1,2},(cap,T,cyc[x],cyc[y],lv,en))
print(N,lo,hi,cn)
