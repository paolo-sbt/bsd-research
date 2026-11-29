\\ (hi variant: ellrank only for r_an>=2, anomalies, or Sha_an >= 16; rank fields -1 = not run) Post-processing of twisted modular-symbol sums for quadratic twists of E0 (prime level N).
\\ The caller defines: N, ain (a-invariants of E0), inp (file with lines "d S"), Dp, Dm (table
\\ denominators of the plus / minus symbol), cal (a file "d S" for small |d| < 3000 used only to
\\ calibrate kappa), outp (output file), lo, hi (lines lo..hi, 1-based).
\\ For every d:  w = root number of E0^(d) = w(E0)*kronecker(d,-N).
\\   w=-1: S must be 0 (consistency check).   w=+1, S=0: r_an >= 2 (exact).
\\   w=+1, S!=0: r_an = 0, L/Omega_t = kappa_s * (|S|/D) * 2^k  with 2^k = Omega0^pm/(sqrt|d| Omega_t)
\\   identified numerically (k integer, error < 1e-20) and kappa_s calibrated against lfun (twists of small |d|).
\\   Sha_an = (L/Omega_t) * #tors^2 / prod c_p.
default(realprecision,38);
E0=ellinit(ain); w0=ellrootno(E0);
Op=abs(E0.omega[1])*(if(E0.disc>0,2,1)); Om=abs(imag(E0.omega[2]));
dat=readvec(inp); cdat=readvec(cal);
mintw(d)=ellinit(ellminimalmodel(ellinit(elltwist(E0,d))));
omt(Et)=abs(Et.omega[1])*(if(Et.disc>0,2,1));
pk(d)=my(Et=mintw(d),pm=if(d>0,Op,Om)); log(pm/sqrt(abs(d))/omt(Et))/log(2);
\\ calibration: kappa_s = (lfun(Et,1)/Omega_t) / (|S|/D * 2^k), from the first few usable d of each sign
kappas=[0,0];
{
for(sg=1,2,
  my(cnt=0,vals=List());
  for(i=1,#cdat, if(cnt>=3,break);
    my(d=cdat[i][1],S=cdat[i][2]);
    if((d>0)==(sg==1) && S!=0 && w0*kronecker(d,-N)>0 && abs(d)<400,
      my(Et=mintw(d),kk=round(pk(d)),Ds=if(sg==1,Dp,Dm),LO=lfun(Et,1)/omt(Et));
      listput(vals,LO/(abs(S)/Ds*2^kk)); cnt++));
  if(#vals==0, kappas[sg]=0, 
    if(vecmax(abs(Vec(vals)-vector(#vals,j,vals[1])))>1e-15, error("kappa not constant ",vals));
    kappas[sg]=bestappr(vals[1],100));
  print("kappa sign ",sg,": ",kappas[sg]));
}
{
for(i=lo,min(hi,#dat),
  my(d=dat[i][1],S=dat[i][2],w=w0*kronecker(d,-N),Ds=if(d>0,Dp,Dm),status,sha="-",note="-",rk,Etr,ord2="-",flag="");
  if(w<0,
    status=if(S==0,"w-1_L0_ok","ERROR_w-1_but_S!=0"),
    if(S==0, status="RAN_GE2_w+1",
      my(Et=mintw(d),lg=pk(d),k=round(lg),tors,cp,sg=if(d>0,1,2),LO,Sh);
      if(abs(lg-k)>1e-20 || kappas[sg]==0, status="UNIDENTIFIED", 
        LO=kappas[sg]*abs(S)/Ds*2^k;
        tors=#elltors(Et)[1]; cp=ellglobalred(Et)[3];
        Sh=LO*tors^2/cp;
        sha=Sh; status=if(denominator(Sh)==1 && issquare(Sh),"r0_ok_square","r0_SHA_NOT_SQUARE_INT");
        note=Str("LO=",LO," tors=",tors," cp=",cp))));
  \\ 2-descent data (PARI ellrank): [lower rank bound, upper rank bound, dim Sha[2] found]
  Etr=0; if(status!="w-1_L0_ok" && (status!="r0_ok_square" || sha>=16), Etr=ellinit(ellminimalmodel(ellinit(elltwist(E0,d)))));
  rk=[-1,-1,-1]; if(status!="w-1_L0_ok" && (status!="r0_ok_square" || sha>=16), rk=ellrank(Etr));
  if(status=="r0_ok_square",
    ord2=valuation(sha,2);
    if(rk[1]>0, flag="RANK_GT_0_BUT_RAN_0");
    if(rk[2]==0 && rk[1]>=0 && ((ord2>0)!=(rk[3]>0)), flag=concat(flag," SHA2_MISMATCH")););
  if(status=="RAN_GE2_w+1" && rk[2]>=0 && rk[2]<2, flag="RANK_LT_RAN_GE2");
  if(w<0 && rk[2]==0 && rk[1]>=0, flag="PARITY_VIOLATION");
  write(outp,Str(d," ",S," ",w," ",status," ",sha," r=",rk[1]," R=",rk[2]," s=",rk[3]," flag=",if(flag=="","-",flag)," ",note));
);
}
