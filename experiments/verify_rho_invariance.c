#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64;
static int K,L,NK,NL,MK,ML;
static int qmul(int a,int b,int k){int r=0,m=(1<<k)-1;for(int i=0;i<k;i++)if((a>>i)&1)r^=(b<<i)&m;return r;}
static int qf(int a0,int a1,int k){int m=(1<<k)-1;return qmul(a0,a0,k)^(((qmul(a0,a1,k)^qmul(a1,a1,k))<<1)&m);}
static int val(int x){return __builtin_ctz(x);}
int main(int ac,char**av){L=ac>1?atoi(av[1]):5;int s=2;K=s+L;NK=1<<K;NL=1<<L;MK=NK-1;ML=NL-1;
 u64 *nd=calloc(NK,sizeof(u64)),*ed=calloc(NK,sizeof(u64)),*joint=calloc((size_t)1<<(3*L),sizeof(u64));
 for(int a0=0;a0<NK;a0++)for(int a1=0;a1<NK;a1++)nd[qf(a0,a1,K)]++;
 for(int x=0;x<NK;x++)if(nd[x])for(int y=0;y<NK;y++)if(nd[y])ed[x^y]+=nd[x]*nd[y];
 u64 totcond=0;
 for(int e=1;e<NK;e++)if(ed[e]&&val(e)>=s)for(int b0=0;b0<NL;b0++)for(int b1=0;b1<NL;b1++){
  int qb=qf(b0<<s,b1<<s,K),tt=e^qb;if(!tt||val(tt)<s)continue;int g=(tt>>s)&ML;joint[((size_t)b0<<(2*L))|((size_t)b1<<L)|g]+=ed[e];totcond+=ed[e];
 }
 int nr=NL/2;u64 hit[nr],tot[nr];for(int i=0;i<nr;i++)hit[i]=tot[i]=0;
 for(int ri=0;ri<nr;ri++){int rho=2*ri+1;
  for(int b0=0;b0<NL;b0++)for(int b1=0;b1<NL;b1++)for(int g=0;g<NL;g++){
   u64 w=joint[((size_t)b0<<(2*L))|((size_t)b1<<L)|g];if(!w)continue;tot[ri]+=w;
   int ok=0;for(int u0=0;u0<NL&&!ok;u0++)for(int u1=0;u1<NL;u1++){
    int lhs=(qmul(rho,qf(u0,u1,L),L)^(((qmul(b1,u0,L)^qmul(b0,u1,L))<<1)&ML))&ML;
    if(lhs==g){ok=1;break;}
   }
   hit[ri]+=w*ok;
  }
  printf("rho %d hit %llu total %llu ratio %.12f\n",rho,hit[ri],tot[ri],(double)hit[ri]/tot[ri]);
 }
 printf("jointtotal %llu\n",totcond);return 0;
}
