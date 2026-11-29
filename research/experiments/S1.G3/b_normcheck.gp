\\ calibration of (g,g)=N L(Sym^2 g,2)/(8 Pi^3) at the control levels against deg(phi)||omega||^2/(8 Pi^2) (Manin constant 1)
default(realprecision,38); default(parisizemax,"2G");
MSYM=4000; FAC=vector(MSYM,m,factor(m));
sym2an(av)={ my(n=MSYM,res=vector(n)); res[1]=1;
  for(m=2,n, my(f=FAC[m],c=1);
    for(i=1,#f~, my(p=f[i,1],e=f[i,2],ap=av[p]);
      if(p==N, next);
      my(c1=ap^2-p,c2=p*(ap^2-p),c3=p^3,u=vector(e+1)); u[1]=1;
      for(j=1,e, u[j+1]=c1*u[j] - if(j>=2,c2*u[j-1],0) + if(j>=3,c3*u[j-2],0));
      c*=u[e+1]);
    res[m]=c); res};
pet(Lg)={ my(S=lfuncreate([sym2an(lfunan(Lg,MSYM)),0,[0,0,1],3,N^2,1])); N*lfun(S,2)/(8*Pi^3)};
{ foreach([[17,[[1,-1,1,-1,-14]]],[37,[[0,0,1,-1,0],[0,1,1,-23,-50]]]],NL, N=NL[1]; mf=mfinit([N,2],0); B=mfeigenbasis(mf);
  for(j=1,#B, Lg=lfunmf(mf,B[j]); p=pet(Lg); ap=lfunan(Lg,30);
    foreach(NL[2],lab, E=ellinit(lab); if(ellan(E,30)==ap,
      nrm2=2*abs(imag(conj(E.omega[1])*E.omega[2]));
      q=ellmoddegree(E)*nrm2/(8*Pi^2);
      print("N=",N," curve ",lab," root number ",Lg[6],"  (g,g) via Sym2 = ",p,"  deg*||w||^2/(8pi^2) = ",q,"  deg=",ellmoddegree(E),"  diff=",p-q)))))}
