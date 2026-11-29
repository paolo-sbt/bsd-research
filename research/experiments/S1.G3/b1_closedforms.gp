\\ B1 side check: closed forms of lambda_1, lambda_2 (S1.G4 Section 1) against the series definition of P_m(tau). Needs N, DD.
default(realprecision,38); default(parisizemax,"2G");
dl=-DD; sd=sqrt(dl);
Ls=lfuncreate(DD);
Lser=lfun(Ls,1+t+O(t^4));
zs=zeta(2+t+O(t^4));
zl=deriv(zs)/zs; \\ zeta'/zeta(2+t)
Ll=deriv(Lser)/Lser; \\ L'/L (1+t)
Pser(m)={ my(c=2*Pi*sd*(N+1)/N^2);
  c*exp(t*log(dl/(4*Pi*N))+O(t^4))*(m*sumdiv(m,d,d^(-1)*exp(-2*t*log(d)+O(t^4))))*subst(Lser,t,2*t)*gamma(1+2*t+O(t^4))/(zeta(2+2*t+O(t^4))*gamma(2+t+O(t^4))*(1-N^(-2)*exp(-2*t*log(N)+O(t^4))))};
{ foreach([1,2,3,6,10,12],m, if(gcd(m,N)!=1,next);
  P=Pser(m); P0=polcoef(P,0); l1=polcoef(P,1)/P0; l2=2*polcoef(P,2)/P0-l1^2;
  s1=sigma(m); s1p=sumdiv(m,d,d*log(d)); 
  \\ d^2/dtau^2 log sigma_{-1-2tau}(m) at 0 : 4*(sum d^-1 log^2 d /sum d^-1 - (sum d^-1 log d/sum d^-1)^2)
  a0=sumdiv(m,d,1/d); a1=sumdiv(m,d,log(d)/d); a2=sumdiv(m,d,log(d)^2/d);
  ls2=4*(a2/a0-(a1/a0)^2);
  L1v=polcoef(Lser,0); Lp=polcoef(Ll,0); Lpp=polcoef(Ll,1); \\ L'/L(1), (L'/L)'(1)
  zlv=polcoef(zl,0); zlp=polcoef(zl,1);
  cl1=log(dl/(4*Pi*N))-2*log(m)+2*s1p/s1+2*Lp-Euler-1-2*zlv-2*log(N)/(N^2-1);
  cl2=ls2+4*Lpp+Pi^2/2+1-4*zlp+4*N^2*log(N)^2/(N^2-1)^2;
  print("N=",N," D=",DD," m=",m,"  lambda1 series-closed=",l1-cl1,"  lambda2 series-closed=",l2-cl2)) }
