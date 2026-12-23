// per (A,B,C,T), T<=S/2: boundary diameter D. Print CSV A,B,C,T,D
#include <stdio.h>
#include <stdlib.h>
#define M 400
int main(int argc,char**argv){int N=atoi(argv[1]);
 #pragma omp parallel for schedule(dynamic)
 for(int A=N;A>=1;A--){char*buf=malloc(40000000);size_t L=0;int*idx=malloc(sizeof(int)*(A+1)*(A+1));int sa[M],sb[M],sc[M],nx[M][6];short dist[M],qu[M];
  for(int B=1;B<=A;B++)for(int C=1;C<=B;C++)for(int T=1;2*T<=A+B+C;T++){int n=0,cap[3]={A,B,C};
   for(int b=0;b<=B;b++)for(int c=0;c<=C;c++){int a=T-b-c;idx[b*(A+1)+c]=-1;if(a<0||a>A)continue;if(a==0||a==A||b==0||b==B||c==0||c==C){idx[b*(A+1)+c]=n;sa[n]=a;sb[n]=b;sc[n]=c;n++;}}
   for(int i=0;i<n;i++){int x[3]={sa[i],sb[i],sc[i]},m=0;for(int p=0;p<3;p++)for(int q=0;q<3;q++)if(p!=q){int d=x[p]<cap[q]-x[q]?x[p]:cap[q]-x[q];int y[3]={x[0],x[1],x[2]};y[p]-=d;y[q]+=d;nx[i][m++]=idx[y[1]*(A+1)+y[2]];}}
   int best=0;for(int s=0;s<n;s++){for(int i=0;i<n;i++)dist[i]=-1;int h=0,t=0;qu[t++]=s;dist[s]=0;while(h<t){int u=qu[h++];for(int m=0;m<6;m++){int v=nx[u][m];if(dist[v]<0){dist[v]=dist[u]+1;qu[t++]=v;}}}int e=dist[qu[t-1]];if(e>best)best=e;}
   L+=sprintf(buf+L,"%d,%d,%d,%d,%d,%d\n",A,B,C,T,n,best);}
  #pragma omp critical
  fwrite(buf,1,L,stdout);free(buf);free(idx);}
}
