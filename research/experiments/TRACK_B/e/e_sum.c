/* e_sum.c - sums of plus modular symbols over a mod M, sorted by the product of
   discrete logarithms modulo q.  Reads the table file written by e_run.gp.
   usage: e_sum TABLE [full|half] [MCAP]   (subsets with M > MCAP are skipped)
   For every subset S of the primes with 1 <= #S <= 3 and M = prod(S) prints
     SUM k l.. M=<M> mode=<half|full> cnt=<terms> S=<S_1 .. S_{q-1}>
   where S_c = sum of D*mu(a/M) over 1 <= a < M/2 (half) or 1 <= a < M (full, only the
   smallest triple, pair and all singles), gcd(a,M)=1, prod_{l in S} log_l(a) = c mod q.
   mu(a/M) = -( {oo->0} + sum_k F(q_k : s_k q_{k-1}) ), continued fraction of a/M. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef int64_t i64;
static i64 N, D; static int q, np, ndv; static i64 nF;
static i64 L[16], gen[16]; static i64 *F; static unsigned char *lg[16];
static int32_t *offs_c, *ng_c, *u_c; static i64 F0, Mcap=0;
static i64 gcd64(i64 a, i64 b){ while(b){ i64 t=a%b; a=b; b=t; } return a<0?-a:a; }
static i64 inv64(i64 a, i64 m){ i64 r0=m,r1=a%m,s0=0,s1=1; while(r1){ i64 t=r0/r1,x=r0-t*r1; r0=r1;r1=x; x=s0-t*s1; s0=s1;s1=x; } return ((s0%m)+m)%m; }
static inline i64 Fval(i64 c, i64 d){ return F[offs_c[c] + (d*(i64)u_c[c]) % ng_c[c]]; }
static i64 mu(i64 a, i64 M){
  i64 x=M, y=a, qp=0, qc=1, s=F0; int odd=1;
  while(y){ i64 t=x/y, r=x-t*y; i64 qn=((t%N)*qc+qp)%N;
    i64 d = odd ? qc : (qc? N-qc : 0);
    s += Fval(qn,d); qp=qc; qc=qn; x=y; y=r; odd=!odd; }
  return -s;
}
static void runsum(int k, int *ix, int full){
  i64 M=1; for(int i=0;i<k;i++) M*=L[ix[i]];
  if(Mcap && M>Mcap) return;
  i64 S[64]={0}, cnt=0; i64 r[3]={0,0,0};
  i64 top = full ? M-1 : (M-1)/2;
  for(i64 a=1;a<=top;a++){
    int ok=1, c=1;
    for(int i=0;i<k;i++){ if(++r[i]==L[ix[i]]) r[i]=0; if(!r[i]) ok=0; }
    if(!ok) continue;
    for(int i=0;i<k;i++) c=(c*lg[ix[i]][r[i]])%q;
    if(!c) continue;
    S[c]+=mu(a,M); cnt++;
  }
  printf("SUM %d",k); for(int i=0;i<k;i++) printf(" %lld",(long long)L[ix[i]]);
  printf(" M=%lld mode=%s cnt=%lld S=",(long long)M, full?"full":"half",(long long)cnt);
  for(int c=1;c<q;c++) printf("%lld%s",(long long)S[c], c<q-1?",":"\n");
  fflush(stdout);
}
int main(int argc, char **argv){
  if(argc<2){ fprintf(stderr,"usage: e_sum TABLE [full]\n"); return 2; }
  int wantfull = argc>2 && argv[2][0]=='f';
  if(argc>3) Mcap=atoll(argv[3]);
  FILE *f=fopen(argv[1],"r"); if(!f){ perror("table"); return 2; }
  long long a,b,c;
  if(fscanf(f,"%lld %d %d %lld %d %lld",&a,&q,&np,&b,&ndv,&c)!=6) return 3;
  N=a; D=b; nF=c;
  for(int i=0;i<np;i++){ if(fscanf(f,"%lld %lld",&a,&b)!=2) return 3; L[i]=a; gen[i]=b; }
  i64 *dv=malloc(ndv*sizeof(i64)), *off=malloc(ndv*sizeof(i64));
  for(int i=0;i<ndv;i++){ if(fscanf(f,"%lld %lld",&a,&b)!=2) return 3; dv[i]=a; off[i]=b; }
  F=malloc(nF*sizeof(i64));
  for(i64 i=0;i<nF;i++){ if(fscanf(f,"%lld",&a)!=1) return 3; F[i]=a; }
  offs_c=malloc(N*sizeof(int32_t)); ng_c=malloc(N*sizeof(int32_t)); u_c=malloc(N*sizeof(int32_t));
  for(i64 cc=0;cc<N;cc++){ i64 g=cc?gcd64(cc,N):N, ng=N/g; int k=-1;
    for(int i=0;i<ndv;i++) if(dv[i]==g) k=i;
    if(k<0) return 4;
    offs_c[cc]=(int32_t)off[k]; ng_c[cc]=(int32_t)ng; u_c[cc]= ng>1 ? (int32_t)inv64((cc/g)%ng,ng) : 0; }
  F0=Fval(1,0);
  for(int i=0;i<np;i++){ i64 l=L[i]; lg[i]=malloc(l); i64 x=1;
    for(i64 e=0;e<l-1;e++){ lg[i][x]=(unsigned char)(e%q); x=(x*gen[i])%l; } lg[i][0]=0; }
  int ns; if(fscanf(f,"%d",&ns)!=1) return 3; int okc=0;
  for(int i=0;i<ns;i++){ if(fscanf(f,"%lld %lld %lld",&a,&b,&c)!=3) return 3; if(mu(a,b)==c) okc++; else printf("SPOTBAD a=%lld M=%lld gp=%lld c=%lld\n",a,b,c,(long long)mu(a,b)); }
  printf("SPOT ok=%d of=%d\n",okc,ns); fclose(f);
  int ix[3];
  for(int i=0;i<np;i++){ ix[0]=i; runsum(1,ix,0); runsum(1,ix,1); }
  for(int i=0;i<np;i++) for(int j=i+1;j<np;j++){ ix[0]=i; ix[1]=j; runsum(2,ix,0); if(i==0&&j==1) runsum(2,ix,1); }
  for(int i=0;i<np;i++) for(int j=i+1;j<np;j++) for(int k=j+1;k<np;k++){ ix[0]=i; ix[1]=j; ix[2]=k;
    if(wantfull && i==0&&j==1&&k==2) runsum(3,ix,1);
    runsum(3,ix,0); }
  return 0;
}
