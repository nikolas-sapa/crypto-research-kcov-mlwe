#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
static unsigned mask(int L){return (1u<<L)-1u;}
static unsigned qmul(unsigned x,unsigned y,int L){
 unsigned out=0,yy=y;
 while(x){if(x&1)out^=yy&mask(L);x>>=1;yy<<=1;}
 return out;
}
static void pmul(unsigned x0,unsigned x1,unsigned y0,unsigned y1,int L,unsigned*o0,unsigned*o1){
 unsigned yv=qmul(x1,y1,L),qyv=qmul(2,yv,L);
 *o0=qmul(x0,y0,L)^qyv;
 *o1=qmul(x0,y1,L)^qmul(x1,y0,L)^qyv;
}
static void psig(unsigned x0,unsigned x1,int L,unsigned*o0,unsigned*o1){*o0=x0^qmul(2,x1,L);*o1=x1;}
static unsigned pnorm(unsigned x0,unsigned x1,int L){return qmul(x0,x0,L)^qmul(2,qmul(x0,x1,L),L)^qmul(2,qmul(x1,x1,L),L);}
static unsigned tracebase(unsigned y0,unsigned y1,unsigned z0,unsigned z1,int L){
 unsigned sz0,sz1,sy0,sy1,a0,a1,b0,b1;
 psig(z0,z1,L,&sz0,&sz1);psig(y0,y1,L,&sy0,&sy1);
 pmul(y0,y1,sz0,sz1,L,&a0,&a1);pmul(sy0,sy1,z0,z1,L,&b0,&b1);
 return a0^b0;
}
int main(int argc,char**argv){
 int K=argc>1?atoi(argv[1]):4;unsigned N=1u<<K;unsigned long long acc=0,tot=0;
 for(unsigned H=0;H<N;H++)for(unsigned y0=0;y0<N;y0++)for(unsigned y1=0;y1<N;y1++)for(unsigned D=0;D<N;D++){
  int ok=0;
  for(unsigned z0=0;z0<N&&!ok;z0++)for(unsigned z1=0;z1<N;z1++){
   unsigned val=D^qmul(H,pnorm(z0,z1,K),K)^tracebase(y0,y1,z0,z1,K);
   if(!val){ok=1;break;}
  }
  acc+=ok;tot++;
 }
 printf("%llu %llu\n",acc,tot);
 return 0;
}
