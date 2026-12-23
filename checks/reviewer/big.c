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

int main(int c,char**v){for(int q=1;q<c;q++){int A=atoi(v[q]),k=A/3,mx=0,w[3]={0},mt=0;long n=0;int F1=2*((A+1)/2),F2=2*((2*A-4)/3),F=F1>F2?F1:F2;int di;
 for(int B=A-4;B<=A;B++)for(int C=2*k-4;C<=2*k+4&&C<=B;C++){int S=A+B+C;for(int T=2*C-6>A?2*C-6:A+1;2*T<=S&&T<B+C;T++){if(T<S/2-8&&T>2*C+8)continue;int d=D(A,B,C,T,&di);n++;if(d>mx){mx=d;w[0]=B;w[1]=C;w[2]=T;}}}
 for(int B=A-2;B<=A;B++)for(int C=1;C<=3;C++)for(int T=A-4;T<=A;T++){int d=D(A,B,C,T,&di);n++;if(d>mt)mt=d;int e=(C==2&&B>=T&&T%2)?d==T+1:d<=T;if(!e)printf("THM2 FAIL %d %d %d %d %d\n",A,B,C,T,d);}
 printf("A=%d mid max %d at B=%d C=%d T=%d, T<=A max %d, formula %d %s cases %ld\n",A,mx,w[0],w[1],w[2],mt,F,(mx>mt?mx:mt)==F?"ok":"MISMATCH",n);fflush(stdout);}}
