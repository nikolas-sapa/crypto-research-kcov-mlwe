#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef unsigned long long u64;
static inline unsigned qmul(unsigned x,unsigned y,int L){unsigned out=0,yy=y;while(x){if(x&1)out^=yy&((1u<<L)-1);x>>=1;yy<<=1;}return out;}
static inline unsigned pnorm(unsigned x,unsigned y,int L){return qmul(x,x,L)^qmul(2,qmul(x,y,L),L)^qmul(2,qmul(y,y,L),L);}
static inline void pmul(unsigned x,unsigned y,unsigned u,unsigned v,unsigned*ox,unsigned*oy,int L){unsigned yv=qmul(y,v,L),qyv=qmul(2,yv,L);*ox=qmul(x,u,L)^qmul(2,yv,L);*oy=qmul(x,v,L)^qmul(y,u,L)^qyv;}
int main(){int L=2,M=(1<<L)-1,N=1<<(2*L);u64 nd[16]={0},dist[16]={0},tmp[16];
 for(int z=0;z<N;z++)nd[pnorm(z&M,z>>L,L)]++;
 dist[0]=1;
 for(int p=0;p<5;p++){memset(tmp,0,sizeof tmp);for(int i=0;i<16;i++)for(int j=0;j<16;j++)tmp[i^j]+=dist[i]*nd[j];memcpy(dist,tmp,sizeof tmp);}
 int tested=0,bad=0,unitpairs=0;
 for(int a1=0;a1<N;a1++)for(int a2=0;a2<N;a2++){
  unsigned ax=a1&M,ay=a1>>L,bx=a2&M,by=a2>>L,c1=pnorm(ax,ay,L),c2=pnorm(bx,by,L),H=1^c1^c2;
  if(!(H&1))continue;unitpairs++;
  u64 cnt[16]={0};
  for(int s=0;s<N;s++)for(int e1=0;e1<N;e1++)for(int e2=0;e2<N;e2++)for(int b1v=0;b1v<N;b1v++)for(int b2v=0;b2v<N;b2v++){
   unsigned nn=pnorm(s&M,s>>L,L)^pnorm(e1&M,e1>>L,L)^pnorm(e2&M,e2>>L,L)^pnorm(b1v&M,b1v>>L,L)^pnorm(b2v&M,b2v>>L,L);
   unsigned sax=ax^qmul(2,ay,L),say=ay,sbx=bx^qmul(2,by,L),sby=by;
   unsigned y1x,y1y,y2x,y2y;pmul(sax,say,b1v&M,b1v>>L,&y1x,&y1y,L);pmul(sbx,sby,b2v&M,b2v>>L,&y2x,&y2y,L);
   unsigned ny=pnorm(y1x^y2x,y1y^y2y,L),W=qmul(H,nn,L)^ny;cnt[W]++;
  }
  tested++;if(memcmp(cnt,dist,sizeof dist)){bad++;if(bad<=8)printf("bad a1=%u a2=%u H=%u c1=%u c2=%u\n",a1,a2,H,c1,c2);}
 }
 printf("corrected L2 fixed-a unitpairs=%d tested=%d bad=%d\n",unitpairs,tested,bad);
 return 0;
}
