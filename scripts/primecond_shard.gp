\\ Prime-conductor curves in a Weierstrass-coefficient box, one shard = fixed (a1,a2,a3,a4), all a6 in [-B,B].
\\ NOT a complete enumeration of prime-conductor curves. Env: A4, B, NLO, NHI, OUT, DESC (1 = run ellrank), LP (precision bits not used)
default(parisizemax, 1500000000);
a4=eval(getenv("A4")); B=eval(getenv("B")); NLO=eval(getenv("NLO")); NHI=eval(getenv("NHI"));
out=getenv("OUT"); desc=eval(getenv("DESC"));
seen=Set();
process(E,N)={

  my(red=ellglobalred(E),cp=red[3],rn=ellrootno(E),tors=elltors(E)[1],
     L,ra,s,sel,om,sha,nr,lo,up,dsc,res,tam);
  tam=cp;
  ra=ellanalyticrank(E,2^-30); \\ [r, L^(r)(1)] ; numerical, not certified
  sel=if(desc,iferr(ellrank(E),err,[-1,-1,0,[]]),[-1,-1,0,[]]);
  om=E.omega[1]*if(E.disc>0,2,1);
  sha=-1;nr=-1;
  dsc=-1; if(ra[1]==0, sha=ra[2]*tors^2/(om*tam); nr=round(sha); dsc=abs(sha-nr));
  [N,E.a1,E.a2,E.a3,E.a4,E.a6,E.disc,rn,ra[1],ra[2],tors,tam,sel[1],sel[2],if(ra[1]==0,sha,-1),if(ra[1]==0,dsc,-1)];
}
{for(a1=0,1,for(a2=-1,1,for(a3=0,1,
  for(a6=-B,B,
    my(E=iferr(ellinit([a1,a2,a3,a4,a6]),e,0));
    if(E==0||#E==0,next);
    my(Em=ellminimalmodel(E),N=ellglobalred(Em)[1]);
    if(N<NLO||N>=NHI||!isprime(N),next);
    my(key=[N,Em.c4,Em.c6]);
    if(setsearch(seen,key),next);
    seen=setunion(seen,Set([key]));
    my(r=process(Em,N));
    write(out,strjoin(vector(#r,i,Str(r[i])),"\t"));
  ))));}
