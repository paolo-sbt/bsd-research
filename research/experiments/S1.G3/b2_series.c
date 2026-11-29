// B2 series: for given N, delta (D=-delta), m, X, computes
//  PS lines: partial sums S1(X')=sum_{n<=X'} r(m*delta+n*N) tau1(n) at X'=k*STEP
//  SG lines: for each sigma in list and checkpoint X': sum_{n<=X'} r tau1 Theta_sigma(x_n), x_n = n N/(m delta)
// Theta_sigma(x)=int_0^{1/(1+x)} t^sigma/(1-t) dt = sum_{k>=0} tau^{sigma+k+1}/(sigma+k+1), tau=1/(1+x).
// usage: b2_series N delta m X STEP chk1,chk2,... sigma1,sigma2,...
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64;
static long D; // negative discriminant
static int eps_small(long p){ // kronecker(D,p) for prime p
  if(p==2){ long r=((D%8)+8)%8; return (r==1||r==7)?1:-1; }
  long a=((D%p)+p)%p; if(a==0) return 0;
  // Euler criterion
  u64 res=1, b=a, e=(p-1)/2; while(e){ if(e&1) res=(res*b)%p; b=(b*b)%p; e>>=1; }
  return res==1?1:-1;
}
static int jacobi(long a, u64 n){ // n odd positive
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
int main(int argc,char**argv){
  long N=atol(argv[1]); long delta=atol(argv[2]); D=-delta; long m=atol(argv[3]); long X=atol(argv[4]); long STEP=atol(argv[5]);
  int nchk=0; long chk[64]; { char*s=strdup(argv[6]); for(char*t=strtok(s,",");t;t=strtok(NULL,",")) chk[nchk++]=atol(t); }
  int nsig=0; double sg[64]; { char*s=strdup(argv[7]); for(char*t=strtok(s,",");t;t=strtok(NULL,",")) sg[nsig++]=atof(t); }
  // tau1(n) for n<=X by spf sieve
  int *spf=calloc(X+1,sizeof(int)); for(long i=2;i<=X;i++) if(!spf[i]){ for(long j=i;j<=X;j+=i) if(!spf[j]) spf[j]=i; }
  double *tau1=calloc(X+1,sizeof(double));
  double ld=log((double)delta);
  for(long n=1;n<=X;n++){
    long q=n; int a=0; int Z=0; double G=1; long pz=0; int vz=0;
    while(q>1){ long p=spf[q]; int v=0; while(q%p==0){q/=p;v++;}
      if(p==delta){ a=v; continue; }
      int e=eps_small(p);
      if(e==1) G*= (v+1); else if(v&1){ Z++; pz=p; vz=v; } }
    double t=0;
    if(a==0){ if(Z==1) t=(vz+1)*G*log((double)pz); }
    else { if(Z==0) t=2.0*a*G*ld; else if(Z==1) t=2.0*(vz+1)*G*log((double)pz); }
    tau1[n]=t;
  }
  free(spf);
  // r(m delta + n N), n=1..X by AP sieve
  u64 *cof=malloc((X+1)*sizeof(u64)); int *rv=malloc((X+1)*sizeof(int));
  for(long n=1;n<=X;n++){ cof[n]=(u64)m*delta+(u64)n*N; rv[n]=1; }
  u64 kmax=(u64)m*delta+(u64)X*N; long plim=(long)sqrt((double)kmax)+2;
  char *comp=calloc(plim+1,1);
  for(long p=2;p<=plim;p++){ if(comp[p]) continue; for(long j=p*p;j<=plim;j+=p) comp[j]=1;
    if(p==N) continue;
    int e=(p==delta)?0:eps_small(p);
    // n0 = -m delta N^{-1} mod p
    long Nm=N%p, inv=1; { long b=Nm, ex=p-2; long res=1; while(ex>0){ if(ex&1) res=res*b%p; b=b*b%p; ex>>=1; } inv=res; }
    long n0=(long)(((u64)(p - (m*delta)%p)%p) * inv % p);
    long n=n0; if(n==0) n=p;
    for(;n<=X;n+=p){ int v=0; u64 c=cof[n]; while(c%p==0){c/=p;v++;} cof[n]=c;
      if(e==1) rv[n]*=(v+1); else if(e==-1){ if(v&1) rv[n]=0; } }
  }
  for(long n=1;n<=X;n++){ if(rv[n]!=0 && cof[n]>1){ int e=jacobi(D,cof[n]); if(e==-1) rv[n]=0; else if(e==1) rv[n]*=2; } }
  free(cof);
  // sums with Neumaier compensation
  double S1=0,c1=0; double sum[64], comp_[64]; for(int j=0;j<nsig;j++){sum[j]=0;comp_[j]=0;}
  double cc=(double)N/((double)m*delta);
  int ic=0;
  for(long n=1;n<=X;n++){
    if(rv[n]!=0 && tau1[n]!=0){
      double w=(double)rv[n]*tau1[n];
      { double t=S1+w; if(fabs(S1)>=fabs(w)) c1+=(S1-t)+w; else c1+=(w-t)+S1; S1=t; }
      double x=cc*n;
      for(int j=0;j<nsig;j++){
        double th=theta(x,sg[j]); double y=w*th; double t=sum[j]+y;
        if(fabs(sum[j])>=fabs(y)) comp_[j]+=(sum[j]-t)+y; else comp_[j]+=(y-t)+sum[j]; sum[j]=t; }
    }
    if(n%STEP==0) printf("PS %ld %.17g\n",n,S1+c1);
    if(ic<nchk && n==chk[ic]){ for(int j=0;j<nsig;j++) printf("SG %ld %.10g %.17g\n",n,sg[j],sum[j]+comp_[j]); ic++; }
  }
  return 0;
}
