#include <stdio.h>
#include <string.h>
typedef unsigned long long u64;
static inline unsigned qmul(unsigned x,unsigned y,int L){unsigned out=0,yy=y;while(x){if(x&1)out^=yy&((1u<<L)-1);x>>=1;yy<<=1;}return out;}
static inline unsigned pnorm(unsigned x,unsigned y,int L){return qmul(x,x,L)^qmul(2,qmul(x,y,L),L)^qmul(2,qmul(y,y,L),L);}
static void triple(int L,int A,int B,u64*cnt){int n=1<<L,M=(1<<L)-1,N=1<<(2*L);static unsigned nv[1024];for(int z=0;z<N;z++)nv[z]=pnorm(z&M,z>>L,L);for(int x=0;x<N;x++)for(int y=0;y<N;y++)cnt[qmul(A,nv[x],L)^qmul(B,nv[y],L)^nv[x^y]]++;}
int main(){int L=4,n=1<<L,bad=0,total=0;static u64 base[16],cnt[16];
 triple(L,1,1,base);
 for(int A=1;A<n;A+=2)for(int B=1;B<n;B+=2){memset(cnt,0,sizeof cnt);triple(L,A,B,cnt);total++;if(memcmp(base,cnt,sizeof base)){bad++;if(bad<5)printf("bad A=%d B=%d\n",A,B);}}
 printf("L4 triple unit invariance total=%d bad=%d\n",total,bad);return bad?1:0;
}
