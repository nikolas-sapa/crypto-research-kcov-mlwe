// Exhaustive image-size constancy test mod q^K: for every (b0,b1), compute the
// image size of u -> Q(u) + q(b1 u0 + b0 u1) and report the distribution.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint32_t w;
typedef uint16_t w16;
static int KK; static w MK;
static w16 *mulT;
static w16 *sqT;
static w N;
static inline w qmulf(w a, w b){ w out=0; while(a){int i=__builtin_ctz(a); out^=b<<i; a&=a-1;} return out&MK; }
static inline w qsqf(w a){ w out=0; while(a){int i=__builtin_ctz(a); if(2*i<KK) out|=1u<<(2*i); a&=a-1;} return out; }
int main(int argc,char**argv){
  KK=atoi(argv[1]);
  MK=(1u<<KK)-1;
  N=1u<<KK;
  mulT=malloc(sizeof(w16)*N*N);
  sqT=malloc(sizeof(w16)*N);
  for(w a=0;a<N;a++){ sqT[a]=qsqf(a); for(w b=0;b<N;b++) mulT[a*N+b]=qmulf(a,b); }
  uint8_t *img=malloc(N);
  uint64_t hist[512]={0};
  uint64_t pairs=0;
  for(w b0=0;b0<N;b0++){
    for(w b1=0;b1<N;b1++){
      memset(img,0,N);
      const w16 *mrb0=mulT+b0*N;
      const w16 *mrb1=mulT+b1*N;
      for(w u0=0;u0<N;u0++){
        w lin0=(mrb1[u0]<<1)&MK;
        for(w u1=0;u1<N;u1++){
          w qv=sqT[u0]^((mulT[u0*N+u1]<<1)&MK)^((sqT[u1]<<1)&MK);
          img[qv^lin0^((mrb0[u1]<<1)&MK)]=1;
        }
      }
      uint64_t c=0;
      for(w g=0;g<N;g++) c+=img[g];
      hist[c]++;
      pairs++;
    }
  }
  printf("K %d image-size histogram over all %llu pairs (size: count):\n",KK,(unsigned long long)pairs);
  for(int i=0;i<512;i++) if(hist[i]) printf("  size %d count %llu\n",i,(unsigned long long)hist[i]);
  printf("  predicted constant size %d\n",(1u<<(KK-1))+1);
  return 0;
}
