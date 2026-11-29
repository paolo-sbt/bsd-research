\\ Track B (g), extension, part B: q | Sha_an, sums delta_k(l) modulo q^k (k = min(v_q(l-1),3)).
\\ Usage (cwd bsd-research): read("research/experiments/TRACK_B/g/g_ext.gp"); runH(infile,i0,i1,q,outfile,tmax_s)
\\ Lines written:
\\   C N class relerr tors tam sha comp rootno gen
\\   H N class q l nl vl vn k delta_k rhs maxden maxdev
\\     vl = v_q(l-1), vn = v_q(n_l), delta_k in [0,q^k), rhs = Tate-pairing logarithm B_l(P,P) mod q (-1 if vn = 0)
\\   R/X/W lines as in g_num.gp;  E i0 done
\\ Primes: for each value vl in {1, 2, >=3} and each stratum vn in {0, 1, >=2}, the first K[vl] primes l = 1 mod q
\\ not dividing N with BB*l*sqrt(N) <= ncap and l <= lmaxcap (the cosine transform costs l^2/4 operations).
read("research/experiments/TRACK_B/g/g_num.gp");
BB=3.0;   \\ shorter series than in g_num.gp (2.5 in the test files h_cal.txt, h_test.txt)

recog2(v)=
{ my(r,md=1,mx=0.,d);
  r=vector(#v,a, bestappr(v[a],24));
  for(a=1,#v, d=abs(v[a]-r[a]); if(d>mx,mx=d); if(denominator(r[a])>md, md=denominator(r[a])));
  [r,md,mx] }

logtabk(l,m)=
{ my(g=lift(znprimroot(l)),T=vectorsmall(l-1),x=1);
  for(e=0,l-2, T[x]=e%m; x=x*g%l);
  [g,T] }

runH(infile,i0,i1,q,outfile,tmax=100,K=[4,4,3],ncap=10000000,lmaxcap=8000,only=0)=
{ my(V=readvec(infile),t0=getwalltime(),X,N,E,r,P,w,om,comp,sha,lcap,cnt,L,l,nl,vl,vn,iv,jn,lmax,an,k,m,gT,g,T,v,R,s,d,El,Pl,rhs,rep,done=i0-1);
  for(i=i0,min(i1,#V),
    if((getwalltime()-t0)/1000.>tmax, break);
    X=V[i]; N=X[1]; E=ellinit(X[3]); sha=round(X[8]);
    r=getgen(E,X[7]);
    if(r==0||r[2]>1e-10, write(outfile,"C ",N," ",X[2]," NOBASIS"); done=i; next);
    P=r[1][1];
    w=ellrootno(E); om=E.omega[1]; comp=if(E.disc>0,2,1);
    write(outfile,"C ",N," ",X[2]," ",precision(r[2],1)," ",X[5]," ",X[6]," ",sha," ",comp," ",w," ",P);
    lcap=min(lmaxcap,floor(ncap/(BB*sqrt(N*1.))));
    cnt=matrix(3,3); L=List(); lmax=0;
    forprimestep(l=q+1,lcap,Mod(1,q),
      if(N%l==0,next);
      nl=l+1-ellap(E,l); vl=valuation(l-1,q); vn=valuation(nl,q);
      iv=min(vl,3); jn=min(vn,2)+1;
      if(only && (iv!=3 || jn!=2), next);   \\ only=1: primes with v_q(l-1) >= 3 and v_q(n_l) = 1 (second pass for EB3)
      if(cnt[iv,jn]<K[iv], cnt[iv,jn]++; listput(L,[l,nl,vl,vn]); lmax=max(lmax,l)));
    if(lmax==0, done=i; next);
    an=ellan(E,ceil(BB*lmax*sqrt(N*1.))+1);
    for(j=1,#L, l=L[j][1]; nl=L[j][2]; vl=L[j][3]; vn=L[j][4];
      if((getwalltime()-t0)/1000.>tmax+900, break);
      k=min(vl,3); m=q^k;
      gT=logtabk(l,m); g=gT[1]; T=gT[2];
      v=numsym(N,w,l,an,om); R=recog2(v);
      if(R[3]>1e-5, write(outfile,"R recognition ",N," ",X[2]," ",q," ",l," ",precision(R[3],1)); next);
      s=sum(a=1,(l-1)/2, R[1][a]*T[a]);
      d=iferr(rmod(s,m),err,-2);
      if(d==-2, write(outfile,"X denominator ",N," ",X[2]," ",q," ",l); next);
      rhs=-1;
      if(vn>=1,
        El=ellinit(X[3],l); Pl=redpt(P,l);
        rhs=tatelog(El,ellmul(El,Pl,nl/q),Pl,q,g,l);
        rep=tatelog(El,ellmul(El,Pl,nl/q),Pl,q,g,l);
        if(rep!=rhs, write(outfile,"W pairing-not-reproducible ",N," ",X[2]," ",q," ",l)));
      write(outfile,"H ",N," ",X[2]," ",q," ",l," ",nl," ",vl," ",vn," ",k," ",d," ",rhs," ",R[2]," ",precision(R[3],1)));
    kill(an);
    done=i);
  write(outfile,"E ",i0," ",done);
  print("done ",i0," ",done," of ",#V," time_s ",(getwalltime()-t0)/1000.);
}
