default(nbthreads,1); default(realprecision,45);
read("input.gp");
chk(v)=
{
my(cl=v[1],N0=v[2],a=v[3],P=v[4],E,gl,cp,T,rn,ar,L,w,nc,x,Om,isom,deg,ps,Sha,xq,fa,cmd,tv);
E=ellinit(ellminimalmodel(ellinit(a)));
gl=ellglobalred(E);
print("K|",cl,"|N|",gl[1],"|",N0);
print("K|",cl,"|minmodel|",E[1..5]);
cp=gl[3]; T=elltors(E)[1];
fa=factor(gl[1])[,1]~;
tv=vector(#fa,i,elllocalred(E,fa[i])[4]);
print("K|",cl,"|cprod|",cp,"|tam|",tv,"|T|",T);
rn=ellrootno(E); print("K|",cl,"|root|",rn);
ar=ellanalyticrank(E); print("K|",cl,"|ar|",ar[1]);
nc=if(E.disc>0,2,1); w=E.omega[1]; Om=nc*w;
print("K|",cl,"|Omega|",Om);
Sha=-1;
if(ar[1]==0,
  L=lfun(E,1); x=L/Om;
  print("K|",cl,"|x|",x);
  xq=bestappr(x,10^6);
  print("K|",cl,"|xq|",xq,"|err|",x-xq);
  Sha=xq*T^2/cp; print("K|",cl,"|Sha|",Sha));
isom=ellisomat(E,1)[2];
deg=Vec(isom[1,]);
print("K|",cl,"|isogdeg|",deg);
ps=Set(concat([P,fa,factor(T*cp)[,1]~]));
if(Sha>0,ps=setunion(ps,Set(factor(numerator(Sha)*denominator(Sha))[,1]~)));
for(i=1,#ps,my(p=ps[i],r,ap,irr,vs);
  ap=ellap(E,p);
  r=if(gl[1]%p,"good",if(gl[1]%p^2,if(ap==1,"mult_split","mult_nonsplit"),"additive"));
  irr=1; for(j=1,#deg,if(deg[j]%p==0,irr=0));
  vs=if(Sha<0,"NA",valuation(Sha,p));
  print("P|",cl,"|",p,"|",r,"|",ap,"|",irr,"|",vs,"|",(T%p==0),"|",(cp%p==0),"|",elliscm(E));
);
print("K|",cl,"|rank2|",ellrank(E)[1..3]);
}
read("range.gp"); for(i=lo,min(hi,#S), iferr(chk(S[i]),e,print("ERR|",S[i][1],"|",e)));
