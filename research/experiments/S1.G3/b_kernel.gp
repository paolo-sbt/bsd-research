\\ B0, B1: kernel side of K0, K2 at prime level N, discriminant DD (h=u=1). Needs N, DD, SPEC (file with lines "m b0 b2"), OUT.
default(realprecision,38); default(nbthreads,1); default(parisizemax,"2G");
dl=-DD; sd=sqrt(dl);
eps(n)=kronecker(DD,n);
r(k)=sumdiv(k,d,eps(d));
Tk(n,k)=sumdiv(n,d,eps(d)*(log(n)-2*log(d))^k);
\\ tau_k as in Section 1 of S1.G4.md
tau(n,k)={ my(a=valuation(n,dl),np=n/dl^a,e,T0,T1,T2);
  if(a==0, return(Tk(n,k)));
  e=eps(np); T0=Tk(np,0); T1=Tk(np,1); T2=Tk(np,2);
  if(k==0, return((1+e)*T0));
  if(k==1, return((1-e)*T1+(1+e)*a*T0*log(dl)));
  (1+e)*(T2+a^2*T0*log(dl)^2)+2*(1-e)*a*T1*log(dl)};
kappa(x)=2*(Pi^2/6+polylog(2,1-x)+log(x)^2/2);
Ls=lfuncreate(DD);
Lser=lfun(Ls,1+t+O(t^3)); \\ series of L(1+t,eps)
{ L1=polcoef(Lser,0); L1p=polcoef(Lser,1); L1pp=2*polcoef(Lser,2); }
ellser(m)=gamma(1+t+O(t^3))^2*subst(Lser,t,2*t)*exp(t*log(N*dl/(4*Pi^2*m))+O(t^3));
ell2(m)=2*polcoef(ellser(m),2);
ell2closed(m)=L1*((log(N*dl/(4*Pi^2*m))-2*Euler+2*L1p/L1)^2+Pi^2/3+4*(L1pp/L1-(L1p/L1)^2));
sig(m,w)=sumdiv(m,d,d^w);
Pser(m)={ my(c=2*Pi*sd*(N+1)/N^2); 
  c*exp(t*log(dl/(4*Pi*N))+O(t^3))*(m*sumdiv(m,d,d^(-1)*exp(-2*t*log(d)+O(t^3))))*subst(Lser,t,2*t)*gamma(1+2*t+O(t^3))/(zeta(2+2*t+O(t^3))*gamma(2+t+O(t^3))*(1-N^(-2)*exp(-2*t*log(N)+O(t^3))))};
{
spec=apply(x->eval(Str("[",strjoin(strsplit(x," "),","),"]")),readstr(SPEC)); \\ rows [m,b0,b2]
sm=Map(); for(i=1,#spec, mapput(sm,spec[i][1],[spec[i][2],spec[i][3]]));
maxe=0; maxcl=0;
for(m=1,40, if(gcd(m,N)!=1, next);
  my(bb=mapget(sm,m),b0=bb[1],b2=bb[2],P=Pser(m),P0,P1,P2,fin2,fin0,ks,rho,k0rhs,lam1,lam2,l2,l2c,sg);
  P0=polcoef(P,0); P1=polcoef(P,1); P2=2*polcoef(P,2);
  \\ finite sums
  fin0=0; fin2=0; ks=0;
  for(n=1,(m*dl-1)\N, my(rr=r(m*dl-n*N)); if(rr==0,next);
    fin0+=rr*tau(n,0); fin2+=rr*tau(n,2); ks+=rr*tau(n,0)*kappa(n*N/(m*dl)));
  k0rhs=r(m)+fin0-12/(N-1)*sig(m,1);
  maxe=max(maxe,abs(b0/(2*N*sd)-k0rhs));
  \\ B1 data
  l2=ell2(m); l2c=ell2closed(m);
  maxcl=max(maxcl,abs(l2-l2c));
  my(Ffin=2*N*sd*(sd/Pi*r(m)*l2+fin2));
  rho=(b2-Ffin)/(2*N*sd)-ks+P2;
  write(OUT,m," ",b0/(2*N*sd)," ",k0rhs," ",l2," ",sd/Pi*r(m)*l2+fin2," ",ks," ",P0," ",P1," ",P2," ",rho," ",b2/(2*N*sd));
  print("m=",m," B0 diff=",b0/(2*N*sd)-k0rhs,"  P(0)-12s1/(N-1)=",P0-12*sig(m,1)/(N-1)," rho=",rho));
print("B0: max_m |b0/(2N sqrt(delta)) - rhs| = ",maxe,"   max |ell''(0) series - closed form| = ",maxcl);
}
