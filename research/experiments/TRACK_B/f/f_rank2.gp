\\ Track B (f), statement F2 (rank 2), with an independent recomputation of D0/D1/D2 of section (d).
\\ Usage (cwd bsd-research):
\\   read("research/experiments/TRACK_B/f/f_rank2.gp"); run2(infile,i0,i1,qlist,outfile,tmax_s,thard_s,K,CAP)
\\ Lines:
\\  C N class relerr tors tam sha basis
\\  L N class q l nl g u phi1 phi2 delta(l) F0 al bcheck      (one per admissible prime; delta(l) is the D0 number)
\\  P N class q l1 l2 delta det ratio rhsB                    (ratio=delta/(u1 u2 det^2), -1 if a side is 0; rhsB = basis-free form)
\\  S N class q status nprimes npairs nnonzero nzero_ok nbad c2 nquad quadfail d0fail d1fail
read("research/experiments/TRACK_B/f/f_common.gp");

delta1(M,xpm,l,T)=
{ my(s=0);
  for(a=1,(l-1)/2, if(T[a], s+=mseval(M,xpm,[a/l,oo])*T[a]));
  s }

delta2(M,xpm,l1,l2,T1,T2)=
{ my(s=0,MM=l1*l2,r1,r2,w);
  for(a=1,(MM-1)\2,
    r1=a%l1; if(!r1,next); r2=a%l2; if(!r2,next);
    w=T1[r1]*T2[r2]; if(!w,next);
    s+=mseval(M,xpm,[a/MM,oo])*w);
  s }

run2(infile,i0,i1,qlist,outfile,tmax=45,thard=100,K=5,CAP=10^6,L=20000)=
{ my(V=readvec(infile),t0=getwalltime(),el,X,N,E,r,G,ms,M,xpm,q,st,A,n,l,nl,gT,El,Gl,Tl,P1,P2,Q1,Q2,
     gg,TT,uu,ph,d0,dl,dt,d,dd,rhs,rhsB,rat,c,np,nnz,nz,nbad,nq,qf,d0f,d1f,b11,b12,b22,bc,done=i0-1,part,D);
  el=(()->(getwalltime()-t0)/1000.);
  for(i=i0,min(i1,#V),
    if(el()>tmax, break);
    X=V[i]; N=X[1]; E=ellinit(X[3]);
    r=satbasis(E,2,X[7]);
    if(r==0||r[2]>1e-10, write(outfile,"C ",N," ",X[2]," NOBASIS"); done=i; next);
    G=r[1];
    write(outfile,"C ",N," ",X[2]," ",precision(r[2],1)," ",X[5]," ",X[6]," ",round(X[8])," ",G);
    ms=msfromell(E,1); M=ms[1]; xpm=ms[2];
    for(j=1,#qlist, q=qlist[j];
      st="ok";
      if(N%q==0, st="hyp_N");
      if(X[5]%q==0, st="hyp_tors");
      if(X[6]%q==0, st="hyp_tam");
      if(round(X[8])%q==0, st="hyp_sha");
      if(st=="ok" && !surjq(E,N,q), st="hyp_surj");
      A=admis(E,N,q,K,L); n=#A;
      gg=vector(n); TT=vector(n); uu=vector(n); ph=matrix(n,2); d0f=0;
      for(k=1,n, l=A[k][1]; nl=A[k][2];
        gT=logtab(l,q); gg[k]=gT[1]; TT[k]=gT[2];
        El=ellinit(X[3],l);
        until(Tl!=[0], Gl=random(El); Tl=ellmul(El,Gl,nl/q));
        P1=redpt(G[1],l); P2=redpt(G[2],l);
        Q1=ellmul(El,P1,nl/q); Q2=ellmul(El,P2,nl/q);
        ph[k,1]=if(Q1==[0],0,elllog(El,Q1,Tl,q)); ph[k,2]=if(Q2==[0],0,elllog(El,Q2,Tl,q));
        uu[k]=tatelog(El,Tl,Gl,q,gg[k],l);
        \\ covariance check: basis-free pairings against u*phi*phi
        b11=tatelog(El,Q1,P1,q,gg[k],l); b12=tatelog(El,Q1,P2,q,gg[k],l); b22=tatelog(El,Q2,P2,q,gg[k],l);
        bc=(b11==uu[k]*ph[k,1]^2%q)&&(b12==uu[k]*ph[k,1]*ph[k,2]%q)&&(b22==uu[k]*ph[k,2]^2%q)&&(b12==tatelog(El,Q2,P1,q,gg[k],l))&&(uu[k]!=0);
        d0=iferr(rmod(delta1(M,xpm,l,TT[k]),q),err,-2);
        if(d0!=0, d0f++);
        write(outfile,"L ",N," ",X[2]," ",q," ",l," ",nl," ",gg[k]," ",uu[k]," ",ph[k,1]," ",ph[k,2]," ",d0," ",((l-1)%(q^2)==0)," ",ellap(E,l)," ",bc));
      dl=matrix(n,n,a,b,-1); dt=matrix(n,n,a,b,-1);
      c=-1; np=0; nnz=0; nz=0; nbad=0; d1f=0; part=0;
      for(k1=1,n, for(k2=k1+1,n,
        if(A[k1][1]*A[k2][1]>CAP, next);
        if(el()>thard, part=1; next);
        d=iferr(rmod(delta2(M,xpm,A[k1][1],A[k2][1],TT[k1],TT[k2]),q),err,-2);
        if(d==-2, write(outfile,"X denominator ",N," ",X[2]," ",q," ",A[k1][1]," ",A[k2][1]); next);
        dd=(ph[k1,1]*ph[k2,2]-ph[k1,2]*ph[k2,1])%q;
        dl[k1,k2]=d; dt[k1,k2]=dd; dl[k2,k1]=d; dt[k2,k1]=dd;
        rhs=uu[k1]*uu[k2]*dd^2%q;
        b11=uu[k1]*ph[k1,1]^2; b12=uu[k1]*ph[k1,1]*ph[k1,2]; b22=uu[k1]*ph[k1,2]^2;
        rhsB=(b11*uu[k2]*ph[k2,2]^2-2*b12*uu[k2]*ph[k2,1]*ph[k2,2]+b22*uu[k2]*ph[k2,1]^2)%q;
        np++;
        if((d==0)!=(dd==0), d1f++);
        if(rhs==0||d==0,
          rat=-1; if(rhs==0&&d==0, nz++, nbad++),
          rat=lift(Mod(d,q)/rhs); nnz++;
          if(c==-1, c=rat, if(rat!=c, nbad++)));
        write(outfile,"P ",N," ",X[2]," ",q," ",A[k1][1]," ",A[k2][1]," ",d," ",dd," ",rat," ",rhsB)));
      \\ D2 parameter-free identities on quadruples with six computed pairs and nonzero determinants
      nq=0; qf=0;
      D=((a,b)->Mod(dl[a,b],q)/dt[a,b]^2);
      forsubset([n,4],s,
        my(a=s[1],b=s[2],cc=s[3],e=s[4],okq=1);
        foreach([[a,b],[cc,e],[a,cc],[b,e],[a,e],[b,cc]],pr, if(dl[pr[1],pr[2]]<0||dt[pr[1],pr[2]]==0, okq=0));
        if(okq, nq++;
          if(D(a,b)*D(cc,e)!=D(a,cc)*D(b,e)||D(a,b)*D(cc,e)!=D(a,e)*D(b,cc), qf++)));
      write(outfile,"S ",N," ",X[2]," ",q," ",if(part,Str(st,"_partial"),st)," ",n," ",np," ",nnz," ",nz," ",nbad," ",c," ",nq," ",qf," ",d0f," ",d1f));
    done=i);
  write(outfile,"E ",i0," ",done);
  print("done ",i0," ",done," of ",#V," time_s ",el());
}
