// brute force from the definition of a pour. usage: bf mode D Tlo Thi (T in units 1/D)
// capacities are multiples of D. all starting states incl. interior.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#define MN(a,b) ((a)<(b)?(a):(b))
typedef struct{int d,s[3],t[3];}R;
// returns max dist for caps c[3], total T
static R solve(const int*c,int T){
  R r;r.d=0;memset(r.s,0,sizeof r.s);memset(r.t,0,sizeof r.t);
  int A=MN(c[0],T),B=MN(c[1],T);
  int W=B+1; int n=(A+1)*W; 
  int*id=malloc(n*sizeof(int)); int cnt=0,nb=0;
  int*sa=malloc(n*sizeof(int)),*sb=malloc(n*sizeof(int));
  // boundary states (a jug empty or at capacity) first
  for(int pass=0;pass<2;pass++)for(int a=0;a<=A;a++)for(int b=0;b<=B;b++){int k=T-a-b;if(!pass)id[a*W+b]=-1;if(k<0||k>c[2])continue;
    int bd=(a==0||b==0||k==0||a==c[0]||b==c[1]||k==c[2]); if(bd==(pass==0)){id[a*W+b]=cnt;sa[cnt]=a;sb[cnt]=b;cnt++;} if(pass==0)nb=cnt;}
  int*nx=malloc(cnt*6*sizeof(int));
  for(int i=0;i<cnt;i++){int s[3]={sa[i],sb[i],T-sa[i]-sb[i]};int m=0;for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(x!=y){int q=MN(s[x],c[y]-s[y]);int u[3]={s[0],s[1],s[2]};u[x]-=q;u[y]+=q;nx[i*6+m++]=id[u[0]*W+u[1]];}}
  short*D=malloc((size_t)nb*nb*sizeof(short));int*Q=malloc(nb*sizeof(int));
  for(int i=0;i<nb;i++){short*d=D+(size_t)i*nb;for(int j=0;j<nb;j++)d[j]=-1;int h=0,t=0;Q[t++]=i;d[i]=0;while(h<t){int u=Q[h++];for(int m=0;m<6;m++){int v=nx[u*6+m];if(v>=nb)abort();if(d[v]<0){d[v]=d[u]+1;Q[t++]=v;}}}
    for(int j=0;j<nb;j++)if(d[j]>r.d){r.d=d[j];r.s[0]=sa[i];r.s[1]=sb[i];r.s[2]=T-sa[i]-sb[i];r.t[0]=sa[j];r.t[1]=sb[j];r.t[2]=T-sa[j]-sb[j];}}
  for(int i=nb;i<cnt;i++)for(int j=0;j<nb;j++){int b=1<<29;for(int m=0;m<6;m++){int v=nx[i*6+m];if(v==i)continue;if(v>=nb)abort();int e=D[(size_t)v*nb+j];if(e>=0&&e+1<b)b=e+1;}
    if(b<(1<<29)&&b>r.d){r.d=b;r.s[0]=sa[i];r.s[1]=sb[i];r.s[2]=T-sa[i]-sb[i];r.t[0]=sa[j];r.t[1]=sb[j];r.t[2]=T-sa[j]-sb[j];}}
  free(id);free(sa);free(sb);free(nx);free(D);free(Q);return r;}
int main(int c,char**v){int mode=atoi(v[1]),D=atoi(v[2]),lo=atoi(v[3]),hi=atoi(v[4]);
 // mode 0: A*D<T only ; mode 1: all with A capped: if A*D>=T use A=ceil(T/D) as representative (A large)
 for(int T=lo;T<=hi;T++){int cT=(T+D-1)/D; int n=0; int (*L)[3]=malloc(sizeof(int[3])*(size_t)(cT+1)*(cT+1)*(cT+1)+1);
  for(int A=1;A<=cT;A++)for(int B=1;B<=A;B++)for(int C=1;C<=B;C++){int big=(A*D>=T); if(mode==0&&big)continue; if(!big&&2*T>(A+B+C)*D)continue; L[n][0]=A*D;L[n][1]=B*D;L[n][2]=C*D;n++;}
  // when big, 2T<=S can be met by enlarging A, which does not change the graph
  int best=-1;R br;int bc[3]={0,0,0};int bestb=-1,bbc[3]={0,0,0};
  #pragma omp parallel for schedule(dynamic,1) num_threads(8)
  for(int i=0;i<n;i++){R r=solve(L[i],T);
   #pragma omp critical
   {int big=L[i][0]>=T; if(!big&&r.d>best){best=r.d;br=r;memcpy(bc,L[i],sizeof bc);} if(big&&r.d>bestb){bestb=r.d;memcpy(bbc,L[i],sizeof bbc);} }}
  int fl=2*(T/2)-2, rb=2*cT+1; int mx=best>bestb?best:bestb;
  printf("T=%d/%d n=%d  A<T: max %d (caps %d %d %d; %d,%d,%d->%d,%d,%d)  A>=T: max %d (caps %d %d %d)",T,D,n,best,bc[0],bc[1],bc[2],br.s[0],br.s[1],br.s[2],br.t[0],br.t[1],br.t[2],bestb,bbc[0],bbc[1],bbc[2]);
  if(D==1)printf(" | formula(a) %d%s cor %d%s",fl,best==fl?"":(best<0?" none":" DIFF"),2*((T+1)/2),mode==1?(mx==2*((T+1)/2)?"":" CORDIFF"):"");
  printf(" | real bound %d%s%s\n",rb,mx>rb?" VIOLATION":"",mx==rb?" tight":"");fflush(stdout);free(L);}
}
