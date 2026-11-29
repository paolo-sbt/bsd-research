\\ Spot check: recompute S(d) by PARI's mseval (no Manin-symbol tables) and compare with the C sums.
\\ Caller defines N, ain, Dp, Dm, inp (file of "[d,S]" lines), nmax (number of lines to check, largest |d| first).
default(parisizemax,2000000000);
E=ellinit(ain); [Mp,xp]=msfromell(E,1); [Mm,xm]=msfromell(E,-1);
dat=readvec(inp); dat=vecsort(dat,(u,v)->abs(v[1])-abs(u[1]));
Sg(d)=my(m=abs(d),M,x,Ds);if(d>0,M=Mp;x=xp;Ds=Dp,M=Mm;x=xm;Ds=Dm);Ds*sum(a=1,m-1,kronecker(d,a)*mseval(M,x,[a/m,oo]));
{bad=0;for(i=1,min(nmax,#dat),my(d=dat[i][1],S=dat[i][2],T=Sg(d));if(T!=S,bad++;print("MISMATCH ",d," ",S," ",T)));
print("N=",N," checked=",min(nmax,#dat)," largest |d|=",abs(dat[1][1])," mismatches=",bad);}
