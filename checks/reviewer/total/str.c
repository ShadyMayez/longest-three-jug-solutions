// structural test of lem:turn, lem:balance and its induction. chords computed from the definition of a pour.
// usage: st D Amax   : capacities (multiples of D) in every order with C<A,C<B for the reduction; all orders for M
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#define MN(a,b) ((a)<(b)?(a):(b))
typedef struct{int c[3],T,W,H; int*nb; /* 3 per state: other end of i-chord or -1 */ signed char*ty; int*comp; int nc;int*M;int*N;int*F2;char*cyc;char*small;} P;
// ty: -1 not a state, 0 interior,1 regular,2 mixed corner,3 other corner
static int id(P*p,int a,int b){return a*p->W+b;}
static void st(P*p,int i,int*x){x[0]=i/p->W;x[1]=i%p->W;x[2]=p->T-x[0]-x[1];}
static int ex(P*p,int*x,int i){ if(x[i]==0)return 1; if(p->c[i]<p->T&&x[i]==p->c[i])return 2; return 0;}
static long fails=0;
static void bad(const char*m,P*p){
#pragma omp critical
 {if(fails++<20)printf("FAIL %s caps %d %d %d T %d\n",m,p->c[0],p->c[1],p->c[2],p->T);}}
static void build(P*p,int A,int B,int C,int T){p->c[0]=A;p->c[1]=B;p->c[2]=C;p->T=T;int a1=MN(A,T),b1=MN(B,T);p->W=b1+1;p->H=a1+1;int n=p->W*p->H;
 p->nb=malloc(3*n*sizeof(int));p->ty=malloc(n);p->comp=malloc(n*sizeof(int));
 for(int i=0;i<n;i++){int x[3];st(p,i,x);p->comp[i]=-1;p->nb[3*i]=p->nb[3*i+1]=p->nb[3*i+2]=-1;if(x[2]<0||x[2]>C){p->ty[i]=-1;continue;}
  int e[3],k=0,em=0,fu=0;for(int j=0;j<3;j++){e[j]=ex(p,x,j);k+=e[j]!=0;em+=e[j]==1;fu+=e[j]==2;}
  p->ty[i]=k==0?0:k==1?1:(k==2&&em==1&&fu==1)?2:3;
  if(p->ty[i]==1||p->ty[i]==2)for(int j=0;j<3;j++)if(!e[j]){int u=(j+1)%3,v=(j+2)%3;int cnt=0,res=-1;for(int d=0;d<2;d++){int s=d?u:v,t=d?v:u;int q=MN(x[s],p->c[t]-x[t]);if(q>0){int y[3]={x[0],x[1],x[2]};y[s]-=q;y[t]+=q;res=id(p,y[0],y[1]);cnt++;}}
    if(cnt!=1){bad("chord count",p);continue;} p->nb[3*i+j]=res;}}
 // symmetry of chords
 for(int i=0;i<n;i++)for(int j=0;j<3;j++){int o=p->nb[3*i+j];if(o>=0&&p->nb[3*o+j]!=i)bad("chord not symmetric",p);}
 p->M=malloc(n*sizeof(int));p->N=malloc(n*sizeof(int));p->F2=malloc(n*sizeof(int));p->cyc=malloc(n);p->small=malloc(n);p->nc=0;
 for(int pass=0;pass<2;pass++)for(int i=0;i<n;i++)if(p->comp[i]<0&&p->ty[i]==(pass?1:2)){int c=p->nc++;int M=0,N=0,F=0;int cur=i,last=-1;int h=0,first=-1,sgn=0;
   // walk
   while(1){p->comp[cur]=c;N++;int x[3];st(p,cur,x);int j;for(j=0;j<3;j++)if(p->nb[3*cur+j]>=0&&j!=last)break; // leaving chord
     if(cur==i&&first<0)first=j;
     if(p->ty[cur]==1){int e=0;for(int k=0;k<3;k++)if(ex(p,x,k))e=ex(p,x,k)==1?1:-1;M+=e;if(e<0)F+=2; if(last>=0&&j<3){int turn=((j-last+3)%3==1)?1:-1;if(!sgn)sgn=turn*e;else if(sgn!=turn*e)bad("lem:turn",p);} }
     else F+=1;
     if(j==3)break; int nx=p->nb[3*cur+j];last=j;cur=nx; if(cur==i){ // cycle closed: check rule at i
        int y[3];st(p,i,y);int e=0;for(int k=0;k<3;k++)if(ex(p,y,k))e=ex(p,y,k)==1?1:-1;int turn=((first-last+3)%3==1)?1:-1; if(first==last)bad("cycle closing",p); if(sgn!=turn*e)bad("lem:turn cyc",p);break;}}
   p->M[c]=M;p->N[c]=N;p->F2[c]=F;p->cyc[c]=pass;p->small[c]=0; if(N>100000)abort();
   if(abs(M)>(pass?6:4))bad("lem:balance",p); if(pass&&M%3)bad("M mod 3",p); if(N!=F+M)bad("N=2f+M",p);
   (void)h;}
}
static void fre(P*p){free(p->nb);free(p->ty);free(p->comp);free(p->M);free(p->N);free(p->F2);free(p->cyc);free(p->small);}
static int listed(P*p,int*x){ // is state on the list (i),(ii),(iii), by contents
 int C=p->c[2],T=p->T;int z=(x[0]==0)+(x[1]==0)+(x[2]==0);
 int mx=x[0]>x[1]?x[0]:x[1];if(x[2]>mx)mx=x[2];
 if(z==1&&mx<=C)return 1; // contents 0,x,y with x,y<=C : small cycle or (ii)
 int y[3]={p->c[0]-x[0],p->c[1]-x[1],C-x[2]};z=(y[0]==0)+(y[1]==0)+(y[2]==0);mx=y[0]>y[1]?y[0]:y[1];if(y[2]>mx)mx=y[2];
 if(p->c[0]<T&&p->c[1]<T&&C<T&&z==1&&mx<=C)return 2;return 0;}
static int Phi(P*p,P*q,int i){int x[3];st(p,i,x);int C=p->c[2];if(x[0]==0)return id(q,0,x[1]-C);if(x[1]==0)return id(q,x[0]-C,0);if(p->c[0]<p->T&&x[0]==p->c[0])return id(q,x[0]-C,x[1]);if(p->c[1]<p->T&&x[1]==p->c[1])return id(q,x[0],x[1]-C);return -1;}
static int run(P*p,int i,int j,char*U,int*seq,int*q){ // leave i by chord j until in U
 int cur=i,last=j,r=0;while(1){cur=p->nb[3*cur+last];if(U[cur]){*q=cur;return r;}seq[r++]=cur;int k;for(k=0;k<3;k++)if(p->nb[3*cur+k]>=0&&k!=last)break;if(k==3||r>100000){bad("run end",p);*q=-1;return r;}if(k==2){bad("c-chord in run",p);}last=k;}}
static long red=0,runs=0,empt=0,sys=0;
static void reduce(P*p){int C=p->c[2],T=p->T;if(!(C<p->c[0]&&C<p->c[1]&&T>C))return;P q;build(&q,p->c[0]-C,p->c[1]-C,C,T-C);
 #pragma omp atomic
 red++;
 int n=p->W*p->H,m=q.W*q.H;char*U=calloc(n,1),*V=calloc(m,1);int*lk=malloc((p->nc+1)*sizeof(int));for(int i=0;i<p->nc;i++)lk[i]=-1;
 // listed components: consistent?
 for(int i=0;i<n;i++)if(p->comp[i]>=0){int x[3];st(p,i,x);int l=listed(p,x);if(lk[p->comp[i]]<0)lk[p->comp[i]]=l;else if(lk[p->comp[i]]!=l)bad("list not a union of components",p);}
 for(int c=0;c<p->nc;c++)if(lk[c]){int s=lk[c]==1?1:-1,ref=lk[c]==1?T:p->c[0]+p->c[1]+C-T;int M=s*p->M[c];if(p->cyc[c]){if(M!=6&&M!=3)bad("(i)",p);}else if(!((ref<2*C&&M==4&&p->N[c]==6)||(ref==2*C&&M==1&&p->N[c]==3)))bad("(ii)/(iii)",p);}
 for(int i=0;i<n;i++)if(p->comp[i]>=0&&!lk[p->comp[i]]){int x[3];st(p,i,x);if(ex(p,x,0)||ex(p,x,1))U[i]=1;
    if(x[0]==0&&!(x[1]>C))bad("b>C",p);if(x[1]==0&&!(x[0]>C))bad("a>C",p);if(ex(p,x,0)==2&&!(p->c[1]-x[1]>C))bad("B-b>C",p);if(ex(p,x,1)==2&&!(p->c[0]-x[0]>C))bad("A-a>C",p);}
 for(int i=0;i<m;i++)if(q.comp[i]>=0){int x[3];st(&q,i,x);if(ex(&q,x,0)||ex(&q,x,1))V[i]=1;}
 char*hit=calloc(m,1);int*cm=malloc((p->nc+1)*sizeof(int)),*cb=malloc((q.nc+1)*sizeof(int));for(int i=0;i<p->nc;i++)cm[i]=-1;for(int i=0;i<q.nc;i++)cb[i]=-1;
 int*s1=malloc(4*(n+10)*sizeof(int)),*s2=malloc(4*(n+10)*sizeof(int));
 for(int i=0;i<n;i++)if(U[i]){int f=Phi(p,&q,i);int x[3],y[3];st(p,i,x);if(f<0||f>=m||q.ty[f]<0){bad("Phi range",p);continue;}st(&q,f,y);if(hit[f])bad("Phi inj",p);hit[f]=1;if(!V[f])bad("Phi into U'",p);if(p->ty[i]!=q.ty[f])bad("type",p);for(int j=0;j<3;j++)if(ex(p,x,j)!=ex(&q,y,j))bad("extreme",p);
   int a=p->comp[i],b=q.comp[f];if(cm[a]<0)cm[a]=b;else if(cm[a]!=b)bad("comp map",p);if(cb[b]<0)cb[b]=a;else if(cb[b]!=a)bad("comp map inv",p);
   for(int j=0;j<3;j++){int o=p->nb[3*i+j],o2=q.nb[3*f+j];if((o>=0)!=(o2>=0)){bad("chord exists",p);continue;}if(o<0)continue;
     if(j==2){if(!U[o]||Phi(p,&q,o)!=o2)bad("c-chord",p);}
     else{int e1,e2;int r=run(p,i,j,U,s1,&e1),r2=run(&q,f,j,V,s2,&e2);
      #pragma omp atomic
      runs++;
      if(r2==0){
      #pragma omp atomic
      empt++;
      }
      if(r!=r2+2)bad("r=r'+2",p);if(e1<0||e2<0||Phi(p,&q,e1)!=e2)bad("q'=Phi(q)",p);
       int z[3],w[3];st(p,s1[0],z);st(p,s1[1],w);if(!((z[2]==0&&w[2]==C)||(z[2]==C&&w[2]==0)))bad("s1,s2",p);
       for(int l=0;l<r2;l++){st(p,s1[l+2],z);st(&q,s2[l],w);if(z[2]!=w[2]||(z[2]!=0&&z[2]!=C))bad("s_{l+2}",p);}}}}
 for(int i=0;i<m;i++)if(V[i]&&!hit[i])bad("Phi onto",p);
 for(int c=0;c<p->nc;c++)if(!lk[c]){if(cm[c]<0)bad("no U state",p);else{if(p->M[c]!=q.M[cm[c]])bad("M(K)=M(K')",p);if(p->cyc[c]!=q.cyc[cm[c]])bad("cyc type",p);}}
 for(int c=0;c<q.nc;c++)if(cb[c]<0)bad("new comp not hit",p);
 free(U);free(V);free(lk);free(hit);free(cm);free(cb);free(s1);free(s2);fre(&q);}
int main_old(int c,char**v){int D=atoi(v[1]),X=atoi(v[2]);
 #pragma omp parallel for schedule(dynamic,1) collapse(2) num_threads(8)
 for(int A=X;A>=1;A--)for(int B=X;B>=1;B--)for(int C=1;C<=X;C++)for(int T=1;2*T<=(A+B+C)*D;T++){P p;build(&p,A*D,B*D,C*D,T);
 #pragma omp atomic
 sys++;
 reduce(&p);fre(&p);}
 printf("D=%d caps<=%d (all orders) systems %ld reductions %ld runs %ld empty new runs %ld FAILS %ld\n",D,X,sys,red,runs,empt,fails);}
int main(int c,char**v){int D=atoi(v[1]),X=atoi(v[2]),R=atoi(v[3]);
 #pragma omp parallel for schedule(dynamic,1) num_threads(8)
 for(int k=0;k<R;k++){unsigned s=k*2654435761u+D*77u+X;int A,B,C,T;do{A=1+rand_r(&s)%X;B=rand_r(&s)%3?A-3+rand_r(&s)%7:1+rand_r(&s)%X;C=rand_r(&s)%2?1+rand_r(&s)%X:MN(A,B)*2/3-3+rand_r(&s)%7;}while(B<1||C<1);
  int S=(A+B+C)*D;int H=S/2;switch(rand_r(&s)%5){case 0:T=H-rand_r(&s)%(D+2);break;case 1:T=2*C*D-1+rand_r(&s)%3;break;case 2:T=S-2*C*D-1+rand_r(&s)%3;break;default:T=1+rand_r(&s)%H;}
  if(T<1||T>H)T=H;P p;build(&p,A*D,B*D,C*D,T);
  #pragma omp atomic
  sys++;
  reduce(&p);fre(&p);}
 printf("random D=%d caps<=%d systems %ld reductions %ld runs %ld empty %ld FAILS %ld\n",D,X,sys,red,runs,empt,fails);}
