\\ Track B (g): F1/F3 on rank-1 classes with Sha_an > 1, modular symbols computed numerically
\\ (no modular-symbol space is built). One thread. Paths relative to the session folder.
\\ Usage (cwd bsd-research): read("research/experiments/TRACK_B/g/g_num.gp"); runG(infile,i0,i1,qlist,outfile,tmax_s)
\\ Input line: [N, class, ainvs, rank, tors, tam, reg, sha_an]  (number-1 curve of the class)
\\ Lines written:
\\   C N class relerr tors tam sha comp rootno gen
\\   A N class q l nmax maxden maxdev          (numerical recognition of the symbols [a/l]^+, a=1..(l-1)/2)
\\   I N class q l nl delta rhs ratio F0 al    (same meaning as in TRACK_B/f)
\\   S N class q status nitems nnonzero nzero_ok nbad c1 candWith candWithout
\\      (candWith = (comp/2) Tam Sha/tors^2 mod q, candWithout = (comp/2) Tam/tors^2 mod q, -1 if undefined)
\\ Method for [r]^+, r = a/l, l prime not dividing N, w = root number:
\\   [r]^+ = -(1/om) Re sum_{n>=1} (a_n/n) exp(-2 Pi n/(l sqrt N)) ( e(n a/l) + w e(n y/l) ),  y = -(N a)^(-1) mod l,
\\ om = E.omega[1] (real period lattice generator; the normalisation is checked against the exact symbols of
\\ TRACK_B/f on classes of small conductor, file calib.txt). The sum is cut at n <= BB*l*sqrt(N) (tail < 1e-12),
\\ and each value is replaced by the rational with denominator <= 400 nearest to it; the distance is recorded
\\ (A lines) and the item is rejected (line R) when it exceeds 1e-7.
read("research/experiments/TRACK_B/f/f_common.gp");
default(realprecision,19);
BB=4.6;
GA1=60; GA2=100;  \\ time limits (s) of the two generator searches

numsym(N,w,l,an,om)=
{ my(sq=sqrt(N*1.),nmax=ceil(BB*l*sq),x=exp(-2*Pi/(l*sq)),pw=1.,S=vector(l,i,0.),h=(l-1)/2,ct,U,C,y,ninv,i);
  for(n=1,nmax, pw*=x; i=n%l+1; S[i]+=an[n]*pw/n);
  ct=vector(l,k,cos(2*Pi*(k-1)/l));
  U=vector(h,c,S[c+1]+S[l-c+1]);
  C=vector(h,a, S[1]+sum(c=1,h,U[c]*ct[(c*a)%l+1]));
  ninv=Mod(-N,l)^(-1);
  vector(h,a, y=lift(ninv/a); if(y>h,y=l-y); -(C[a]+w*C[y])/om) }

\\ rational recognition; returns [vector of rationals, max denominator, max distance]
recog(v)=
{ my(r,md=1,mx=0.,d);
  r=vector(#v,a, bestappr(v[a],400));
  for(a=1,#v, d=abs(v[a]-r[a]); if(d>mx,mx=d); if(denominator(r[a])>md, md=denominator(r[a])));
  [r,md,mx] }

getgen(E,reg)=
{ my(r,P,G,re);
  r=alarm(GA1,satbasis(E,1,reg));
  if(type(r)=="t_VEC", return(r));
  P=alarm(GA2,ellheegner(E));
  if(type(P)!="t_VEC", return(0));
  G=ellsaturation(E,[P],200);
  re=abs(ellheight(E,G[1])/reg-1);
  [G,re] }

runG(infile,i0,i1,qlist,outfile,tmax=100,K=8,L=20000,ncap=4000000)=
{ my(V=readvec(infile),t0=getwalltime(),X,N,E,r,G,P,w,om,comp,q,A,AA,l,nl,gT,g,T,El,Pl,d,rhs,rat,c,nit,nnz,nz,nbad,st,done=i0-1,rep,lmax,lcap,an,v,R,s,cw,cwo,base,sha);
  for(i=i0,min(i1,#V),
    if((getwalltime()-t0)/1000.>tmax, break);
    X=V[i]; N=X[1]; E=ellinit(X[3]); sha=round(X[8]);
    r=getgen(E,X[7]);
    if(r==0||r[2]>1e-10, write(outfile,"C ",N," ",X[2]," NOBASIS"); done=i; next);
    G=r[1]; P=G[1];
    w=ellrootno(E); om=E.omega[1]; comp=if(E.disc>0,2,1);
    write(outfile,"C ",N," ",X[2]," ",precision(r[2],1)," ",X[5]," ",X[6]," ",sha," ",comp," ",w," ",P);
    lcap=floor(ncap/(BB*sqrt(N*1.)));
    AA=vector(#qlist,j,admis(E,N,qlist[j],K,min(L,lcap)));
    lmax=0; for(j=1,#AA, for(k=1,#AA[j], lmax=max(lmax,AA[j][k][1])));
    if(lmax==0, for(j=1,#qlist, write(outfile,"S ",N," ",X[2]," ",qlist[j]," noprime 0 0 0 0 -1 -1 -1")); done=i; next);
    an=ellan(E,ceil(BB*lmax*sqrt(N*1.))+1);
    for(j=1,#qlist, q=qlist[j];
      st="ok";
      if(N%q==0, st="hyp_N");
      if(X[5]%q==0, st="hyp_tors");
      if(X[6]%q==0, st="hyp_tam");
      if(sha%q==0, st="hyp_sha");
      if(st=="ok" && !surjq(E,N,q), st="hyp_surj");
      if(X[5]%q==0, cw=-1; cwo=-1,
        base=Mod(comp,q)/2*X[6]/X[5]^2; cw=lift(base*sha); cwo=lift(base));
      A=AA[j];
      c=-1; nit=0; nnz=0; nz=0; nbad=0;
      for(k=1,#A, l=A[k][1]; nl=A[k][2];
        if((getwalltime()-t0)/1000.>tmax+600, break);
        gT=logtab(l,q); g=gT[1]; T=gT[2];
        v=numsym(N,w,l,an,om); R=recog(v);
        write(outfile,"A ",N," ",X[2]," ",q," ",l," ",ceil(BB*l*sqrt(N*1.))," ",R[2]," ",precision(R[3],1));
        if(R[3]>1e-7, write(outfile,"R recognition ",N," ",X[2]," ",q," ",l); next);
        s=sum(a=1,(l-1)/2, R[1][a]*T[a]);
        d=iferr(rmod(s,q),err,-2);
        if(d==-2, write(outfile,"X denominator ",N," ",X[2]," ",q," ",l); next);
        El=ellinit(X[3],l); Pl=redpt(P,l);
        rhs=tatelog(El,ellmul(El,Pl,nl/q),Pl,q,g,l);
        rep=tatelog(El,ellmul(El,Pl,nl/q),Pl,q,g,l);
        if(rep!=rhs, write(outfile,"W pairing-not-reproducible ",N," ",X[2]," ",q," ",l));
        nit++;
        if(rhs==0||d==0,
          rat=-1; if(rhs==0&&d==0, nz++, nbad++),
          rat=lift(Mod(d,q)/rhs); nnz++;
          if(c==-1, c=rat, if(rat!=c, nbad++)));
        write(outfile,"I ",N," ",X[2]," ",q," ",l," ",nl," ",d," ",rhs," ",rat," ",((l-1)%(q^2)==0)," ",ellap(E,l)));
      write(outfile,"S ",N," ",X[2]," ",q," ",st," ",nit," ",nnz," ",nz," ",nbad," ",c," ",cw," ",cwo));
    done=i);
  write(outfile,"E ",i0," ",done);
  print("done ",i0," ",done," of ",#V," time_s ",(getwalltime()-t0)/1000.);
}
