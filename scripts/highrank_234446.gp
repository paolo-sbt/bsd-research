\\ Rank-4 curve of conductor 234446: 2-descent bounds, regulator, L^(j)(E,1), Sha_an.
\\ Single process, no shards needed (one curve). Output: data/highrank/234446.out
default(parisize,"1500M");
E=ellinit([1,-1,0,-79,289]);
print("conductor ",ellglobalred(E)[1]," rootno ",ellrootno(E)," tors ",elltors(E));
R=ellrank(E); print("ellrank ",R[1..3]); P=R[4]; print("points ",P);
H=ellheightmatrix(E,P); Reg=matdet(H); print("Reg ",Reg);
print("saturation (p<=100) ",ellsaturation(E,P,100));
default(realprecision,38);
E=ellinit([1,-1,0,-79,289]);
L=lfuncreate(E);
print("feq check ",lfuncheckfeq(L));
for(j=0,4,print("L^(",j,")(1) = ",lfun(L,1,j)));
Om=E.omega[1]; c=ellglobalred(E)[3]; print("Omega ",Om," c ",c);
print("Sha_an ",lfun(L,1,4)/24/(Om*Reg*c));
print("ellbsd ",ellbsd(E));
