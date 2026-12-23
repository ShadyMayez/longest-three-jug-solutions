import re
src=open('p2.py').read();exec(src[src.index('def pr('):src.index('# 2 (eq')])
r=[];n=0
for A in range(3,16):
  for B in range(1,A):
    for C in range(1,B):
      for T in range(A+1,B+C):
        if 2*T>A+B+C:continue
        al,be=T-A,T-B;cap=(A,B,C)
        for b in range(C+1,min(B,C+al)):
            s=(T-b,b,0);w=[s]
            for i in(0,1,2,0,1):s=chord(s,cap,i);w.append(s)
            n+=1
            if w[5]!=(be-al+b,B+al-b,0):r.append((cap,T,b,al,be,w,(be-al+b,B+al-b,0)))
print(n,len(r));[print(x) for x in r[:4]]
print("a-value A-B+b vs actual:",sum(x[5][5][0]!=x[0][0]-x[0][1]+x[2] for x in r))
