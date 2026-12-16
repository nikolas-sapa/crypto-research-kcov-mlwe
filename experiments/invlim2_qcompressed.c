#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>

typedef unsigned __int128 u128;
typedef __int128 i128;

static unsigned mask(unsigned n){return (1u<<n)-1u;}
static unsigned qmul(unsigned x,unsigned y,unsigned L){
    unsigned out=0,yy=y,m=mask(L);
    while(x){
        if(x&1)out^=yy&m;
        x>>=1;yy<<=1;
    }
    return out;
}
static void psig(unsigned x,unsigned y,unsigned L,unsigned*ox,unsigned*oy){
    *ox=x^qmul(2,y,L);*oy=y;
}
static unsigned pnorm(unsigned x,unsigned y,unsigned L){
    return qmul(x,x,L)^qmul(2,qmul(x,y,L),L)^qmul(2,qmul(y,y,L),L);
}
static void pmul(unsigned x,unsigned y,unsigned u,unsigned v,unsigned L,unsigned*o0,unsigned*o1){
    unsigned yv=qmul(y,v,L),qyv=qmul(2,yv,L);
    *o0=qmul(x,u,L)^qyv;
    *o1=qmul(x,v,L)^qmul(y,u,L)^qyv;
}
static void fwht(i128*a,size_t n){
    for(size_t w=1;w<n;w<<=1){
        for(size_t base=0;base<n;base+=2*w){
            for(size_t i=base;i<base+w;i++){
                i128 x=a[i],y=a[i+w];
                a[i]=x+y;a[i+w]=x-y;
            }
        }
    }
}
static unsigned qval(unsigned x,unsigned L){
    if(!x)return L;
    return (unsigned)__builtin_ctz(x);
}
static void print_u128(u128 x,char*out){
    char tmp[64];int pos=0;
    if(!x){out[0]='0';out[1]=0;return;}
    while(x){tmp[pos++]='0'+(x%10);x/=10;}
    for(int i=0;i<pos;i++)out[i]=tmp[pos-1-i];
    out[pos]=0;
}
static void print_i128(i128 x,char*out){
    if(x<0){out[0]='-';print_u128((u128)(-x),out+1);}else print_u128((u128)x,out);
}


typedef struct {
    const i128*dist;
    const unsigned*znorm,*zx,*zy;
    size_t begin,end;
    unsigned L,wl,ml,mw,zcount;
    u128 acc,tot;
    u128 strata_tot[16];
    u128 strata_acc[16];
} witness_job;

static void*witness_worker(void*arg){
    witness_job*job=(witness_job*)arg;
    unsigned L=job->L,wl=job->wl,ml=job->ml,mw=job->mw;
    for(size_t st=job->begin;st<job->end;st++){
        if(job->dist[st]<=0)continue;
        u128 w=(u128)job->dist[st];job->tot+=w;
        unsigned H=(unsigned)(st&ml);
        unsigned A=(unsigned)((st>>L)&mw);
        unsigned B=(unsigned)((st>>(L+wl))&mw);
        unsigned D=(unsigned)((st>>(L+2*wl))&ml);
        int ok=0;
        for(unsigned zi=0;zi<job->zcount;zi++){
            unsigned tr=qmul(2,qmul(A,job->zy[zi],L)^qmul(B,job->zx[zi],L),L);
            if((D^qmul(H,job->znorm[zi],L)^tr)==0){ok=1;break;}
        }
        unsigned hv=qval(H,L);
        job->strata_tot[hv]+=w;
        if(ok){job->acc+=w;job->strata_acc[hv]+=w;}
    }
    return NULL;
}

int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: %s L\n",argv[0]);return 2;}
    unsigned L=(unsigned)atoi(argv[1]);
    if(L<2||L>8){fprintf(stderr,"unsupported L\n");return 2;}
    unsigned wl=L-1,dim=4*L-2;
    size_t size=1u<<dim;
    unsigned ml=mask(L),mw=mask(wl);
    i128*inc=calloc(size,sizeof(i128));
    i128*initial=calloc(size,sizeof(i128));
    if(!inc||!initial){fprintf(stderr,"allocation failure\n");return 3;}

    unsigned acount=1u<<(2*L);
    for(unsigned ai=0;ai<acount;ai++){
        unsigned ax=ai&ml,ay=(ai>>L)&ml,sx,sy,na;
        psig(ax,ay,L,&sx,&sy);na=pnorm(ax,ay,L);
        for(unsigned bi=0;bi<acount;bi++){
            unsigned bx=bi&ml,by=(bi>>L)&ml,y0,y1,d;
            pmul(sx,sy,bx,by,L,&y0,&y1);d=pnorm(bx,by,L);
            size_t idx=(size_t)na|((size_t)(y0&mw)<<L)|((size_t)(y1&mw)<<(L+wl))|((size_t)d<<(L+2*wl));
            inc[idx]++;
        }
    }

    unsigned bs=1u<<L;
    u128*normd=calloc(bs,sizeof(u128));
    u128*tmp=calloc(bs,sizeof(u128));
    u128*edist=calloc(bs,sizeof(u128));
    if(!normd||!tmp||!edist){fprintf(stderr,"allocation failure\n");return 3;}
    for(unsigned xi=0;xi<acount;xi++)normd[pnorm(xi&ml,(xi>>L)&ml,L)]++;
    /* exact xor-convolution of three norm draws; small dimension, direct quadratic convolution is exact */
    for(unsigned a=0;a<bs;a++)for(unsigned b=0;b<bs;b++)if(normd[a]&&normd[b])tmp[a^b]+=normd[a]*normd[b];
    for(unsigned a=0;a<bs;a++)for(unsigned b=0;b<bs;b++)if(tmp[a]&&normd[b])edist[a^b]+=tmp[a]*normd[b];
    for(unsigned E=0;E<bs;E++)if(edist[E]){
        size_t idx=1|((size_t)E<<(L+2*wl));
        initial[idx]=(i128)edist[E];
    }

    fwht(inc,size);
    fwht(initial,size);
    for(size_t i=0;i<size;i++)initial[i]=initial[i]*inc[i]*inc[i];
    fwht(initial,size);
    for(size_t i=0;i<size;i++){
        if(initial[i]%(i128)size){fprintf(stderr,"nonintegral inverse transform at %zu\n",i);return 4;}
        initial[i]/=(i128)size;
    }

    unsigned zcount=1u<<(2*wl);
    unsigned*znorm=malloc(zcount*sizeof(unsigned));
    unsigned*zx=malloc(zcount*sizeof(unsigned));
    unsigned*zy=malloc(zcount*sizeof(unsigned));
    for(unsigned zi=0;zi<zcount;zi++){
        unsigned x=zi&mw,y=(zi>>wl)&mw;
        zx[zi]=x;zy[zi]=y;znorm[zi]=pnorm(x,y,L);
    }
    const char*thread_env=getenv("INV_THREADS");
    unsigned nthreads=thread_env?(unsigned)atoi(thread_env):8;
    if(nthreads<1)nthreads=1;
    if(nthreads>32)nthreads=32;
    pthread_t*threads=calloc(nthreads,sizeof(pthread_t));
    witness_job*jobs=calloc(nthreads,sizeof(witness_job));
    u128 acc=0,tot=0;
    u128*strata_tot=calloc(L+1,sizeof(u128));
    u128*strata_acc=calloc(L+1,sizeof(u128));
    if(!threads||!jobs||!strata_tot||!strata_acc){fprintf(stderr,"allocation failure\n");return 3;}
    size_t chunk=(size+nthreads-1)/nthreads;
    unsigned launched=0;
    for(unsigned ti=0;ti<nthreads;ti++){
        jobs[ti].dist=initial;jobs[ti].znorm=znorm;jobs[ti].zx=zx;jobs[ti].zy=zy;
        jobs[ti].begin=ti*chunk;jobs[ti].end=jobs[ti].begin+chunk;
        if(jobs[ti].begin>=size)break;
        if(jobs[ti].end>size)jobs[ti].end=size;
        jobs[ti].L=L;jobs[ti].wl=wl;jobs[ti].ml=ml;jobs[ti].mw=mw;jobs[ti].zcount=zcount;
        if(pthread_create(&threads[ti],NULL,witness_worker,&jobs[ti])){fprintf(stderr,"pthread failure\n");return 5;}
        launched++;
    }
    for(unsigned ti=0;ti<launched;ti++){
        pthread_join(threads[ti],NULL);
        acc+=jobs[ti].acc;tot+=jobs[ti].tot;
        for(unsigned hv=0;hv<=L;hv++){strata_tot[hv]+=jobs[ti].strata_tot[hv];strata_acc[hv]+=jobs[ti].strata_acc[hv];}
    }
    char sa[64],stot[64];print_u128(acc,sa);print_u128(tot,stot);
    printf("{\"L\":%u,\"dimension\":%u,\"accepts\":\"%s\",\"total\":\"%s\",\"strata\":[",L,dim,sa,stot);
    for(unsigned hv=0;hv<=L;hv++){
        char aa[64],tt[64];print_u128(strata_acc[hv],aa);print_u128(strata_tot[hv],tt);
        printf("%s{\"q_valuation\":%u,\"accepts\":\"%s\",\"total\":\"%s\"}",hv?",":"",hv,aa,tt);
    }
    printf("]}\n");
    return 0;
}
