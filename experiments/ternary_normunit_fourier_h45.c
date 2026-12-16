#include <stdio.h>
#include <stdint.h>
static inline unsigned qmul(unsigned x,unsigned y,int L){unsigned out=0,yy=y;while(x){if(x&1)out^=yy&((1u<<L)-1);x>>=1;yy<<=1;}return out;}
static inline unsigned norm(unsigned x0,unsigned x1,int L){return qmul(x0,x0,L)^qmul(2,qmul(x0,x1,L),L)^qmul(2,qmul(x1,x1,L),L);}
static inline unsigned pol(unsigned x0,unsigned x1,unsigned y0,unsigned y1,int L){return qmul(2,qmul(x0,y1,L)^qmul(x1,y0,L),L);}
static long long coeff(int h,unsigned a,unsigned b,unsigned c){int L=h+1,n=1<<h;long long s=0;for(unsigned x0=0;x0<n;x0++)for(unsigned x1=0;x1<n;x1++){unsigned nx=norm(x0,x1,L);for(unsigned y0=0;y0<n;y0++)for(unsigned y1=0;y1<n;y1++){unsigned v=pol(x0,x1,y0,y1,L)^qmul(a,nx,L)^qmul(b,norm(y0,y1,L),L);s+=(__builtin_parity(c&v)?-1:1);}}return s;}
int main(){
 int bad=0,total=0;
 for(unsigned a=0;a<32;a+=4)for(unsigned b=0;b<32;b+=4)for(unsigned c=16;c<32;c++){long long z=coeff(4,a,b,c);total++;if(z!=256){bad++;if(bad<5)printf("h4 bad a%u b%u c%u got%lld\n",a,b,c,z);}}
 printf("h4 total=%d bad=%d\n",total,bad);
 int bad5=0,total5=0;unsigned cases[][2]={{0,0},{4,0},{0,4},{4,4},{16,8},{20,28},{60,60}};
 for(int zcase=0;zcase<7;zcase++){unsigned *ab=cases[zcase];for(unsigned c=32;c<64;c++){long long z=coeff(5,ab[0],ab[1],c);total5++;if(z!=1024){bad5++;if(bad5<5)printf("h5 bad a%u b%u c%u got%lld\n",ab[0],ab[1],c,z);}}}
 printf("h5 representative total=%d bad=%d\n",total5,bad5);return bad+bad5?1:0;
}
