\\ A2: targets of C2.a on 389a1. Usage: gp -q a2_targets.gp  (precision set by variable PREC, default 38)

default(realprecision,PREC); default(nbthreads,1);
E=ellinit([0,1,1,-2,0]); P1=[-1,1]; P2=[0,0];
\\ rationality test: height = max(|num|,|den|) < 10^4, agreement 10^-30
rat(x,H=10^4)={my(r=bestappr(x,H),e=abs(x-r)); [r, e, (e<10^-30) && (max(abs(numerator(r)),denominator(r))<H)]};
\\ periods
Omega(F)=if(F.disc>0,2*F.omega[1],F.omega[1]);   \\ int_{F(R)}|omega|, Neron differential of the minimal model
cov(F)=abs(imag(conj(F.omega[1])*F.omega[2]));
sqpow2(r)={my(g=factor(r),a=1);
  for(i=1,#g~,if(g[i,2]%2,a=0));
  if(a,Str("perfect rational square, sqrt=",sqrtint(numerator(r))/sqrtint(denominator(r))),"not a square (odd exponents at primes: ",[g[i,1]|i<-[1..#g~],g[i,2]%2],")")};
{
print("PREC=",PREC);
print("E=389a1 conductor ",ellglobalred(E)[1],"  Delta sign ",sign(E.disc));
print("on curve: ",ellisoncurve(E,P1),ellisoncurve(E,P2),"  analytic rank: ",ellanalyticrank(E)[1]);
H=ellheightmatrix(E,[P1,P2]); RegQ=matdet(H);
print("height matrix (BSD normalisation): ",H); print("Reg_Q=",RegQ,"   (tabulated 0.15246017794314...)");
print("torsion: ",elltors(E)[1],"  Tamagawa/global c: ",ellglobalred(E)[3]);
S=ellsaturation(E,[P1,P2],1000); print("saturation of <P1,P2> at p<=1000, basis returned: ",S,"  Reg of that basis=",matdet(ellheightmatrix(E,S)),"  => index of <P1,P2> in it = ",sqrtint(floor(RegQ/matdet(ellheightmatrix(E,S))+1/2)));
OmE=Omega(E); covE=cov(E); nrm2=2*covE;
print("Omega_E=",OmE,"  covol=",covE,"  ||omega_E||^2=2*covol=",nrm2);
L2=lfun(E,1,2); print("L(E,1)=",lfun(E,1)," L'(E,1)=",lfun(E,1,1)," L''(E,1)=",L2);
sE=L2/(2*OmE*RegQ); print("s_E=L''/(2 Omega Reg)=",sE,"  ",rat(sE));
foreach([-43,-163,-15,-23,-47,-3,-8],d,
  print("---- D=",d,"  kronecker(D,389)=",kronecker(d,389));
  ED=ellinit(ellminimalmodel(elltwist(E,d)));
  cond=ellglobalred(ED)[1]; LD=lfun(ED,1); LD1=lfun(ED,1,1);
  ar=ellanalyticrank(ED);
  u=if(d==-3,3,1); K=quadclassunit(d); 
  print("h(K)=",K.no,"  u=",u,"  cond(E^D)=",cond,"  L(E^D,1)=",LD,"  L'(E^D,1)=",LD1,"  analytic rank E^D=",ar[1]);
  if(abs(LD)<10^-20, print("  L''(E^D,1)=",lfun(ED,1,2),"  L'''(E^D,1)=",lfun(ED,1,3)); print("  L(E^D,1)=0 numerically; ord of vanishing of L(E,s)L(E^D,s) at 1 = 2+",ar[1]," = ",2+ar[1]); next);
  OmD=Omega(ED); tD=LD/OmD;
  [T,Tg]=[elltors(ED)[1],0]; cD=ellglobalred(ED)[3];
  r=rat(tD); 
  print("Omega_{E^D}=",OmD,"  t_D=",tD,"  ",r);
  print("  torsion order |T|=",T," tors struct ",elltors(ED)[2],"  global Tamagawa product c=",cD,"  => Sha_pred = t_D*T^2/c = ",r[1]*T^2/cD);
  piD=OmE*OmD*sqrt(abs(d))/nrm2; print("pi_D=",piD,"  ",rat(piD));
  RK=4*RegQ;
  Q=L2*LD*u^2*sqrt(abs(d))/(2*nrm2*RK);
  print("Q(D)=",Q,"  ",rat(Q));
  print("  Q - s_E t_D pi_D u^2/4 = ",Q-sE*tD*piD*u^2/4);
  rq=rat(Q); print("  Q(D) square test: ",sqpow2(rq[1]),"   (Q rational: ",rq[3],")");
  print("  s_E rational: ",rat(sE)[3]," t_D rational: ",r[3]," pi_D rational: ",rat(piD)[3]);
);
}
