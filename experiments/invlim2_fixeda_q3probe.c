#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned long long u64;
static inline unsigned qmul(unsigned x,unsigned y,int L){unsigned out=0,yy=y;while(x){if(x&1)out^=yy&((1u<<L)-1);x>>=1;yy<<=1;}return out;}
static inline unsigned pnorm(unsigned x,unsigned y,int L){return qmul(x,x,L)^qmul(2,qmul(x,y,L),L)^qmul(2,qmul(y,y,L),L);}
static inline void pmul(unsigned x,unsigned y,unsigned u,unsigned v,unsigned*ox,unsigned*oy,int L){unsigned yv=qmul(y,v,L),qyv=qmul(2,yv,L);*ox=qmul(x,u,L)^qyv;*oy=qmul(x,v,L)^qmul(y,u,L)^qyv;}
int main(int argc,char**argv){if(argc<3)return 2;int L=3,M=(1<<L)-1,N=1<<(2*L);int a1=atoi(argv[1]),a2=atoi(argv[2]);static u64 nd[64],dist[8],tmp[8],cnt[8];
 for(int z=0;z<N;z++)nd[pnorm(z&M,z>>L,L)]++;
 dist[0]=1;for(int p=0;p<5;p++){memset(tmp,0,sizeof tmp);for(int i=0;i<8;i++)for(int j=0;j<8;j++)tmp[i^j]+=dist[i]*nd[j];memcpy(dist,tmp,sizeof tmp);}
 unsigned ax=a1&M,ay=a1>>L,bx=a2&M,by=a2>>L,c1=pnorm(ax,ay,L),c2=pnorm(bx,by,L),H=1^c1^c2;
 unsigned sax=ax^qmul(2,ay,L),say=ay,sbx=bx^qmul(2,by,L),sby=by;
 static unsigned nv[64],y1x[64],y1y[64],y2x[64],y2y[64];
 for(int z=0;z<N;z++){nv[z]=pnorm(z&M,z>>L,L);pmul(sax,say,z&M,z>>L,&y1x[z],&y1y[z],L);pmul(sbx,sby,z&M,z>>L,&y2x[z],&y2y[z],L);}
 for(int s=0;s<N;s++)for(int e1=0;e1<N;e1++)for(int e2=0;e2<N;e2++){
  unsigned noise=nv[s]^nv[e1]^nv[e2];
  for(int b1v=0;b1v<N;b1v++){
   unsigned base=noise^nv[b1v];
   for(int b2v=0;b2v<N;b2v++){
    unsigned nn=base^nv[b2v],ny=pnorm(y1x[b1v]^y2x[b2v],y1y[b1v]^y2y[b2v],L),W=qmul(H,nn,L)^ny;cnt[W]++;
   }
  }
 }
 int bad=memcmp(cnt,dist,sizeof dist)!=0;printf("a1=%d a2=%d H=%u c1=%u c2=%u bad=%d\n",a1,a2,H,c1,c2,bad);return bad;
}
