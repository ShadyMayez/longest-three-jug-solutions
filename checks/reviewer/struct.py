# Structural claims, scaled by N (N=1 integer contents). Chord graph built from definition + pour rule.
import sys
from collections import deque
from fractions import Fraction as F
from math import floor,ceil
N=int(sys.argv[1]);lo=int(sys.argv[2]);hi=int(sys.argv[3])
cnt={}
bad=[]
def chk(name,ok,info):
    cnt[name]=cnt.get(name,0)+1
    if not ok:
        bad.append((name,info))
        if len(bad)<40: print("FAIL",name,info,flush=True)
def pour(s,cap,x,y):
    m=min(s[x],cap[y]-s[y])
    if m<=0:return None
    v=list(s);v[x]-=m;v[y]+=m;return tuple(v)
def run(Ai,Bi,Ci,T):
    cap=(Ai*N,Bi*N,Ci*N);A,B,C=cap;S=A+B+C
    info=(Ai,Bi,Ci,T)
    raised=[cap[i]>T or (cap[i]==T) for i in range(3)]
    def emp(s,i):return s[i]==0
    def ful(s,i):return s[i]==cap[i] 
    states=[]
    for a in range(min(A,T)+1):
        for b in range(min(B,T-a)+1):
            c=T-a-b
            if 0<=c<=C: states.append((a,b,c))
    bd=[s for s in states if any(emp(s,i) or ful(s,i) for i in range(3))]
    ext={s:[i for i in range(3) if emp(s,i) or ful(s,i)] for s in bd}
    adj={}
    for s in bd:
        l=[]
        if len(ext[s])>=3 or (len(ext[s])==2 and s[ext[s][0]]*1 in (0,) and s[ext[s][1]]==0) or (len(ext[s])==2 and all(ful(s,i) for i in ext[s])):
            adj[s]=l;continue
        for i in range(3):
            if i in ext[s]:continue
            j,k=[x for x in range(3) if x!=i]
            v=pour(s,cap,j,k) or None
            w=pour(s,cap,k,j) or None
            chk("chord:exactly one direction",(v is None)!=(w is None),(info,s))
            l.append((i,v or w))
        adj[s]=l
    for s in bd:
        for i,v in adj[s]:
            chk("chord symmetric",(i,s) in adj[v],(info,s,v))
    # components
    comp={};comps=[]
    for s in bd:
        if s in comp:continue
        st=[s];comp[s]=len(comps);mem=[s]
        while st:
            u=st.pop()
            for i,v in adj[u]:
                if v not in comp:comp[v]=len(comps);mem.append(v);st.append(v)
        comps.append(mem)
    kind=[]
    for m in comps:
        d=[len(adj[u]) for u in m]
        if len(m)==1 and d[0]==0:kind.append('iso')
        elif d.count(1)==2:kind.append('path')
        elif d.count(1)==0 and d.count(0)==0:kind.append('cyc')
        else:kind.append('??')
        chk("component type",kind[-1]!='??',info)
        for u in m:
            if len(ext[u])>=2: chk("corner is end/iso",kind[-1] in('path','iso'),(info,u))
    # Lemma 2 / counts
    if T<=A:
        for m,k in zip(comps,kind):
            chk("Lemma2",sum(1 for u in m if u[0]==0)<=2,(info,k,len(m)))
        tt=F(T,N)
        if N==1:
            for m,k in zip(comps,kind):
                av=set(u[0] for u in m if 0<u[0]<T)
                if k!='iso':chk("count 2*avals+2",len(m)<=2*len(av)+2,info)
                if T>=B+C and k!='iso':chk("T>=B+C size",len(m)<=2*(B+C-1),info)
                if C<T<B+C and B<T and k!='iso':chk("size<=2T-2",len(m)<=2*T-2,(info,len(m)))
                if C<T<=B and k=='cyc':chk("cyc misses",len(av)<T-1,info)
                if C<T<=B and k=='path':
                    chk("P avals",all(x%C in(0,T%C) for x in av),info)
                    if len(av)==T-1: chk("P full only C=1/C=2 odd",C==1 or(C==2 and T%2==1),info)
            if C<T<B+C and B<T:chk("two paths",kind.count('path')==2,info)
            if C<T<=B:chk("one path",kind.count('path')==1,info)
            if C==2 and B>=T>=3 and T%2:
                chk("|P|=2T",[len(m) for m,k in zip(comps,kind) if k=='path']==[2*T],info)
            if T<=C: chk("T<=C cycles<=6",all(k in('iso','cyc') and len(m)<=6 for m,k in zip(comps,kind)),info)
        else:
            for m,k in zip(comps,kind):
                if k=='iso':continue
                cl=set(u[0]%N for u in m)|set(u[1]%N for u in m)|set(u[2]%N for u in m)
                non=cl-{0}
                chk("real:multiset class",len(cl)<=3,info)
                chk("real cyc<=4ceilT+2",len(m)<=4*ceil(tt)+2,info)
                if k=='path' and T%N:chk("real path<=4floorT+2",len(m)<=4*floor(tt)+2,(info,len(m)))
                if k=='cyc' and len(non)==1 and T%N: 
                    # u=v class if every state has two equal nonzero residues
                    if all(sorted(x%N for x in u)[1]!=0 for u in m):chk("u=v cyc<=2A+2",len(m)<=2*Ai+2,(info,len(m)))
    elif T<B+C and 2*T<=S:
        p,q,r,d=T-A,T-B,T-C,S-2*T
        chk("pqrd",A==q+r+d and B==p+r+d and C==p+q+d,info)
        cs=dict(c0=(0,r,C),c1=(0,B,q),c2=(q,B,0),c3=(A,p,0),c4=(A,0,p),c5=(r,0,C))
        chk("six corners",len(set(cs.values()))==6 and sorted(cs.values())==sorted(s for s in bd if len(ext[s])>=2),info)
        chk("no iso",'iso' not in kind and kind.count('path')==3,info)
        if N==1:chk("S boundary states",len(bd)==S,(info,len(bd)))
        # small cycles
        small=set()
        for s in bd:
            if len(ext[s])==1:
                e=ext[s][0];o=[s[i] for i in range(3) if i!=e]
                if s[e]==0 and all(T-C<y<C for y in o):small.add(s)
                if ful(s,e) and s[e]==cap[e]:
                    oi=[i for i in range(3) if i!=e]
                    if all((S-T)-C<cap[i]-s[i]<C for i in oi) and s[e]!=0:small.add(s)
        for s in small:
            m=comps[comp[s]];chk("small is cyc 6/3",kind[comp[s]]=='cyc' and len(m) in(3,6) and all(x in small for x in m),(info,s))
        if N==1:chk("small count",len(small)==3*max(0,2*C-T-1)+3*max(0,2*C-(S-T)-1),(info,len(small)))
        E=len(bd)-len(small)
        if N==1:
            chk("(*)",3*E<=4*(A+B)+2,(info,E))
            pl={}
            for nme,c in cs.items():pl[nme]=comps[comp[c]]
            maxZ=max([len(m) for m,k in zip(comps,kind) if k=='cyc' and m[0] not in small] or [0])
            if A>B>C:
                chk("c1,c4 paths>=5",len(pl['c1'])>=5 and len(pl['c4'])>=5,info)
                chk("all paths>=3",min(len(x) for x in pl.values())>=3,info)
                chk("c0/c5 3 iff T=2C",(len(pl['c0'])==3)==(T==2*C) and (len(pl['c5'])==3)==(T==2*C),info)
                chk("c2/c3 3 iff S-T=2C",(len(pl['c2'])==3)==(S-T==2*C) and (len(pl['c3'])==3)==(S-T==2*C),info)
                if T<2*C:chk("c0c5 6",len(pl['c0'])==6 and cs['c5'] in pl['c0'],info)
                if S-T<2*C:chk("c2c3 6",len(pl['c2'])==6 and cs['c3'] in pl['c2'],info)
                paths=[m for m,k in zip(comps,kind) if k=='path']
                for P in paths:
                    o=sum(len(x) for x in paths if x is not P)
                    oth=any(cs[z] in x for z in('c1','c4') for x in paths if x is not P)
                    if oth:chk("o>=8",o>=8,info)
                    else:
                        chk("o>=6",o>=6,info)
                        if o==6:chk("o=6 only T=2C=S-T",T==2*C==S-T,info)
                    chk("|P|<=E-o",len(P)<=E-o,info)
                chk("Z<=E-11",maxZ<=E-11 or maxZ==0,(info,maxZ,E))
                # extremal list
                k=A//3
                if A%3==0 and E>=8*k-2:
                    ok=(A+B==6*k-1 and C in(2*k-1,2*k)) or (A+B==6*k-2 and C==2*k and S==E==8*k-2 and T==S-T==4*k-1)
                    chk("list 3k",ok,(info,E))
                    if A+B==6*k-1 and C==2*k-1:
                        chk("3k: T list",T in(4*k-3,4*k-2,4*k-1) and S==E==8*k-2,(info,E))
                        for P in paths:chk("3k C=2k-1 o>=8",sum(len(x) for x in paths if x is not P)>=8,info)
                if A%3==1:
                    chk("E<=8k+2",E<=8*k+2,info)
                    if E==8*k+2:chk("list 3k+1",B==3*k and C==2*k+1 and T==S-T==4*k+1,info)
                if A%3==2:chk("E<=8k+4",E<=8*k+4,info)
            elif A>B==C:
                chk("3.5 paths",sorted(len(m) for m,k in zip(comps,kind) if k=='path')==[2,4,4],info)
                chk("3.5 Z",maxZ<=E-10 or maxZ==0,info)
        if Ai>Bi and N>1:
            # classes / X
            for m,k in zip(comps,kind):
                if k=='cyc' and m[0] in small: continue
                res=[sorted(x%N for x in u) for u in m]
                # component residues; |X|=2S iff u!=v
                w=res[0]
                uv=None
                for u in m:
                    e=ext[u][0];o=[u[i]%N for i in range(3) if i!=e]
                    if uv is None:uv=set(o)
                    chk("res set const",set(o)==uv or len(ext[u])>1,(info,u))
                two=len(uv)==2
                X=[u for u in bd if set(u[i]%N for i in range(3) if i!=ext[u][0])==uv] if len(ext[m[0]])==1 else None
                if k=='cyc':
                    if two:
                        chk("|X|=2S",len(X)==2*(Ai+Bi+Ci),(info,len(X)))
                        chk("even cycle",len(m)%2==0,info)
                    else:chk("|X|=S",len(X)==Ai+Bi+Ci,(info,len(X)))
                    E2=sum(1 for u in X if u not in small)
                    if two:
                        chk("E2 bound",3*E2<=16*Ai-6,(info,E2));chk("Z<=E2",len(m)<=E2,info)
                        mm=F(2*C-T,N);mp=F(2*C-(S-T),N)
                        ns=len(X)-E2
                        chk("small in X",ns>=6*max(0,floor(mm))+6*max(0,floor(mp)),(info,ns))
                        chk("floor sum",floor(mm)+floor(mp)>=4*Ci-(Ai+Bi+Ci)-1,info)
                        chk("cyc half<=8A/3-1",len(m)/2<=8*Ai/3-1+1e-9,info)
                elif k=='path' and T%N==0:chk("int path<=S",len(m)<=Ai+Bi+Ci,info)
        # A=B runs
        if A==B:
            for m,k in zip(comps,kind):
                cc=sum(1 for u in m for i,v in adj[u] if i==2)//2
                chk("c-chords",cc<=(1 if k=='path' else 2) and (k=='path' or cc>=1),(info,k,cc))
                # runs
                seen=set()
                for s in m:
                    if s in seen:continue
                    st=[s];seen.add(s);rr=[s]
                    while st:
                        u=st.pop()
                        for i,v in adj[u]:
                            if i!=2 and v not in seen:seen.add(v);rr.append(v);st.append(v)
                    chk("run<=2A/C+3",len(rr)*Ci<=2*Ai+3*Ci,(info,len(rr)))
                    if Ci==1 and N>1:chk("C=1 run<=2A+2",len(rr)<=2*Ai+2,info)
                chk("comp<=4A/C+6",len(m)*Ci<=4*Ai+6*Ci,info)
                if Ci==1 and N>1:
                    chk("C=1 sizes",len(m)<=(4*Ai+4 if k=='cyc' else 4*Ai+2),(info,k,len(m)))
                if Ci==2 and N==1:
                    chk("C=2 A=B",(len(m)==2 and cs['c1'] in m) or len(m)<=A+1,(info,len(m)))
for Ai in range(lo,hi+1):
    for Bi in range(1,Ai+1):
        for Ci in range(1,Bi+1):
            for T in range(0,N*(Ai+Bi+Ci)+1):
                if T<=N*Ai or 2*T<=N*(Ai+Bi+Ci): run(Ai,Bi,Ci,T)
print("N",N,"A",lo,hi,"fails",len(bad),{k:v for k,v in cnt.items()})
