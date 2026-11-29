\\ d2_test.gp -- two-prime modular-symbol sums on rank-2 curves: statements D0, D1, D2
\\ of research/TRACK_B.md, target (d).  Exact arithmetic only.
\\ Variables expected (set on the command line before reading this file):
\\   INFILE (string), NLO, NHI (conductor range NLO <= N < NHI), QS (vector of primes q),
\\   optional: KMAX, MCAP, SCAP, LMAX, ONLY (class label "N.cls" or 0)
\\ stack: the wrapper passes -D parisizemax (changing parisize here would abort the read)
iferr(default(nbthreads,1),e,);
if(type(KMAX)=="t_POL", KMAX=6);
if(type(MCAP)=="t_POL", MCAP=10^6);       \\ bound on l1*l2 for a pair
if(type(SCAP)=="t_POL", SCAP=2500000);    \\ bound on the sum of l_i*l_j over the pairs used
if(type(LMAX)=="t_POL", LMAX=3000);       \\ search range for admissible primes
if(type(ONLY)=="t_POL", ONLY=0);
if(type(TEND)=="t_POL", TEND=0);        \\ optional absolute stop time (unix seconds): no new curve is started after it
if(type(TLIM)=="t_POL", TLIM=0);        \\ optional wall limit in seconds: no new curve is started after it

\\ sufficient test for surjectivity of the mod-q representation (q >= 5):
\\ three Frobenius elements excluding normalisers of Cartan subgroups, Borel subgroups and
\\ exceptional images.  Returns 1 if proved surjective by primes below 3000, else 0.
surjtest(E,N,q)=
{ my(c1=0,c2=0,c3=0,ap,d,u);
  forprime(l=2,3000,
    if((N*q)%l==0, next);
    ap=ellap(E,l);
    if(ap%q,
      d=kronecker(ap^2-4*l,q);
      if(d==1,c1=1); if(d==-1,c2=1);
      u=Mod(ap^2,q)/l;
      if(u!=1 && u!=2 && u!=4 && u^2-3*u+1!=0, c3=1));
    if(c1&&c2&&c3, return(1)));
  0;
}

\\ saturated basis, checked against the tabulated regulator
getbasis(E,reg)=
{ my(v,G,R);
  v=ellrank(E); G=v[4];
  if(#G<2, v=ellrank(E,2); G=v[4]);
  if(#G!=2, return(0));
  G=ellsaturation(E,G,200);
  R=matdet(ellheightmatrix(E,G));
  [G, abs(R/reg-1)];
}

admis(E,N,q)=
{ my(L=List(),nl);
  forprime(l=2,LMAX,
    if(l%q!=1 || N%l==0, next);
    nl=l+1-ellap(E,l);
    if(nl%q==0 && nl%(q^2)!=0, listput(L,l)));
  Vec(L);
}

\\ largest k <= KMAX such that the first k admissible primes respect MCAP and SCAP
choosek(A)=
{ my(k=min(KMAX,#A),s);
  while(k>=2,
    s=sum(i=1,k,sum(j=i+1,k,A[i]*A[j]));
    if(A[k-1]*A[k]<=MCAP && s<=SCAP, break);
    k--);
  k;
}

\\ phi_l(P_i) in Z/q for the two basis points, followed by exploratory data for D3:
\\ t(T_l), (n_l/q) mod q, ((l-1)/q) mod q
phis(E,G,l,q)=
{ my(El=ellinit(E,l), nl=ellcard(El), g=ellgenerators(El), o, T, r=vector(2), P, Q);
  o=ellorder(El,g[1]); T=ellmul(El,g[1],o/q);
  for(i=1,2,
    P=G[i];
    if(denominator(P[1])%l==0, r[i]=0,
      Q=ellmul(El,[Mod(P[1],l),Mod(P[2],l)],nl/q);
      r[i]=if(#Q<2,0,elllog(El,Q,T,q))));
  concat(r,[tateself(El,T,q,l),(nl/q)%q,((l-1)/q)%q]);
}

\\ exploratory (D3): t(T) in Z/q with  <T,T>^((l-1)/q) = g_l^(t*(l-1)/q) for the Tate pairing <,> (values modulo q-th powers), g_l = znprimroot(l);
\\ the self-pairing is computed as <T,T+R>/<T,R> for two random R (must agree), else -1.
tateself(El,T,q,l)=
{ my(R,e=vector(2),gl=znprimroot(l));
  iferr(
    for(u=1,2,
      R=random(El);
      e[u]=(elltatepairing(El,T,elladd(El,T,R),q)/elltatepairing(El,T,R,q))^((l-1)/q));
    if(e[1]!=e[2], return(-1));
    (znlog(e[1],gl)\((l-1)/q))%q,
  err, -1);
}

logtab(l,q)=
{ my(g=lift(znprimroot(l)), t=vector(l-1), x=1);
  for(e=0,l-2, t[x]=e%q; x=x*g%l);
  t;
}

\\ sum over 1 <= a <= (l-1)/2 of mu(a/l) log_l(a)   (rational number)
onesum(M,xpm,l,t)=
{ my(s=0,w);
  for(a=1,(l-1)\2, w=t[a]; if(w, s+=w*mseval(M,xpm,[a/l,oo])));
  s;
}

\\ sum over 1 <= a < l1*l2/2, gcd(a,l1*l2)=1 of mu(a/(l1 l2)) log_l1(a) log_l2(a)   (rational)
twosum(M,xpm,l1,l2,t1,t2,q)=
{ my(s=0,w,r1,r2,m=l1*l2);
  for(a=1,(m-1)\2,
    r1=a%l1; if(!r1,next);
    r2=a%l2; if(!r2,next);
    w=(t1[r1]*t2[r2])%q;
    if(w, s+=w*mseval(M,xpm,[a/m,oo])));
  s;
}

\\ multiplicative model log Delta_ij = gamma + x_i + x_j in Z/(q-1) on the given edges.
\\ returns [solvable, log10 of the chance probability]
modelcheck(k,edges,q)=
{ my(m=#edges,A,b,gq,d,img,sol);
  if(m==0, return([1,0.]));
  A=matrix(m,k+1); b=vectorv(m); gq=znprimroot(q);
  for(e=1,m, A[e,1]=1; A[e,1+edges[e][1]]=1; A[e,1+edges[e][2]]=1; b[e]=znlog(Mod(edges[e][3],q),gq));
  sol=matsolvemod(A,q-1,b);
  d=matsnf(A);      \\ elementary divisors (zeros included)
  img=prod(i=1,#d,if(d[i]==0,1,(q-1)/gcd(q-1,d[i])));
  [if(sol===0,0,1), log(img)/log(10)-m*log(q-1)/log(10)];
}

docurve(v)=
{ my(N=v[1],cls=v[2],E=ellinit(v[3]),tors=v[4],tam=v[5],reg=v[6],sha=v[7]);
  my(M,xpm,B,G,regerr,t0);
  t0=getabstime();
  B=getbasis(E,reg);
  if(B===0, print("R|",N,"|",cls,"|0|nobasis"); return);
  G=B[1]; regerr=B[2];
  if(regerr>1e-10, print("R|",N,"|",cls,"|0|regmismatch|",regerr); return);
  [M,xpm]=msfromell(E,1);
  print("C|",N,"|",cls,"|basis=",G,"|regerr=",precision(regerr,9),"|setup_ms=",getabstime()-t0);
  for(iq=1,#QS, doq(N,cls,E,M,xpm,G,tors,tam,sha,QS[iq]));
}

doq(N,cls,E,M,xpm,G,tors,tam,sha,q)=
{ my(t0=getabstime(),fl="",A,k,L,T,PH,D0,pairs,den=0,s,dl,dt,Dl,edges,nq=0,nqf=0,d1f=0,d0f=0,mc,x,y,z,qf=List(),qrk=0,qrf=0);
  if(N%q==0, print("R|",N,"|",cls,"|",q,"|skip:q|N"); return);
  if(tors%q==0, fl=concat(fl,"T"));
  if(tam%q==0, fl=concat(fl,"C"));
  if(sha%q==0, fl=concat(fl,"S"));
  if(!surjtest(E,N,q), fl=concat(fl,"G"));
  A=admis(E,N,q); k=choosek(A);
  if(k<4, print("R|",N,"|",cls,"|",q,"|drop:k<4|",fl,"|adm=",if(#A>8,A[1..8],A)); return);
  L=A[1..k];
  T=vector(k,i,logtab(L[i],q));
  PH=vector(k,i,phis(E,G,L[i],q));
  D0=vector(k); 
  for(i=1,k, s=onesum(M,xpm,L[i],T[i]); if(denominator(s)%q==0, den=1; D0[i]=-1, D0[i]=lift(Mod(s,q)); if(D0[i],d0f++)));
  pairs=List(); edges=List(); Dl=matrix(k,k);
  for(i=1,k,for(j=i+1,k,
    s=twosum(M,xpm,L[i],L[j],T[i],T[j],q);
    if(denominator(s)%q==0, den=1; dl=-1, dl=lift(Mod(s,q)));
    dt=(PH[i][1]*PH[j][2]-PH[i][2]*PH[j][1])%q;
    listput(pairs,[i,j,dl,dt]);
    if(dl>=0,
      if((dl==0)!=(dt==0), d1f++);
      if(dt, Dl[i,j]=lift(Mod(dl,q)/dt^2); Dl[j,i]=Dl[i,j]; if(dl, listput(edges,[i,j,Dl[i,j]]))))));
  if(den, print("R|",N,"|",cls,"|",q,"|den|",fl,"|",L,"|",PH,"|",D0,"|",Vec(pairs)); return);
  \\ quadruple identities: all six determinants nonzero
  forsubset([k,4],S,
    my(a=S[1],b=S[2],c=S[3],d=S[4],ok=1);
    my(P6=[[a,b],[a,c],[a,d],[b,c],[b,d],[c,d]]);
    for(e=1,6, my(i=P6[e][1],j=P6[e][2]); for(u=1,#pairs, if(pairs[u][1]==i&&pairs[u][2]==j&&pairs[u][4]==0, ok=0)));
    if(!ok, next);
    nq++;
    x=(Dl[a,b]*Dl[c,d])%q; y=(Dl[a,c]*Dl[b,d])%q; z=(Dl[a,d]*Dl[b,c])%q;
    if(x!=y || x!=z || x==0, nqf++; listput(qf,[a,b,c,d,x,y,z]));
    \\ weaker statement: quadratic characters only
    if(x && y && z, qrk++; if(kronecker(x,q)!=kronecker(y,q) || kronecker(x,q)!=kronecker(z,q), qrf++)));
  mc=modelcheck(k,Vec(edges),q);
  print("R|",N,"|",cls,"|",q,"|ok|",fl,"|",L,"|",PH,"|",D0,"|",Vec(pairs),"|nq=",nq,"|nqfail=",nqf,"|d0fail=",d0f,"|d1fail=",d1f,"|model=",mc[1],"|lp=",precision(mc[2],9),"|qr=",qrk,"/",qrf,"|fails=",Vec(qf),"|tate=",vector(k,i,PH[i][3]),"|ncof=",vector(k,i,PH[i][4]),"|lcof=",vector(k,i,PH[i][5]),"|ms=",getabstime()-t0);
}

{
  my(lines=readstr(INFILE),v);
  for(i=1,#lines,
    v=eval(lines[i]);
    if(v[1]<NLO || v[1]>=NHI, next);
    if(ONLY!=0 && Str(v[1],".",v[2])!=ONLY, next);
    if(TEND && getwalltime()>1000*TEND, print("STOP|end time before ",v[1],v[2]); break);
    if(TLIM && getabstime()>1000*TLIM, print("STOP|time limit before ",v[1],v[2]); break);
    iferr(docurve(v), e, print("R|",v[1],"|",v[2],"|0|error|",e)));
  print("END|",NLO,"|",NHI);
}
