#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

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
static int norm_member(unsigned x,unsigned P){
    if(!x)return 1;
    unsigned j=(unsigned)__builtin_ctz(x);
    if(j>=P-1)return 1;
    return ((x>>(j+1))&1)==0;
}
static void print_u128(u128 x,char*out){
    char tmp[64];int pos=0;
    if(!x){out[0]='0';out[1]=0;return;}
    while(x){tmp[pos++]='0'+(x%10);x/=10;}
    for(int i=0;i<pos;i++)out[i]=tmp[pos-1-i];
    out[pos]=0;
}
static unsigned residual(unsigned H,unsigned A,unsigned B,unsigned D,unsigned x,unsigned y,unsigned P){
    unsigned tr=qmul(2,qmul(A,y,P)^qmul(B,x,P),P);
    return D^qmul(H,pnorm(x,y,P),P)^tr;
}
static int solve_state(unsigned H,unsigned A,unsigned B,unsigned D,unsigned P){
    unsigned wl=P-1,mw=mask(wl);
    unsigned zc=1u<<(2*wl);
    for(unsigned zi=0;zi<zc;zi++){
        unsigned x=zi&mw,y=(zi>>wl)&mw;
        if(!residual(H,A,B,D,x,y,P))return 1;
    }
    return 0;
}

int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: %s lower_L\n",argv[0]);return 2;}
    unsigned lowL=(unsigned)atoi(argv[1]);
    if(lowL<2||lowL>5){fprintf(stderr,"unsupported lower_L\n");return 2;}
    unsigned L=lowL+1;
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
    for(unsigned a=0;a<bs;a++)for(unsigned b=0;b<bs;b++)if(normd[a]&&normd[b])tmp[a^b]+=normd[a]*normd[b];
    for(unsigned a=0;a<bs;a++)for(unsigned b=0;b<bs;b++)if(tmp[a]&&normd[b])edist[a^b]+=tmp[a]*normd[b];
    for(unsigned E=0;E<bs;E++)if(edist[E])initial[1|((size_t)E<<(L+2*wl))]=(i128)edist[E];
    fwht(inc,size);fwht(initial,size);
    for(size_t i=0;i<size;i++)initial[i]=initial[i]*inc[i]*inc[i];
    fwht(initial,size);
    for(size_t i=0;i<size;i++){
        if(initial[i]%(i128)size){fprintf(stderr,"nonintegral inverse\n");return 4;}
        initial[i]/=(i128)size;
    }

    unsigned lowmask=mask(lowL),lowwmask=mask(lowL-1);
    unsigned lowzc=1u<<(2*(lowL-1));
    u128 total=0,upperacc=0,loweracc=0,critical=0,mismatch=0;
    u128 crit_val[16]={0},crit_witnesses[512]={0},crit_patterns[16]={0};
    u128 crit_ab[4]={0},lower_ab[4]={0},crit_val_ab[16][4]={0},lower_val_ab[16][4]={0};
    u128 all_deg_weight=0,nondeg_weight=0,obs0_weight=0;
    u128 unit_weight=0,unit_completion_mismatch=0,unit_w_val[16][2]={0},unit_crit_w_val[16][2]={0},unit_w_counts[64]={0},unit_w_counts_hclass[4][64]={0},unit_w_counts_exacth[64][64]={0};
    for(size_t st=0;st<size;st++){
        if(initial[st]<=0)continue;
        u128 w=(u128)initial[st];total+=w;
        unsigned H=(unsigned)(st&ml),A=(unsigned)((st>>L)&mw),B=(unsigned)((st>>(L+wl))&mw),D=(unsigned)((st>>(L+2*wl))&ml);
        int up=solve_state(H,A,B,D,L);
        unsigned Hl=H&lowmask,Al=A&lowwmask,Bl=B&lowwmask,Dl=D&lowmask;
        int low=solve_state(Hl,Al,Bl,Dl,lowL);
        unsigned ny=pnorm(A,B,L);
        unsigned W=qmul(H,D,L)^ny;
        if(H&1){
            unit_weight+=w;
            int nm=norm_member(W,L);
            if(nm!=up)unit_completion_mismatch+=w;
            unsigned wv=qval(W,L);
            unsigned cb=(wv+1<L)?((W>>(wv+1))&1):0;
            if(wv<16)unit_w_val[wv][cb]+=w;
            if(W<64){unit_w_counts[W]+=w;unit_w_counts_hclass[H&3][W]+=w;if(H<64)unit_w_counts_exacth[H][W]+=w;}
        }
        if(up)upperacc+=w;
        if(!low)continue;
        loweracc+=w;
        unsigned witnesses=0,deg=0,nondeg=0,obs0=0,obs1deg=0,patternbits=0;
        int predicted=0;
        for(unsigned zi=0;zi<lowzc;zi++){
            unsigned x=zi&lowwmask,y=(zi>>(lowL-1))&lowwmask;
            if(residual(Hl,Al,Bl,Dl,x,y,lowL))continue;
            witnesses++;
            unsigned ru=residual(H,A,B,D,x,y,L);
            unsigned obs=(ru>>lowL)&1;
            unsigned c0=(H*y+B)&1;
            unsigned c1=(H*x+A)&1;
            if(c0||c1)nondeg++;else deg++;
            if(!obs)obs0++;
            if(obs&&!c0&&!c1)obs1deg++;
            if(obs)patternbits|=1;
            if(c0)patternbits|=2;
            if(c1)patternbits|=4;
            if(!obs||c0||c1)predicted=1;
        }
        if((predicted!=0)!=(up!=0))mismatch+=w;
        unsigned abpar=(A&1)|(B&1)*2;
        unsigned hvall=qval(H,L);
        lower_ab[abpar]+=w;
        if(hvall<16)lower_val_ab[hvall][abpar]+=w;
        if(!up){
            critical+=w;
            unsigned hv=qval(H,L);if(hv<16)crit_val[hv]+=w;
            if(H&1){unsigned wv=qval(W,L);unsigned cb=(wv+1<L)?((W>>(wv+1))&1):0;if(wv<16)unit_crit_w_val[wv][cb]+=w;}
            if(witnesses<512)crit_witnesses[witnesses]+=w;
            if(patternbits<16)crit_patterns[patternbits]+=w;
            crit_ab[abpar]+=w;
            if(hvall<16)crit_val_ab[hvall][abpar]+=w;
            if(deg==witnesses)all_deg_weight+=w;
            if(nondeg)nondeg_weight+=w;
            if(obs0)obs0_weight+=w;
        }
    }
    char s[64];
    printf("{\"lower_L\":%u,\"upper_L\":%u,\"total\":\"",lowL,L);print_u128(total,s);printf("%s",s);
    printf("\",\"lower_accepts\":\"");print_u128(loweracc,s);printf("%s",s);
    printf("\",\"upper_accepts\":\"");print_u128(upperacc,s);printf("%s",s);
    printf("\",\"critical\":\"");print_u128(critical,s);printf("%s",s);
    printf("\",\"lifting_rule_mismatch\":\"");print_u128(mismatch,s);printf("%s",s);
    printf("\",\"critical_all_degenerate\":\"");print_u128(all_deg_weight,s);printf("%s",s);
    printf("\",\"critical_with_nondegenerate\":\"");print_u128(nondeg_weight,s);printf("%s",s);
    printf("\",\"critical_with_zero_obstruction\":\"");print_u128(obs0_weight,s);printf("%s",s);
    printf("\",\"critical_by_valuation\":[");
    for(int i=0;i<16;i++){if(crit_val[i]){printf("\"");
        print_u128(crit_val[i],s);printf("%s",s);printf("\"");}else printf("null");if(i<15)printf(",");}
    printf("],\"critical_by_witness_count\":[");
    for(int i=0;i<512;i++){if(crit_witnesses[i]){printf("\"");
        print_u128(crit_witnesses[i],s);printf("%s",s);printf("\"");}else printf("null");if(i<511)printf(",");}
    printf("],\"critical_by_pattern\":[");
    for(int i=0;i<16;i++){if(crit_patterns[i]){printf("\"");
        print_u128(crit_patterns[i],s);printf("%s",s);printf("\"");}else printf("null");if(i<15)printf(",");}
    printf("],\"critical_valuation_ab_matrix\":[");
    for(int v=0;v<16;v++){
        printf("%s[",v?",":"");
        for(int j=0;j<4;j++){printf("\"");print_u128(crit_val_ab[v][j],s);printf("%s",s);printf("\"");if(j<3)printf(",");}
        printf("]");
    }
    printf("],\"lower_valuation_ab_matrix\":[");
    for(int v=0;v<16;v++){
        printf("%s[",v?",":"");
        for(int j=0;j<4;j++){printf("\"");print_u128(lower_val_ab[v][j],s);printf("%s",s);printf("\"");if(j<3)printf(",");}
        printf("]");
    }
    printf("],\"critical_by_ab_parity\":[");
    for(int i=0;i<4;i++){printf("\"");print_u128(crit_ab[i],s);printf("%s",s);printf("\"");if(i<3)printf(",");}
    printf("],\"lower_by_ab_parity\":[");
    for(int i=0;i<4;i++){printf("\"");print_u128(lower_ab[i],s);printf("%s",s);printf("\"");if(i<3)printf(",");}
    printf("],\"unit_weight\":\"");print_u128(unit_weight,s);printf("%s",s);
    printf("\",\"unit_completion_mismatch\":\"");print_u128(unit_completion_mismatch,s);printf("%s",s);
    printf("\",\"unit_W_valuation_criticalbit\":[");
    for(int v=0;v<16;v++){printf("%s[",v?",":"");for(int j=0;j<2;j++){printf("\"");print_u128(unit_w_val[v][j],s);printf("%s",s);printf("\"");if(j<1)printf(",");}printf("]");}
    printf("],\"unit_critical_W_valuation_criticalbit\":[");
    for(int v=0;v<16;v++){printf("%s[",v?",":"");for(int j=0;j<2;j++){printf("\"");print_u128(unit_crit_w_val[v][j],s);printf("%s",s);printf("\"");if(j<1)printf(",");}printf("]");}
    printf("],\"unit_W_counts\":[");
    for(int v=0;v<64;v++){printf("%s\"",v?",":"");print_u128(unit_w_counts[v],s);printf("%s",s);printf("\"");}printf("],\"unit_W_counts_hclass\":[");
    for(int h=0;h<4;h++){printf("%s[",h?",":"");for(int v=0;v<64;v++){printf("%s\"",v?",":"");print_u128(unit_w_counts_hclass[h][v],s);printf("%s",s);printf("\"");}printf("]");}printf("],\"unit_W_counts_exacth\":[");
    for(int h=0;h<64;h++){printf("%s[",h?",":"");for(int v=0;v<64;v++){printf("%s\"",v?",":"");print_u128(unit_w_counts_exacth[h][v],s);printf("%s",s);printf("\"");}printf("]");}printf("]}\n");
    return 0;
}
