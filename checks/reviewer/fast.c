// ground truth via pour rule. args: Alo Ahi mode ; prints A B C T D (scale N=1), all T
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8;
static int id[1200][1200]; static u8 dist[4000][4000]; static int nb[4000][6],nn[4000]; static int qa[4000],qb[4000];
int pours(const int*cap,const int*s,int out[6][3]){int k=0;for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(x!=y){int m=s[x]<cap[y]-s[y]?s[x]:cap[y]-s[y];if(m>0){memcpy(out[k],s,12);out[k][x]-=m;out[k][y]+=m;k++;}}return k;}
int D(int A,int B,int C,int T,int*Dint){int cap[3]={A,B,C};int n=0;
 for(int a=0;a<=A&&a<=T;a++)for(int b=0;b<=B&&a+b<=T;b++){int c=T-a-b;if(c>C){continue;}if(a==0||a==A||b==0||b==B||c==0||c==C){id[a][b]=n;qa[n]=a;qb[n]=b;n++;}else id[a][b]=-1;}
 int o[6][3];
 for(int i=0;i<n;i++){int s[3]={qa[i],qb[i],T-qa[i]-qb[i]};nn[i]=pours(cap,s,o);for(int j=0;j<nn[i];j++){int t=id[o[j][0]][o[j][1]];if(t<0){puts("nonboundary!");exit(1);}nb[i][j]=t;}}
 int best=0;static int q[4000];
 for(int i=0;i<n;i++){memset(dist[i],250,n);dist[i][i]=0;int h=0,t=0;q[t++]=i;while(h<t){int u=q[h++];if(dist[i][u]>best)best=dist[i][u];for(int j=0;j<nn[u];j++){int v=nb[u][j];if(dist[i][v]==250){dist[i][v]=dist[i][u]+1;q[t++]=v;}}}}
 int bi=0;
 for(int a=1;a<A&&a<T;a++)for(int b=1;b<B&&a+b<T;b++){int c=T-a-b;if(c>=C||c<=0)continue;int s[3]={a,b,c};int k=pours(cap,s,o);u8 r[4000];u8*d0=dist[id[o[0][0]][o[0][1]]];memcpy(r,d0,n);
   for(int j=1;j<k;j++){u8*d=dist[id[o[j][0]][o[j][1]]];for(int v=0;v<n;v++)r[v]=r[v]<d[v]?r[v]:d[v];}
   int m=0;for(int v=0;v<n;v++){u8 w=r[v]==250?0:r[v]+1;m=m>w?m:w;}
   if(m>bi)bi=m;}
 *Dint=bi;return best>bi?best:bi;}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]),pr=atoi(v[3]);
 for(int A=lo;A<=hi;A++){int DA=0,DA_mid=0,DeqAB=0;long cases=0,fail2=0,sym=0,failE=0;static int ds[4000];
  for(int B=1;B<=A;B++)for(int C=1;C<=B;C++){int S=A+B+C;for(int T=0;T<=S;T++){int di;int d=D(A,B,C,T,&di);ds[T]=d;cases++;if(pr)printf("%d %d %d %d %d\n",A,B,C,T,d);
     if(d>DA)DA=d;
     if(T<=A){int ex=(C==2&&B>=T&&T>=3&&T%2==1);if(ex?d!=T+1:d>T){fail2++;printf("THM2 FAIL %d %d %d %d d=%d\n",A,B,C,T,d);}}
     else if(T<B+C){if(d>DA_mid)DA_mid=d;if(A==B&&d>DeqAB)DeqAB=d;}
   }for(int T=0;T<=S;T++)if(ds[T]!=ds[S-T])sym++;}
  int f1=2*((A+1)/2),f2=2*((2*A-4)/3);int F=f1>f2?f1:f2;
  if(!pr||1)fprintf(stderr,"A=%d D=%d formula=%d %s | mid max=%d (f2=%d) A=B mid max=%d %s thm2fail=%ld symfail=%ld cases=%ld\n",A,DA,F,DA==F?"ok":"MISMATCH",DA_mid,f2,DeqAB,DeqAB<=A?"ok":"BAD",fail2,sym,cases);}
}
