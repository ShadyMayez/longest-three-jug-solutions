// large A: all (B,C,T) with B>=A-W, full boundary eccentricity; compare with formula
#include <stdio.h>
#include <stdlib.h>
#define M 1400
int main(int argc,char**argv){int A0=atoi(argv[1]),A1=atoi(argv[2]),W=atoi(argv[3]);int bad=0;
 for(int A=A0;A<=A1;A++){int best=0,w[3]={0};long cnt=0;
 #pragma omp parallel for collapse(2) schedule(dynamic) reduction(+:cnt)
 for(int B=A-W;B<=A;B++)for(int C=A/2;C<=(4*A)/5;C++){int*idx=malloc(sizeof(int)*(A+1)*(A+1));int(*nx)[6]=malloc(sizeof(int[6])*M);int*sa=malloc(4*M),*sb=malloc(4*M),*sc=malloc(4*M);short*dist=malloc(2*M),*qu=malloc(2*M);
  for(int T=(A+B+C)/2;T>=(A+B+C)/2-A/12;T--){int n=0,cap[3]={A,B,C};
   for(int b=0;b<=B;b++)for(int c=0;c<=C;c++){int a=T-b-c;if(a<0||a>A)continue;if(a==0||a==A||b==0||b==B||c==0||c==C){idx[b*(A+1)+c]=n;sa[n]=a;sb[n]=b;sc[n]=c;n++;}}
   for(int i=0;i<n;i++){int x[3]={sa[i],sb[i],sc[i]},m=0;for(int p=0;p<3;p++)for(int q=0;q<3;q++)if(p!=q){int d=x[p]<cap[q]-x[q]?x[p]:cap[q]-x[q];int y[3]={x[0],x[1],x[2]};y[p]-=d;y[q]+=d;nx[i][m++]=idx[y[1]*(A+1)+y[2]];}}
   int e=0;for(int s=0;s<n;s++){for(int i=0;i<n;i++)dist[i]=-1;int h=0,t=0;qu[t++]=s;dist[s]=0;while(h<t){int u=qu[h++];for(int m=0;m<6;m++){int v=nx[u][m];if(dist[v]<0){dist[v]=dist[u]+1;qu[t++]=v;}}}if(dist[qu[t-1]]>e)e=dist[qu[t-1]];}
   cnt++;
   #pragma omp critical
   if(e>best){best=e;w[0]=B;w[1]=C;w[2]=T;}}
  free(idx);free(nx);free(sa);free(sb);free(sc);free(dist);free(qu);}
  int f=2*((2*A-4)/3);printf("A=%d max=%d formula=%d %s at (%d,%d;%d), %ld cases\n",A,best,f,best==f?"OK":"BAD",w[0],w[1],w[2],cnt);fflush(stdout);if(best!=f)bad++;}
 printf("bad=%d\n",bad);}
