\\ A3 library: spectral coefficients for level 389, weight 2, K=Q(sqrt D).
\\ (g,g) = N L(Sym^2 g,2)/(8 Pi^3)  [prime level; checked on 389a1 against modular degree, see a3_normcheck.gp]
N=389;
MSYM=13000; FAC=vector(MSYM,m,factor(m));
sym2an(av)={ \\ first MSYM Dirichlet coefficients of Sym^2 from a_k (vector av of length >= MSYM); true local factor at N is 1/(1-x)
  my(n=MSYM,res=vector(n));
  res[1]=1;
  for(m=2,n,
    my(f=FAC[m],c=1);
    for(i=1,#f~,
      my(p=f[i,1],e=f[i,2],ap=av[p]);
      if(p==N, next);
      my(c1=ap^2-p,c2=p*(ap^2-p),c3=p^3,u=vector(e+1));
      u[1]=1;
      for(j=1,e, u[j+1]=c1*u[j] - if(j>=2,c2*u[j-1],0) + if(j>=3,c3*u[j-2],0));
      c*=u[e+1]);
    res[m]=c);
  res};
mkSym2(Lg)=lfuncreate([sym2an(lfunan(Lg,MSYM)),0,[0,0,1],3,N^2,1]);
\\ Petersson norm of an embedded eigenform
pet(Lg)={ my(S=mkSym2(Lg)); N*lfun(S,2)/(8*Pi^3)};
\\ twisted L-function with explicit root number
twL(Lg,d)={ my(Lt=lfuntwist(Lg,d)); Lt[6]=Lg[6]*kronecker(d,-N); Lt};
\\ Lambda series at s=1+t: returns [Lambda(1),Lambda'(1),Lambda''(1)] and (g,g)
lamser(Lg,d)={ my(Lt=twL(Lg,d),A,B,pref,t='t,la);
  A=lfun(Lg,1+t+O(t^3)); B=lfun(Lt,1+t+O(t^3));
  pref=N*abs(d)/(4*Pi^2)*exp(t*(log(N*abs(d))-2*log(2*Pi))+O(t^3))*gamma(1+t+O(t^3))^2;
  la=pref*A*B; [polcoef(la,0),polcoef(la,1),2*polcoef(la,2)]};
