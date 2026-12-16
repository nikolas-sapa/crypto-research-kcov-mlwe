#include <stdio.h>
#include <string.h>
typedef unsigned long long u64;
static unsigned mul_tab[32][32], nv[1024];
static inline unsigned qmul_slow(unsigned x,unsigned y,int L){unsigned out=0,yy=y;while(x){if(x&1)out^=yy&((1u<<L)-1);x>>=1;yy<<=1;}return out;}
static int test_L(int L){
 int n=1<<L,N=1<<(2*L),mask=n-1;u64 base[32]={0},cnt[32];
 for(int x=0;x<N;x++)for(int y=0;y<N;y++)base[(nv[x]^nv[y]^nv[x^y])&mask]++;
 int total=0,bad=0;
 for(int A=1;A<n;A+=2)for(int B=1;B<n;B+=2){
  if(A==1&&B==1)continue;memset(cnt,0,sizeof cnt);
  for(int x=0;x<N;x++){unsigned an=mul_tab[A][nv[x]]&mask;for(int y=0;y<N;y++)cnt[(an^(mul_tab[B][nv[y]]&mask)^nv[x^y])&mask]++;}
  total++;if(memcmp(base,cnt,sizeof base))bad++;
 }
 printf("L%d unit_pairs=%d bad=%d\n",L,total,bad);return bad;
}
int main(){int bad=0;for(int a=0;a<32;a++)for(int b=0;b<32;b++)mul_tab[a][b]=qmul_slow(a,b,5);for(int L=3;L<=5;L++){int n=1<<L,N=1<<(2*L),mask=n-1;for(int z=0;z<N;z++){unsigned x=z&mask,y=z>>L;nv[z]=(mul_tab[x][x]^mul_tab[2][mul_tab[x][y]]^mul_tab[2][mul_tab[y][y]])&mask;}bad+=test_L(L);}return bad?1:0;}
