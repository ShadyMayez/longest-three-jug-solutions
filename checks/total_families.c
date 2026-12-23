// boundary diameter for one (A,B,C,T): families for the lower bound, and random large systems for the upper bound (T>A, 2T<=S)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int ecc(int A,int B,int C,int T,int all){int n=A+1,cap[3]={A,B,C};int*d=malloc(n*n*sizeof(int)),*q=malloc(16*(A+B+C)*sizeof(int)),*st=malloc(8*(A+B+C)*sizeof(int)),k=0,best=0;memset(d,255,n*n*sizeof(int));
 for(int b=0;b<=B;b++)for(int c=0;c<=C;c++){int a=T-b-c;if(a<0||a>A)continue;if(a==0||a==A||b==0||b==B||c==0||c==C||(all&&rand()%all==0&&k<6*(A+B+C)))st[k++]=b*n+c;}
 for(int z=0;z<k;z++){int h=0,t=0;q[t++]=st[z];d[st[z]]=0;int last=0;while(h<t){int s=q[h++];int x[3]={T-s/n-s%n,s/n,s%n};last=d[s];for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j&&x[i]&&x[j]<cap[j]){int m=x[i]<cap[j]-x[j]?x[i]:cap[j]-x[j];int y[3]={x[0],x[1],x[2]};y[i]-=m;y[j]+=m;int u=y[1]*n+y[2];if(d[u]<0){d[u]=d[s]+1;q[t++]=u;}}}if(last>best)best=last;while(t)d[q[--t]]=-1;}
 free(d);free(q);free(st);return best;}
int main(){int bad=0;
#pragma omp parallel for schedule(dynamic,1) reduction(+:bad)
 for(int T=160;T>=8;T--){int m=T/2,A,B,C;if(T%2==0){A=2*m-1;B=m+1;C=m;}else{A=2*m;B=m+2;C=m+1;}int d=ecc(A,B,C,T,0);if(d!=2*m-2){bad++;printf("family T=%d (%d,%d,%d): %d want %d\n",T,A,B,C,d,2*m-2);}}
 printf("families T=8..160 bad %d\n",bad);int b2=0,cn=0;
#pragma omp parallel for schedule(dynamic,1) reduction(+:b2,cn)
 for(int r=0;r<3000;r++){unsigned s=r*7919+13;int T=20+rand_r(&s)%130,A,B,C;do{A=T-1-(rand_r(&s)%3?rand_r(&s)%4:rand_r(&s)%(T/3));C=rand_r(&s)%2?T/2+rand_r(&s)%5-2:1+rand_r(&s)%A;int x=2*T-A-C+(rand_r(&s)%3?rand_r(&s)%5:rand_r(&s)%T);B=x;}while(B<C||B>A||C<1);cn++;int d=ecc(A,B,C,T,0);if(d>2*(T/2)-2){b2++;printf("VIOLATION (%d,%d,%d;%d) %d\n",A,B,C,T,d);}}
 printf("random systems %d violations %d\n",cn,b2);}
