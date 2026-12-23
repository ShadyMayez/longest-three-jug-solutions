// max over s,s' reachable of d(s,s') - T, capacities A>=B>=C>=1, 1<=T<=(A+B+C)/2 ; all integer starts
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);
#pragma omp parallel for schedule(dynamic,1)
for(int A=hi;A>=lo;A--){int best=-99,D=0,w[5]={0},viol=0;int n=A+1;int*d=malloc(n*n*sizeof(int)),*q=malloc(n*n*sizeof(int)); // state (b,c)
 for(int B=1;B<=A;B++)for(int C=1;C<=B;C++)for(int T=1;2*T<=A+B+C;T++){int cap[3]={A,B,C};
  for(int b0=0;b0<=B&&b0<=T;b0++)for(int c0=0;c0<=C&&b0+c0<=T;c0++){if(T-b0-c0>A)continue;
   for(int i=0;i<=B*n+C;i++)d[i]=-1;int h=0,t=0;q[t++]=b0*n+c0;d[b0*n+c0]=0;int last=0;
   while(h<t){int s=q[h++];int x[3]={T-s/n-s%n,s/n,s%n};last=d[s];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j&&x[i]&&x[j]<cap[j]){int m=x[i]<cap[j]-x[j]?x[i]:cap[j]-x[j];int y[3]={x[0],x[1],x[2]};y[i]-=m;y[j]+=m;int u=y[1]*n+y[2];if(d[u]<0){d[u]=d[s]+1;q[t++]=u;}}}
   if(last>D)D=last; if(last>T+3)viol++;
   if(last-T>best){best=last-T;w[0]=B;w[1]=C;w[2]=T;w[3]=last;}}}
 int f1=2*((A+1)/2),f2=A>=2?2*((2*A-4)/3):0;
 #pragma omp critical
 {printf("A=%d D=%d formula=%d  max(d-T)=%d at B=%d C=%d T=%d d=%d  starts with d>T+3: %d\n",A,D,f1>f2?f1:f2,best,w[0],w[1],w[2],w[3],viol);fflush(stdout);}
 free(d);free(q);}
}
