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

int main(int c,char**v){int N=atoi(v[1]),lo=atoi(v[2]),hi=atoi(v[3]);
 for(int A=lo;A<=hi;A++){int m1=0,m2=0,mb=0,mb1=0,mi=0,mBC=0,mTint=0;long cases=0;int w[4]={0};
  for(int B=1;B<=A;B++)for(int C=1;C<=B;C++){int S=N*(A+B+C);for(int T=0;T<=S;T++){ if(T>N*A && 2*T>S+N) continue; int di;int d=D(N*A,N*B,N*C,T,&di);cases++;
    if(d>210){puts("overflow");exit(1);}
    if(di>mi)mi=di;
    if(T<=N*A){if(d>m1)m1=d;if(T%N==0&&d>mTint)mTint=d;}
    else if(T<N*(B+C)){ if(A==B){if(d>mb)mb=d;if(C==1&&d>mb1)mb1=d;} else {if(d>m2){m2=d;w[0]=B;w[1]=C;w[2]=T;} if(B==C&&d>mBC)mBC=d;}}
    if(A>=5&&3*(d+1)>8*A)printf("THM3 FAIL N=%d %d %d %d T=%d/%d d=%d\n",N,A,B,C,T,N,d);
  }}
  printf("N=%d A=%d floor(8A/3-1)=%d | T<=A max %d (2A+1=%d; T integer max %d) | mid A>B max %d at B=%d C=%d T=%d/%d (B=C max %d) | A=B max %d, C=1 max %d (2A+2=%d) | interior-start max %d cases %ld\n",N,A,(8*A-3)/3,m1,2*A+1,mTint,m2,w[0],w[1],w[2],N,mBC,mb,mb1,2*A+2,mi,cases);fflush(stdout);}
}
