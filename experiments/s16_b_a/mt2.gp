\\ mt2.gp -- Mazur-Tate element at prime level l (good reduction) on rank-2 curves:
\\ order of vanishing (A1) and leading term in I^2/I^3 against the tame height regulator (A2),
\\ see research/TRACK_B.md target (a) and research/s16/TRACK_B_A.md.  Exact arithmetic only.
\\ Variables set before reading: INFILE, NLO, NHI; optional LMAX (default 600), QS, ONLY, XCHK.
iferr(default(nbthreads,1),e,);
if(type(LMAX)=="t_POL", LMAX=600);
if(type(QS)=="t_POL", QS=[5,7,11,13]);
if(type(ONLY)=="t_POL", ONLY=0);
if(type(XCHK)=="t_POL", XCHK=0);   \\ XCHK=B: also compute o*P exactly when o<=B and compare with the recurrence

getbasis(E,reg)=
{ my(v,G,R);
  v=ellrank(E); G=v[4];
  if(#G<2, v=ellrank(E,2); G=v[4]);
  if(#G!=2, return(0));
  G=ellsaturation(E,G,200);
  R=matdet(ellheightmatrix(E,G));
  [G, abs(R/reg-1)];
}

\\ is the affine rational point P singular modulo p ?
issing(E,P,p)=
{ my(x=P[1],y=P[2]);
  if(denominator(x)%p==0, return(0));
  ((3*x^2+2*E.a2*x+E.a4-E.a1*y)%p==0) && ((2*y+E.a1*x+E.a3)%p==0);
}

\\ smallest c>=1 with c*P nonsingular modulo every bad prime; returns [c, c*P]
goodmult(E,P,bad)=
{ my(c=1,Q=P,ok);
  while(1,
    ok=1; for(i=1,#bad, if(issing(E,Q,bad[i]), ok=0; break));
    if(ok, return([c,Q]));
    c++; Q=elladd(E,Q,P); if(c>400, error("goodmult")));
}

\\ Q=(A/d^2,B/d^3) everywhere nonsingular, l good, l not dividing d, n = order of Q mod l, n>=3.
\\ returns alpha/beta mod l for n*Q=(alpha/D^2,beta/D^3), via the division-polynomial recurrence mod l.
edsab(E,Q,l,n)=
{ my(d=sqrtint(denominator(Q[1])),A=Mod(Q[1]*d^2,l),B=Mod(Q[2]*d^3,l),dd=Mod(d,l));
  my(a1=E.a1,a3=E.a3,b2=E.b2,b4=E.b4,b6=E.b6,b8=E.b8,ps=vector(n+3),p2,i,num,den);
  \\ ps[k+1] = psihat_k
  ps[1]=Mod(0,l); ps[2]=Mod(1,l);
  p2=2*B+a1*A*dd+a3*dd^3; ps[3]=p2;
  ps[4]=3*A^4+b2*A^3*dd^2+3*b4*A^2*dd^4+3*b6*A*dd^6+b8*dd^8;
  ps[5]=p2*(2*A^6+b2*A^5*dd^2+5*b4*A^4*dd^4+10*b6*A^3*dd^6+10*b8*A^2*dd^8+(b2*b8-b4*b6)*A*dd^10+(b4*b8-b6^2)*dd^12);
  if(p2==0, error("edsab: psi2=0"));
  for(k=5,n+2,
    i=k\2;
    if(k%2, ps[k+1]=ps[i+3]*ps[i+1]^3-ps[i]*ps[i+2]^3,
            ps[k+1]=ps[i+1]*(ps[i+3]*ps[i]^2-ps[i-1]*ps[i+2]^2)/p2));
  if(ps[n+1]!=0, error("edsab: psi_n nonzero"));
  num=-ps[n]*ps[n+2]*2*p2;
  den=ps[n+3]*ps[n]^2-ps[n-1]*ps[n+2]^2;
  num/den;
}

\\ exact alpha/beta mod l for R in the kernel of reduction mod l
abexact(R,l)= Mod(numerator(R[1]),l)/Mod(numerator(R[2]),l);

\\ tame quadratic function: W=[c,Q] from goodmult for a point P.  returns [h mod qk (or -1 if c*o not prime to q), o]
\\ with h(P) = (c*o)^-2 * log_g( alpha/beta of o*c*P ), o the order of c*P modulo l.
XBAD=0;
tameh(E,El,W,l,g)=
{ my(c=W[1],Q=W[2],d,o,v,w);
  d=sqrtint(denominator(Q[1]));
  if(d%l==0, o=1; v=abexact(Q,l),
    o=ellorder(El,[Mod(Q[1],l),Mod(Q[2],l)]);
    if(o<=2, v=abexact(ellmul(E,Q,o),l),
      v=edsab(E,Q,l,o);
      if(o<=XCHK, w=abexact(ellmul(E,Q,o),l); if(w!=v && w!=-v, XBAD++; print("XBAD|",l,"|",o,"|",Q)))));
  [znlog(v,g), c*o];
}

docurve(v)=
{ my(N=v[1],cls=v[2],E=ellinit(v[3]),tors=v[4],tam=v[5],reg=v[6],sha=v[7]);
  my(M,xpm,B,G,regerr,t0,bad,W,El,g,mu,lg,nl,al,h,hq,den,k,qk,t,x,S,fl,ok,cl,sg);
  t0=getabstime();
  if(elltors(E)[1]!=tors, print("C|",N,"|",cls,"|torsmismatch"); return);
  bad=factor(N)[,1]~;
  if(prod(i=1,#bad,elllocalred(E,bad[i])[4])!=tam, print("C|",N,"|",cls,"|tammismatch"); return);
  cl=lcm(vector(#bad,i,elllocalred(E,bad[i])[4]));
  B=getbasis(E,reg);
  if(B===0, print("C|",N,"|",cls,"|nobasis"); return);
  G=B[1]; regerr=B[2];
  if(regerr>1e-10, print("C|",N,"|",cls,"|regmismatch|",regerr); return);
  [M,xpm]=msfromell(E,1);
  W=[goodmult(E,G[1],bad),goodmult(E,G[2],bad),goodmult(E,elladd(E,G[1],G[2]),bad),goodmult(E,ellsub(E,G[1],G[2]),bad)];
  sg=sign(E.disc);
  print("C|",N,"|",cls,"|ok|basis=",G,"|regerr=",precision(regerr,9),"|c=",[W[1][1],W[2][1],W[3][1],W[4][1]],"|lcmc=",cl,"|tors=",tors,"|tam=",tam,"|sha=",sha,"|sgdisc=",sg,"|mu0=",mseval(M,xpm,[0,oo]),"|setup_ms=",getabstime()-t0);
  forprime(l=7,LMAX,
    if(N%l==0, next);
    ok=0; for(i=1,#QS, if((l-1)%QS[i]==0, ok=1)); if(!ok, next);
    El=ellinit(E,l); al=ellap(E,l); nl=l+1-al; g=znprimroot(l);
    mu=vector((l-1)\2,a,mseval(M,xpm,[a/l,oo]));
    lg=vector((l-1)\2,a,znlog(Mod(a,l),g));
    h=vector(4,i,tameh(E,El,W[i],l,g));
    for(i=1,#QS,
      my(q=QS[i]);
      if((l-1)%q, next);
      k=valuation(l-1,q); qk=q^k;
      fl="";
      if(N%q==0, fl=concat(fl,"N"));
      if(tors%q==0, fl=concat(fl,"T"));
      if(tam%q==0, fl=concat(fl,"C"));
      if(sha%q==0, fl=concat(fl,"S"));
      if(nl%q==0, fl=concat(fl,"L"));
      t=[sum(a=1,#mu,mu[a]), sum(a=1,#mu,mu[a]*lg[a]), sum(a=1,#mu,mu[a]*binomial(lg[a],2))];
      den=0; for(j=1,3, if(denominator(t[j])%q==0, den=1));
      if(den, print("I|",N,"|",cls,"|",l,"|",q,"|",k,"|",al,"|",fl,"|den|",t); next);
      t=lift(Mod(t,qk));
      hq=vector(4,j, if(gcd(h[j][2],q)>1, -1, lift(Mod(h[j][1],qk)/h[j][2]^2)));
      print("I|",N,"|",cls,"|",l,"|",q,"|",k,"|",al,"|",fl,"|ok|",t,"|",hq,"|",vector(4,j,h[j][2]))));
  print("E|",N,"|",cls,"|ms=",getabstime()-t0,"|xbad=",XBAD);
}

{
  my(lines=readstr(INFILE),v);
  for(i=1,#lines,
    v=eval(lines[i]);
    if(v[1]<NLO || v[1]>=NHI, next);
    if(ONLY!=0 && Str(v[1],".",v[2])!=ONLY, next);
    iferr(docurve(v), e, print("C|",v[1],"|",v[2],"|error|",e)));
  print("END|",NLO,"|",NHI);
}
