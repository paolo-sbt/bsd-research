\\ normalisation check of (g,g)=N L(Sym^2 g,2)/(8 Pi^3) against deg(phi)*||omega||^2/(8 Pi^2) for 389a1 (Manin constant 1), and FE check of Sym^2
default(parisizemax,"2G");default(realprecision,38);
read("bsd-research/research/experiments/S1.G3/a3_lib.gp");
mf=mfinit([389,2],0); B=mfeigenbasis(mf);
Lg=lfunmf(mf,B[1]);
E=ellinit([0,1,1,-2,0]); nrm2=2*abs(imag(conj(E.omega[1])*E.omega[2]));
p=pet(Lg); q=ellmoddegree(E)*nrm2/(8*Pi^2);
print("(g,g) via Sym^2 = ",p); print("deg*||w||^2/(8pi^2)= ",q); print("difference ",p-q);
S=mkSym2(Lg); print("lfuncheckfeq(Sym^2) = ",lfuncheckfeq(S));
