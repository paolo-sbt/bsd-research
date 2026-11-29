\\ Counterexample search CE.CM: Mordell curves y^2=x^3+k (fam "M") and cubic Fermat twists x^3+y^3=k,
\\ whose Weierstrass model is y^2=x^3-432k^2 (fam "C").  Single process, resumable.
\\ Set before reading: fam, klo, khi, outf, STACKMB, NAN_MAX, MS_NMAX, TMO (seconds per call).
\\ Output: one ';'-separated row per curve; every number is numerical (floating point) except the
\\ modular-symbol value column ms (EXACT rational, only when N <= MS_NMAX and root number +1).
\\ GRH: ellrank bounds the Selmer group through bnfinit of a cubic field, so r_hi is conditional on GRH;
\\ r_lo (points), regulators and heights are unconditional.  No 3-isogeny Selmer bound is computed here.
default(parisizemax, Str(STACKMB,"M"));
default(realprecision, 38);
ok6(k)={my(f=factor(abs(k))); for(i=1,#f~, if(f[i,2]>=6, return(0))); 1};
ok3(k)={my(f=factor(abs(k))); for(i=1,#f~, if(f[i,2]>=3, return(0))); 1};
inlist(k)=if(fam=="M", k!=0 && ok6(k), k>=1 && ok3(k));
ainv(k)=if(fam=="M", [0,0,0,0,k], [0,0,0,0,-432*k^2]);
mssym(E)={my(M,x); [M,x]=msfromell(E,1); Str(mseval(M,x,[0,oo]))};
row(k)={
  my(E,N,rn,tors,tam,res,lo,hi,sh2,pts,reg,ran,ls,om,sha,shr,err,sq,ms,fl,avec);
  E=ellinit(ainv(k)); E=ellinit(ellminimalmodel(E)); avec=Str(E[1..5]);
  res=ellglobalred(E); N=res[1]; tam=res[3]; rn=ellrootno(E); tors=elltors(E)[1];
  fl="";
  res=iferr(alarm(TMO, ellrank(E)), e, 0);
  if(type(res)=="t_INT", lo=-1; hi=-1; sh2=-1; pts=[]; fl=concat(fl,"rank_fail "),
    lo=res[1]; hi=res[2]; sh2=res[3]; pts=res[4]);
  if(lo>=0 && #pts<hi,
    res=iferr(alarm(TMO, ellrank(E,4)), e, 0);
    if(type(res)!="t_INT", if(#res[4]>#pts, pts=res[4]); if(res[2]<hi, hi=res[2])));
  if(lo>=0, lo=#pts);
  reg=1;
  if(#pts>0, pts=ellsaturation(E,pts,100); reg=matdet(ellheightmatrix(E,pts)));
  ran=-1; ls=0; sha=0; shr=0; err=-1; sq=-1;
  om=E.omega[1]*if(E.disc>0,2,1);
  if(N<=NAN_MAX,
    res=iferr(alarm(TMO, ellanalyticrank(E)), e, 0);
    if(type(res)=="t_INT", fl=concat(fl,"an_fail "),
      ran=res[1]; ls=res[2]/ran!;
      if(#pts==ran,
        sha=ls*tors^2/(om*reg*tam);
        shr=round(sha); err=abs(sha-shr);
        sq=if(shr>0 && issquare(shr),1,0))),
    fl=concat(fl,"N_gt_NAN_MAX "));
  ms="NA";
  if(N<=MS_NMAX && rn==1,
    ms=iferr(alarm(TMO,mssym(E)), e, "error"));
  if(lo>=0 && lo<hi, fl=concat(fl,"rank_open "));
  if(lo>=0 && ran>=0 && lo<ran && lo<hi, fl=concat(fl,"points_short "));
  if(lo>=0 && ran>=0 && (ran<lo || (ran>hi)), fl=concat(fl,"RANK_MISMATCH "));
  if(ran>=0 && (-1)^ran!=rn, fl=concat(fl,"AN_PARITY_MISMATCH "));
  if(lo>=0 && lo==hi && (-1)^lo!=rn, fl=concat(fl,"ALG_PARITY_MISMATCH "));
  if(lo>=0 && lo==hi && ran==lo && ran>=0 && (err>10^-15 || sq==0), fl=concat(fl,"SHA_NOT_SQUARE "));
  if(ms!="NA" && ms!="error" && ms=="0" && ran==0, fl=concat(fl,"MS_ZERO_RAN0 "));
  if(ms!="NA" && ms!="error" && ms!="0" && ran>0, fl=concat(fl,"MS_NONZERO_RANPOS "));
  Str(fam,";",k,";",avec,";",N,";",rn,";",tors,";",tam,";",lo,";",hi,";",sh2,";",#pts,";",
      if(lo>=0,reg,"NA"),";",ran,";",if(ran>=0,ls,"NA"),";",om,";",
      if(ran>=0,sha,"NA"),";",shr,";",if(err>=0,err,"NA"),";",sq,";",ms,";",fl)
};
{
  my(done=Map(),L,v,fh);
  iferr(L=readstr(outf), e, L=[]);
  for(i=1,#L, v=strsplit(L[i],";"); if(#v>=2, mapput(done,eval(v[2]),1)));
  fh=fileopen(outf,"a");
  for(k=klo,khi, if(inlist(k) && !mapisdefined(done,k), filewrite(fh,row(k))));
  fileclose(fh);
}
