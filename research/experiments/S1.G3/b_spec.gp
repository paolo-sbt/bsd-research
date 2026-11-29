\\ B (S1.G3): spectral coefficients b0, b2 at prime level N, discriminant DD, m<=40.
\\ set before reading: N, DD, OUT   (needs realprecision >= 38)
default(realprecision,38); default(nbthreads,1); default(parisizemax,"2G");
MSYM=4000; FAC=vector(MSYM,m,factor(m));
sym2an(av)={ my(n=MSYM,res=vector(n)); res[1]=1;
  for(m=2,n, my(f=FAC[m],c=1);
    for(i=1,#f~, my(p=f[i,1],e=f[i,2],ap=av[p]);
      if(p==N, next);
      my(c1=ap^2-p,c2=p*(ap^2-p),c3=p^3,u=vector(e+1)); u[1]=1;
      for(j=1,e, u[j+1]=c1*u[j] - if(j>=2,c2*u[j-1],0) + if(j>=3,c3*u[j-2],0));
      c*=u[e+1]);
    res[m]=c); res};
mkSym2(Lg)=lfuncreate([sym2an(lfunan(Lg,MSYM)),0,[0,0,1],3,N^2,1]);
pet(Lg)={ my(S=mkSym2(Lg)); N*lfun(S,2)/(8*Pi^3)};
twL(Lg,d)={ my(Lt=lfuntwist(Lg,d)); Lt[6]=Lg[6]*kronecker(d,-N); Lt};
lamser(Lg,d)={ my(Lt=twL(Lg,d),A,B,pref,t='t,la);
  A=lfun(Lg,1+t+O(t^3)); B=lfun(Lt,1+t+O(t^3));
  pref=N*abs(d)/(4*Pi^2)*exp(t*(log(N*abs(d))-2*log(2*Pi))+O(t^3))*gamma(1+t+O(t^3))^2;
  la=pref*A*B; [polcoef(la,0),polcoef(la,1),2*polcoef(la,2)]};
{
print("N=",N," D=",DD," isprime(N)=",isprime(N)," eps(N)=",kronecker(DD,N)," isprime(delta)=",isprime(-DD)," h=",quadclassunit(DD).no);
mf=mfinit([N,2],0); B=mfeigenbasis(mf);
print("dim S2=",mfdim(mf));
b0=vector(40); b2=vector(40); b1max=0; cnt=0;
for(j=1,#B, my(Ls=lfunmf(mf,B[j])); if(type(Ls[1][1])!="t_VEC", Ls=[Ls]);
  for(i=1,#Ls, my(Lg=Ls[i],an=lfunan(Lg,40),pg,la,w);
    pg=pet(Lg); la=lamser(Lg,DD); w=Lg[6]; cnt++;
    print("form ",j,".",i," root number ",w," (g,g)=",pg," Lambda,Lambda',Lambda''=",la);
    b1max=max(b1max,abs(la[2]));
    for(m=1,40, b0[m]+=la[1]*an[m]/pg; b2[m]+=la[3]*an[m]/pg)));
print("forms=",cnt," max|Lambda'|=",b1max);
for(m=1,40, write(OUT,m," ",b0[m]," ",b2[m]));
}
