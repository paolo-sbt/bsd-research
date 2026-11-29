\\ e_run.gp - Track B (e): rank 3, three-prime derivative numbers.
\\ Input through environment variables:
\\   E_LABEL  class label (e.g. 5077a1)       E_AINVS  a-invariants, e.g. [0,0,1,-7,6]
\\   E_Q      the prime q                     E_MMAX   bound on the triple products
\\   E_REG, E_TORS, E_TAM, E_SHA   columns 10, 6, 7, 11 of the allbsd line
\\   E_OUT    name of the table file written for e_sum.c (empty: none)
\\   E_REFTRI  if > 0: the smallest triple sum is also computed here with mseval when M <= E_REFTRI
\\   E_NP     number of admissible primes (default 5)
\\ Output: one machine-readable line per item (HYP, PRIME, E0S, REFPAIR, REFTRI, DROP, FAIL).
\\ One thread. Run as: gp -q -D parisize=512M -D parisizemax=3600M e_run.gp < /dev/null
default(nbthreads,1);  \\ stack: gp -D parisize=512M -D parisizemax=<cap> (set by e_driver.py)
genv(s,d)={my(v=getenv(s)); if(v==0||v=="",d,eval(v))};
lab=getenv("E_LABEL"); ainvs=eval(getenv("E_AINVS")); q=eval(getenv("E_Q"));
Mmax=genv("E_MMAX",4*10^8); regref=genv("E_REG",0); tors=genv("E_TORS",1); tam=genv("E_TAM",1);
sha=round(genv("E_SHA",1)); outf=getenv("E_OUT"); reftri=genv("E_REFTRI",0); np=genv("E_NP",5);
tag=Str(lab," ",q);
E=ellinit(ainvs); N=ellglobalred(E)[1];
if(!issquarefree(N), print("DROP ",tag," conductor not squarefree (table index not implemented)"); quit);
\\ --- saturated basis, confirmed against the tabulated regulator
G=[]; for(eff=0,3, R=ellrank(E,eff); if(#R[4]>=3, G=R[4]; break));
if(#G!=3, print("FAIL ",tag," basis: ",#G," points found"); quit);
G=ellsaturation(E,G,300);
reg=matdet(ellheightmatrix(E,G)); relerr=if(regref,abs(reg/regref-1),-1);
if(regref && relerr>10^-10, print("FAIL ",tag," regulator mismatch reg=",reg," ref=",regref," ratio=",reg/regref); quit);
\\ --- hypotheses
hyp=((N*tors*tam*sha)%q!=0);
f1=0;f2=0;f3=0;
{forprime(p=2,5000, if((N*q)%p==0,next); my(t=Mod(ellap(E,p),q),d=Mod(p,q),D,u); D=t^2-4*d;
  if(t!=0&&D!=0, if(issquare(D),f1=1,f2=1)); u=t^2/d;
  if(u!=0&&u!=1&&u!=2&&u!=4&&u^2-3*u+1!=0,f3=1); if(f1&&f2&&f3,break))};
surj=(f1&&f2&&f3);
print("HYP ",tag," N=",N," tors=",tors," tam=",tam," sha=",sha," qfree=",hyp," surj=",surj," regrelerr=",precision(relerr*1.,9)," basis=",G);
if(!hyp||!surj, print("DROP ",tag," hypothesis fails (qfree=",hyp,", surj=",surj,")"); quit);
\\ --- admissible primes
L=[]; forprime(l=5,10^6, if(#L>=np,break); if(l%q==1&&N%l, my(n=ellcard(E,l)); if(n%q==0&&n%(q^2), L=concat(L,[l]))));
if(#L<np, print("DROP ",tag," fewer than ",np," admissible primes"); quit);
if(L[np-2]*L[np-1]*L[np]>Mmax, print("DROP ",tag," triple product ",L[np-2]*L[np-1]*L[np]," above M_max; primes ",L); quit);
[Ms,xpm]=msfromell(E,1);
mu(a,m)=mseval(Ms,xpm,[a/m,oo]);
gen=vector(np); PHI=matrix(np,3); U=vector(np);
{for(i=1,np, my(l=L[i],El,n,Gl,T,gl,w,w2);
  El=ellinit(ainvs*Mod(1,l)); n=ellcard(E,l); gl=znprimroot(l); gen[i]=lift(gl);
  until(T!=[0], Gl=random(El); T=ellmul(El,Gl,n/q));
  for(j=1,3, my(P=G[j],Q); if(denominator(P[1])%l==0, PHI[i,j]=0, Q=ellmul(El,P*Mod(1,l),n/q); PHI[i,j]=if(Q==[0],0,elllog(El,Q,T,q))));
  w=elltatepairing(El,T,Gl,q); w2=elltatepairing(El,T,Gl,q);
  U[i]=if(w==w2,znlog(w,gl)%q,-1);
  \\ E0, one prime
  my(s=sum(a=1,(l-1)/2,mu(a,l)*(znlog(Mod(a,l),gl)%q)));
  print("PRIME ",tag," l=",l," n=",n," g=",gen[i]," phi=",PHI[i,]," u=",U[i]);
  print("E0S ",tag," l=",l," sum=",s," modq=",if(denominator(s)%q,lift(Mod(s,q)),"NA")))};
\\ --- table of the plus symbol on P^1(Z/N), N squarefree: class (g,e), g | N, e mod N/g
dv=divisors(N); F=List(); offs=vector(#dv); cnt=0;
{for(k=1,#dv, my(g=dv[k],ng=N/dv[k]); offs[k]=cnt;
  for(e=0,ng-1, my(d=e,bz,a,b,fr); while(gcd(d,g)!=1,d+=ng); bz=bezout(d,g); a=bz[1]; b=-bz[2];
    fr=if(d==0,oo,b/d); listput(F,mseval(Ms,xpm,[fr,a/g])); cnt++))};
F=Vec(F); Dn=lcm(apply(denominator,F));
if(Dn%q==0, print("FAIL ",tag," symbol denominator ",Dn," divisible by q"); quit);
\\ --- reference sums with mseval (cross-checks of e_sum.c)
lg(i)=my(l=L[i],g=Mod(gen[i],l)); vector(l-1,a,znlog(Mod(a,l),g)%q);
{my(l1=L[1],l2=L[2],m=L[1]*L[2],t1=lg(1),t2=lg(2),s=0);
 for(a=1,(m-1)/2, if(a%l1&&a%l2, my(c=t1[a%l1]*t2[a%l2]%q); if(c, s+=c*mu(a,m))));
 print("REFPAIR ",tag," ",l1," ",l2," modq=",lift(Mod(s,q)))};
{if(reftri>0 && L[1]*L[2]*L[3]<=reftri,
 my(l1=L[1],l2=L[2],l3=L[3],m=L[1]*L[2]*L[3],t1=lg(1),t2=lg(2),t3=lg(3),s=0,tt=getabstime());
 for(a=1,(m-1)/2, if(a%l1&&a%l2&&a%l3, my(c=t1[a%l1]*t2[a%l2]*t3[a%l3]%q); if(c, s+=c*mu(a,m))));
 print("REFTRI ",tag," ",l1," ",l2," ",l3," modq=",lift(Mod(s,q))," ms=",getabstime()-tt))};
{if(outf!=0 && outf!="",
 my(m=L[np-2]*L[np-1]*L[np]);
 write(outf,N," ",q," ",np," ",Dn," ",#dv," ",#F);
 for(i=1,np, write(outf,L[i]," ",gen[i]));
 for(k=1,#dv, write(outf,dv[k]," ",offs[k]));
 for(k=1,#F, write(outf,F[k]*Dn));
 write(outf,24);
 for(k=1,24, my(mm=if(k<=12,m,L[1]*L[2]*L[3]),a=random(mm-1)+1); write(outf,a," ",mm," ",mu(a,mm)*Dn)))};
print("SETUP ",tag," L=",L," D=",Dn," classes=",#F);
quit;
