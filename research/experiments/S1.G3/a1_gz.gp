\\ A1: Gross-Zagier constants on 37a1 (y^2+y=x^3-x, P=(0,0))
default(realprecision,38); default(nbthreads,1);
E=ellinit([0,0,1,-1,0]); P=[0,0];
Lp=ellanalyticrank(E)[2];
Om=if(E.disc>0,2*E.omega[1],E.omega[1]);
print("ellheight(P)=",ellheight(E,P),"  L'(E,1)/Omega=",Lp/Om,"  => ellheight is the BSD-normalised height (hhat_Q)");
area=abs(imag(conj(E.omega[1])*E.omega[2]));
nrm2=2*area;
print("covolume=",area,"  ||omega||^2=int|omega^conj(omega)|=2*covolume=",nrm2);
hK=2*ellheight(E,P);
{
foreach([-7,-11,-3],d,
  ED=ellinit(ellminimalmodel(elltwist(E,d)));
  LD=lfun(ED,1); ar=ellanalyticrank(ED);
  u=if(d==-3,3,1);
  x=Lp*LD*u^2*sqrt(abs(d))/(nrm2*hK);
  print("D=",d,"  kronecker(D,37)=",kronecker(d,37),"  L(E^D,1)=",LD,"  analytic rank E^D=",ar[1]);
  print("   x_D=",x);
  print("   bestappr(x_D,10^6)=",bestappr(x,10^6),"   err=",x-bestappr(x,10^6));
  s=sqrt(x); print("   sqrt(x_D)=",s,"  bestappr=",bestappr(s,10^6),"  err=",s-bestappr(s,10^6));
);
}
