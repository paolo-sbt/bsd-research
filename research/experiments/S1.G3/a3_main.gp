\\ A3 main. Set before reading:  MODE ("lam" or "pet"), DD (fundamental discriminant, used when MODE="lam"), JLIST (orbits, 1..5), OUTTAG.
\\ MODE="lam": for each embedded eigenform g of the orbits in JLIST write  j i deg | a_1..a_40 | Lambda(g/K,1) Lambda' Lambda''
\\ MODE="pet": write  j i deg | a_1..a_40 | (g,g)   with (g,g)=N L(Sym^2 g,2)/(8 Pi^3)
default(realprecision,38); default(nbthreads,1);
read("bsd-research/research/experiments/S1.G3/a3_lib.gp");
mf=mfinit([389,2],0); B=mfeigenbasis(mf);
outf=if(MODE=="pet",Str("bsd-research/research/experiments/S1.G3/a3_pet_",OUTTAG,".txt"),Str("bsd-research/research/experiments/S1.G3/a3_lam_D",-DD,"_",OUTTAG,".txt"));
{
for(jj=1,#JLIST, my(j=JLIST[jj],Ls=lfunmf(mf,B[j]));
  if(type(Ls[1][1])!="t_VEC", Ls=[Ls]);
  for(i=1,#Ls, my(Lg=Ls[i],t0=getabstime(),res,an);
    an=lfunan(Lg,40);
    res=if(MODE=="pet",pet(Lg),lamser(Lg,DD));
    write(outf, j," ",i," ",#Ls," | ",an," | ",res," | ms ",getabstime()-t0)))
}
