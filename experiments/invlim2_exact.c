// Exact m=2 random-branch acceptance at t-adic precision K.
// E=N(s)+N(e1)+N(e2), samples (a_i,b_i) uniform. State=(H,y,D).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned short w;
typedef __int128 big;

static int K,N,MK;
static w *mul_t,*sg_t,*no_t;

static w tmul_raw(w a,w b,int k){
 w r=0; w m=(k==16?65535u:((1u<<k)-1));
 for(int i=0;i<k;i++) if((a>>i)&1) r^=(w)((b<<i)&m);
 return r;
}
static w sigma_raw(w x){
 w st=(w)(MK^1), p=1, out=0;
 for(int i=0;i<K;i++){
  if((x>>i)&1) out^=p;
  p=tmul_raw(p,st,K);
 }
 return out&MK;
}
static inline w tm(w a,w b){return mul_t[(size_t)a*N+b];}
static inline w pol(w y,w z){return tm(y,sg_t[z])^tm(sg_t[y],z);}
static inline w residual(w H,w y,w D,w z){return D^tm(H,no_t[z])^pol(y,z);}
static void fwht(big *a,size_t n){
 for(size_t len=1;len<n;len<<=1)
  for(size_t i=0;i<n;i+=(len<<1))
   for(size_t j=0;j<len;j++){big x=a[i+j],y=a[i+j+len];a[i+j]=x+y;a[i+j+len]=x-y;}
}
static void print_big(big x){
 char b[80];int n=0;if(x==0){putchar('0');return;}
 while(x){b[n++]='0'+(int)(x%10);x/=10;}while(n)putchar(b[--n]);
}

int main(int argc,char **argv){
 K=argc>1?atoi(argv[1]):5; N=1<<K; MK=N-1;
 mul_t=malloc((size_t)N*N*sizeof(w)); sg_t=malloc(N*sizeof(w)); no_t=malloc(N*sizeof(w));
 for(w a=0;a<N;a++){sg_t[a]=sigma_raw(a);for(w b=0;b<N;b++)mul_t[(size_t)a*N+b]=tmul_raw(a,b,K);}
 for(w x=0;x<N;x++) no_t[x]=tm(x,sg_t[x]);
 size_t n3=(size_t)1<<(3*K);
 uint64_t *count1=malloc(N*sizeof(uint64_t)),*count2=malloc(N*sizeof(uint64_t)),*count3=malloc(N*sizeof(uint64_t));
 for(w x=0;x<N;x++)count1[x]=0;
 for(w x=0;x<N;x++)count1[no_t[x]]++;
 for(w x=0;x<N;x++)count2[x]=0;
 for(w x=0;x<N;x++)for(w y=0;y<N;y++)count2[x^y]+=count1[x]*count1[y];
 for(w x=0;x<N;x++)count3[x]=0;
 for(w x=0;x<N;x++)for(w y=0;y<N;y++)count3[x^y]+=count2[x]*count1[y];
 uint64_t *dist=malloc(n3*sizeof(uint64_t)); uint64_t *inc=malloc(n3*sizeof(uint64_t));
 memset(dist,0,n3*sizeof(uint64_t));memset(inc,0,n3*sizeof(uint64_t));
 for(w d=0;d<N;d++)dist[(size_t)1 | ((size_t)d<<(2*K))]+=count3[d];
 for(w a=0;a<N;a++)for(w b=0;b<N;b++){
  size_t idx=(size_t)no_t[a] | ((size_t)tm(sg_t[a],b)<<K) | ((size_t)no_t[b]<<(2*K));
  inc[idx]++;
  }
 big *A=malloc(n3*sizeof(big)),*B=malloc(n3*sizeof(big));
 for(size_t i=0;i<n3;i++){A[i]=(big)dist[i];B[i]=(big)inc[i];}
 fwht(A,n3);fwht(B,n3);
 for(size_t i=0;i<n3;i++)A[i]=A[i]*B[i]*B[i];
 fwht(A,n3);
 for(size_t i=0;i<n3;i++)A[i]/=(big)n3;
 unsigned char *img=malloc(N);
 for(w x=0;x<N;x++)img[x]=0;
 for(w x=0;x<N;x++)img[no_t[x]]=1;
 big acc=0; big acc_h[K+2],tot_h[K+2];memset(acc_h,0,sizeof acc_h);memset(tot_h,0,sizeof tot_h);
 for(size_t idx=0;idx<n3;idx++){
  w H=(w)(idx&MK),y=(w)((idx>>K)&MK),D=(w)((idx>>(2*K))&MK);
  int hc=(H&1)?0:((H==0)?K:__builtin_ctz(H));int ok=0;
  for(w z=0;z<N;z++)if(residual(H,y,D,z)==0){ok=1;break;}
  if(ok)acc+=A[idx];
  acc_h[hc]+=ok?A[idx]:0;tot_h[hc]+=A[idx];
 }
 big total=(big)1;for(int i=0;i<7*K;i++)total*=2;
 printf("{\"K\":%d,\"accepts\":",K);print_big(acc);
 printf(",\"total\":");print_big(total);
 printf(",\"method\":\"exact state convolution plus witness enumeration\",\"by_H\":[");
 for(int h=0;h<=K;h++){if(h)printf(",");printf("{\"h\":%d,\"accepts\":",h);print_big(acc_h[h]);printf(",\"total\":");print_big(tot_h[h]);printf("}");}
 printf("],\"debug_A1\":");print_big(A[1]);printf(",\"debug_A0\":");print_big(A[0]);printf("}\n");
 return 0;
}
