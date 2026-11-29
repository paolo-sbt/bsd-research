\\ Track B (f), statement F1 (rank 1). Usage (from the session folder, cwd bsd-research):
\\   read("research/experiments/TRACK_B/f/f_rank1.gp"); run1(infile,i0,i1,qlist,outfile,tmax_s)
\\ One line per item:  I N class q l nl delta rhs ratio F0 al
\\ one line per (E,q):  S N class q status nitems nnonzero nzero_ok nbad c1   (c1=-1 when no nonzero item)
\\ one line per curve:  C N class relerr tors tam sha gen
read("research/experiments/TRACK_B/f/f_common.gp");

delta1(M,xpm,l,T)=
{ my(s=0);
  for(a=1,(l-1)/2, if(T[a], s+=mseval(M,xpm,[a/l,oo])*T[a]));
  s }

run1(infile,i0,i1,qlist,outfile,tmax=95,K=12,L=20000)=
{ my(V=readvec(infile),t0=getwalltime(),X,N,E,r,G,P,ms,M,xpm,q,A,l,nl,gT,g,T,El,Pl,d,rhs,rat,c,nit,nnz,nz,nbad,st,done=i0-1,rep);
  for(i=i0,min(i1,#V),
    if((getwalltime()-t0)/1000.>tmax, break);
    X=V[i]; N=X[1]; E=ellinit(X[3]);
    r=satbasis(E,1,X[7]);
    if(r==0||r[2]>1e-10, write(outfile,"C ",N," ",X[2]," NOBASIS"); done=i; next);
    G=r[1]; P=G[1];
    write(outfile,"C ",N," ",X[2]," ",precision(r[2],1)," ",X[5]," ",X[6]," ",round(X[8])," ",P);
    ms=msfromell(E,1); M=ms[1]; xpm=ms[2];
    for(j=1,#qlist, q=qlist[j];
      st="ok";
      if(N%q==0, st="hyp_N");
      if(X[5]%q==0, st="hyp_tors");
      if(X[6]%q==0, st="hyp_tam");
      if(round(X[8])%q==0, st="hyp_sha");
      if(st=="ok" && !surjq(E,N,q), st="hyp_surj");
      A=admis(E,N,q,K,L);
      c=-1; nit=0; nnz=0; nz=0; nbad=0;
      for(k=1,#A, l=A[k][1]; nl=A[k][2];
        gT=logtab(l,q); g=gT[1]; T=gT[2];
        d=iferr(rmod(delta1(M,xpm,l,T),q),err,-2);
        if(d==-2, write(outfile,"X denominator ",N," ",X[2]," ",q," ",l); next);
        El=ellinit(X[3],l); Pl=redpt(P,l);
        rhs=tatelog(El,ellmul(El,Pl,nl/q),Pl,q,g,l);
        \\ repeat the pairing once (internal random choices) and compare
        rep=tatelog(El,ellmul(El,Pl,nl/q),Pl,q,g,l);
        if(rep!=rhs, write(outfile,"W pairing-not-reproducible ",N," ",X[2]," ",q," ",l));
        nit++;
        if(rhs==0||d==0,
          rat=-1; if(rhs==0&&d==0, nz++, nbad++),
          rat=lift(Mod(d,q)/rhs); nnz++;
          if(c==-1, c=rat, if(rat!=c, nbad++)));
        write(outfile,"I ",N," ",X[2]," ",q," ",l," ",nl," ",d," ",rhs," ",rat," ",((l-1)%(q^2)==0)," ",ellap(E,l)));
      write(outfile,"S ",N," ",X[2]," ",q," ",st," ",nit," ",nnz," ",nz," ",nbad," ",c));
    done=i);
  write(outfile,"E ",i0," ",done);
  print("done ",i0," ",done," of ",#V," time_s ",(getwalltime()-t0)/1000.);
}
