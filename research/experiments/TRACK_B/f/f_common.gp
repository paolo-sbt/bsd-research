\\ Track B (f): common functions. One thread. Paths relative to the session folder.
\\ Input line: [N, class, ainvs, rank, tors, tam, reg, sha_an]  (number-1 curve of the class)
default(nbthreads,1);

\\ Sufficient test for surjectivity of the mod-q representation, q >= 5 (three Frobenius witnesses;
\\ zywina2015surj Prop 6.3(ii), sufficiency direction, which rests on the subgroup classification of GL_2(F_q)).
\\ Returns 1 if certified, 0 if no certificate found with good primes p <= B.
surjq(E,N,q,B=3000)=
{ my(f1=0,f2=0,f3=0,t,d,D,u,k);
  forprime(p=2,B,
    if(N%p==0||p==q,next);
    t=ellap(E,p)%q; d=p%q; if(t==0,next);
    D=(t^2-4*d)%q;
    if(D!=0, k=kronecker(D,q); if(k==1,f1=1,f2=1));
    u=lift(Mod(t,q)^2/d);
    if(u!=1&&u!=2&&u!=4&&(u^2-3*u+1)%q!=0, f3=1);
    if(f1&&f2&&f3,return(1)));
  0 }

\\ table of log_l(a) mod q, a=1..l-1, base g=znprimroot(l)
logtab(l,q)=
{ my(g=lift(znprimroot(l)),T=vectorsmall(l-1),x=1);
  for(k=0,l-2, T[x]=k%q; x=x*g%l);
  [g,T] }

\\ reduction of a rational point modulo l (point at infinity if l divides a denominator)
redpt(P,l)= if(P==[0]||denominator(P[1])%l==0, [0], [Mod(P[1],l),Mod(P[2],l)]);

\\ value mod q of a rational x (error if q divides the denominator)
rmod(x,q)= if(denominator(x)%q==0, error("q divides a denominator of a modular symbol sum"), lift(Mod(x,q)));

\\ saturated basis: ellrank + ellsaturation, checked against the regulator column (rel. error < 1e-10)
\\ returns [G, relerr] or 0
satbasis(E,r,reg)=
{ my(v,G,R,re);
  v=ellrank(E); G=v[4];
  if(#G<r, v=ellrank(E,2); G=v[4]);
  if(#G<r, return(0));
  G=ellsaturation(E,G,200);
  R=matdet(ellheightmatrix(E,G)); re=abs(R/reg-1);
  if(re>1e-10, G=ellsaturation(E,G,3000); R=matdet(ellheightmatrix(E,G)); re=abs(R/reg-1));
  [G,re] }

\\ first K admissible primes l<=L for (E,N,q): l does not divide N, l=1 mod q, q exactly divides n_l
admis(E,N,q,K,L)=
{ my(v=List(),nl);
  forprimestep(l=q+1,L,Mod(1,q),
    if(N%l==0,next);
    nl=l+1-ellap(E,l);
    if(nl%q==0&&nl%(q^2)!=0, listput(v,[l,nl]); if(#v>=K,break)));
  Vec(v) }

\\ znlog of the non-reduced Tate pairing class, reduced mod q
tatelog(El,T,Q,q,g,l)=
{ my(w);
  if(T==[0]||Q==[0],return(0));
  w=elltatepairing(El,T,Q,q);
  znlog(w,Mod(g,l))%q }
