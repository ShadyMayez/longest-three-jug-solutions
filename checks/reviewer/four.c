
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int id[13][13][13];static int st[4000][4];static short nb[4000][12];static int nn[4000];static unsigned char d[4000];static int q[4000];
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);for(int A=lo;A<=hi;A++){int best=0,w[5]={0};
 for(int B=1;B<=A;B++)for(int C=1;C<=B;C++)for(int E=1;E<=C;E++){int cap[4]={A,B,C,E};int S=A+B+C+E;for(int T=1;2*T<=S;T++){int n=0;
  for(int a=0;a<=A&&a<=T;a++)for(int b=0;b<=B&&a+b<=T;b++)for(int e=0;e<=C&&a+b+e<=T;e++){int f=T-a-b-e;if(f>E){continue;}id[a][b][e]=n;st[n][0]=a;st[n][1]=b;st[n][2]=e;st[n][3]=f;n++;}
  for(int i=0;i<n;i++){nn[i]=0;for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(x!=y){int m=st[i][x]<cap[y]-st[i][y]?st[i][x]:cap[y]-st[i][y];if(m>0){int t[4];memcpy(t,st[i],16);t[x]-=m;t[y]+=m;nb[i][nn[i]++]=id[t[0]][t[1]][t[2]];}}}
  for(int i=0;i<n;i++){memset(d,255,n);d[i]=0;int h=0,t=0;q[t++]=i;while(h<t){int u=q[h++];for(int j=0;j<nn[u];j++){int z=nb[u][j];if(d[z]==255){d[z]=d[u]+1;q[t++]=z;}}}
   int m=d[q[t-1]];if(m>best){best=m;w[0]=B;w[1]=C;w[2]=E;w[3]=T;}}}}
 printf("A=%d four-jug max %d at %d %d %d %d T=%d\n",A,best,A,w[0],w[1],w[2],w[3]);fflush(stdout);}}
