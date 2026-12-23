# reuse struct.run (own code) near the extremal families, larger A
import sys
sys.argv=['x','1','1','0']+sys.argv[1:]
exec(open('struct.py').read())
lo,hi=int(sys.argv[4]),int(sys.argv[5])
n=0
for A in range(lo,hi+1):
    k=A//3
    for B in range(A-3,A+1):
        for C in sorted(set([1,2,3]+list(range(2*k-2,2*k+4)))):
            if C>B:continue
            S=A+B+C
            for T in range(max(A+1,2*C-5,1),S//2+1):
                if T<B+C:run(A,B,C,T);n+=1
print("runs",n,"fails",len(bad),cnt)
