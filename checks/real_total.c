// all starts (interior included), contents multiples of 1/N. For each ceil(T): max distance, 2T<=S, split T<=A / T>A. bound 2ceil(T)+1
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**v){int N=atoi(v[1]),lo=atoi(v[2]),hi=atoi(v[3]);int mx[2][400];memset(mx,0,sizeof mx);long fail=0,sys=0;
#pragma omp parallel for schedule(dynamic,1) reduction(+:fail,sys)
for(int A=hi;A>=lo;A--){int n=A*N+1;int*d=malloc(n*n*sizeof(int)),*q=malloc(n*n*sizeof(int));int loc[2][400];memset(loc,0,sizeof loc);
 for(int i=0;i<n*n;i++)d[i]=-1;
 for(int B0=1;B0<=A;B0++)for(int C0=1;C0<=B0;C0++)for(int T=1;2*T<=(A+B0+C0)*N;T++){int B=B0*N,C=C0*N,cap[3]={A*N,B,C};sys++;
  for(int b0=0;b0<=B&&b0<=T;b0++)for(int c0=0;c0<=C&&b0+c0<=T;c0++){if(T-b0-c0>A*N)continue;
   int h=0,t=0;q[t++]=b0*n+c0;d[b0*n+c0]=0;int last=0;
   while(h<t){int s=q[h++];int x[3]={T-s/n-s%n,s/n,s%n};last=d[s];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j&&x[i]&&x[j]<cap[j]){int m=x[i]<cap[j]-x[j]?x[i]:cap[j]-x[j];int y[3]={x[0],x[1],x[2]};y[i]-=m;y[j]+=m;int u=y[1]*n+y[2];if(d[u]<0){d[u]=d[s]+1;q[t++]=u;}}}
   while(t)d[q[--t]]=-1;
   int k=T>A*N,ct=(T+N-1)/N;if(last>loc[k][ct])loc[k][ct]=last;if(last>2*ct+1)fail++;}}
 #pragma omp critical
 for(int k=0;k<2;k++)for(int i=0;i<400;i++)if(loc[k][i]>mx[k][i])mx[k][i]=loc[k][i];
 free(d);free(q);}
printf("N=%d A=%d..%d systems %ld violations of 2ceil(T)+1: %ld\n",N,lo,hi,sys,fail);
for(int i=1;i<=hi+hi/2+1;i++)printf(" ceilT=%d: T<=A %d, T>A %d | bound %d\n",i,mx[0][i],mx[1][i],2*i+1);}
