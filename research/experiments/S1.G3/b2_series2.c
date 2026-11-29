// Segmented version of b2_series.c (same definitions), for large X.
// usage: b2_series2 N delta m X CHKSTEP sigma1,sigma2,...   -> lines "PS X S1" and "SG X sigma S_sigma" every CHKSTEP.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static long D;
static int eps_small(long p){
  if(p==2){ long r=((D%8)+8)%8; return (r==1||r==7)?1:-1; }
  long a=((D%p)+p)%p; if(a==0) return 0;
  u64 res=1, b=a, e=(p-1)/2; while(e){ if(e&1) res=(res*b)%p; b=(b*b)%p; e>>=1; }
  return res==1?1:-1;
}
static int jacobi(long a, u64 n){
  a%= (long)n; if(a<0) a+=n; int r=1; u64 aa=a, nn=n;
  while(aa){ while(!(aa&1)){ aa>>=1; if((nn&7)==3||(nn&7)==5) r=-r; }
    u64 t=aa; aa=nn; nn=t; if((aa&3)==3&&(nn&3)==3) r=-r; aa%=nn; }
  return nn==1?r:0;
}
static double theta(double x, double sig){
  double tau=1.0/(1.0+x), lt=log(tau), s=0, pw=exp((sig+1)*lt);
  for(int k=0;k<200000;k++){ double term=pw/(sig+k+1); s+=term; if(term<1e-18*s && k>2) break; pw*=tau; }
  return s;
}
#define B 4194304L
int main(int argc,char**argv){
  long N=atol(argv[1]); long delta=atol(argv[2]); D=-delta; long m=atol(argv[3]); long X=atol(argv[4]); long CH=atol(argv[5]);
  int nsig=0; double sg[64]; { char*s=strdup(argv[6]); for(char*t=strtok(s,",");t;t=strtok(NULL,",")) sg[nsig++]=atof(t); }
  u64 kmax=(u64)m*delta+(u64)X*N; long plim=(long)sqrt((double)kmax)+2;
  char *comp=calloc(plim+1,1); long *pr=malloc(sizeof(long)*(plim/2+10)); int np=0;
  for(long p=2;p<=plim;p++){ if(comp[p]) continue; pr[np++]=p; for(long j=p*p;j<=plim;j+=p) comp[j]=1; }
  int *ep=malloc(np*sizeof(int)); long *n0=malloc(np*sizeof(long));
  for(int i=0;i<np;i++){ long p=pr[i]; ep[i]=(p==delta)?0:eps_small(p);
    if(p==N){ n0[i]=-1; continue; }
    long b=N%p, ex=p-2, res=1; while(ex>0){ if(ex&1) res=res*b%p; b=b*b%p; ex>>=1; }
    n0[i]=(long)(((u64)(p-(m*delta)%p)%p)*res%p); }
  u64 *rem=malloc(B*sizeof(u64)); int *rv=malloc(B*sizeof(int)); unsigned *rm2=malloc(B*sizeof(unsigned));
  int *Zc=malloc(B*sizeof(int)); int *Ac=malloc(B*sizeof(int)); double *G=malloc(B*sizeof(double));
  long *pz=malloc(B*sizeof(long)); int *vz=malloc(B*sizeof(int));
  double S1=0,c1=0; double sum[64], cm[64]; for(int j=0;j<nsig;j++){sum[j]=0;cm[j]=0;}
  double cc=(double)N/((double)m*delta), ld=log((double)delta);
  long nextck=CH;
  for(long lo=1; lo<=X; lo+=B){
    long hi=lo+B-1; if(hi>X) hi=X; long len=hi-lo+1;
    for(long i=0;i<len;i++){ rm2[i]=(unsigned)(lo+i); rem[i]=(u64)m*delta+(u64)(lo+i)*N; rv[i]=1; Zc[i]=0; Ac[i]=0; G[i]=1; pz[i]=0; vz[i]=0; }
    for(int ip=0;ip<np;ip++){ long p=pr[ip];
      // tau1 factorisation of n in [lo,hi]
      if(p*p<=hi || 1){
        long first=((lo+p-1)/p)*p;
        for(long n=first;n<=hi;n+=p){ long i=n-lo; unsigned q=rm2[i]; int v=0; while(q%p==0){q/=p;v++;} rm2[i]=q;
          if(p==delta) Ac[i]=v; else if(ep[ip]==1) G[i]*=(v+1); else if(v&1){ Zc[i]++; pz[i]=p; vz[i]=v; } }
      }
      // r sieve
      if(n0[ip]>=0){
        long r0=n0[ip]; long first=lo+((r0-lo)%p+p)%p; // smallest n>=lo with n=r0 mod p
        for(long n=first;n<=hi;n+=p){ long i=n-lo; int v=0; u64 c=rem[i]; while(c%p==0){c/=p;v++;} rem[i]=c;
          if(ep[ip]==1) rv[i]*=(v+1); else if(ep[ip]==-1){ if(v&1) rv[i]=0; } }
      }
    }
    for(long i=0;i<len;i++){
      long n=lo+i;
      // leftover primes
      if(rm2[i]>1){ int e=jacobi(D,rm2[i]); if(e==1) G[i]*=2; else { Zc[i]++; pz[i]=rm2[i]; vz[i]=1; } }
      if(rv[i]!=0 && rem[i]>1){ int e=jacobi(D,rem[i]); if(e==-1) rv[i]=0; else rv[i]*=2; }
      double t=0;
      if(Ac[i]==0){ if(Zc[i]==1) t=(vz[i]+1)*G[i]*log((double)pz[i]); }
      else { if(Zc[i]==0) t=2.0*Ac[i]*G[i]*ld; else if(Zc[i]==1) t=2.0*(vz[i]+1)*G[i]*log((double)pz[i]); }
      if(rv[i]!=0 && t!=0){
        double w=(double)rv[i]*t;
        { double tt=S1+w; if(fabs(S1)>=fabs(w)) c1+=(S1-tt)+w; else c1+=(w-tt)+S1; S1=tt; }
        double x=cc*n;
        for(int j=0;j<nsig;j++){ double y=w*theta(x,sg[j]); double tt=sum[j]+y;
          if(fabs(sum[j])>=fabs(y)) cm[j]+=(sum[j]-tt)+y; else cm[j]+=(y-tt)+sum[j]; sum[j]=tt; }
      }
      if(n==nextck){ printf("PS %ld %.17g\n",n,S1+c1); for(int j=0;j<nsig;j++) printf("SG %ld %.10g %.17g\n",n,sg[j],sum[j]+cm[j]); nextck+=CH; }
    }
  }
  return 0;
}
