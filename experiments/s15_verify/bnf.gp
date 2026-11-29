default(nbthreads,1); default(realprecision,45);
read("input_bnf.gp"); read("range.gp");
{
for(i=lo,min(hi,#B),my(cl=B[i][1],E=ellinit(B[i][2]),f,fa,res="");
 f=4*x^3+E.b2*x^2+2*E.b4*x+E.b6; fa=factor(f)[,1];
 for(j=1,#fa,if(poldegree(fa[j])>=2,
   my(t=getabstime(),c);
   c=alarm(25, my(bnf=bnfinit(fa[j],1)); bnfcertify(bnf));
   if(type(c)=="t_ERROR",res=concat(res,Str(" deg",poldegree(fa[j])," disc=",nfdisc(fa[j])," TIMEOUT")),res=concat(res,Str(" deg",poldegree(fa[j])," disc=",nfdisc(fa[j])," cert=",c," ms=",getabstime()-t)))));
 print("B|",cl,"|nfactors=",#fa,"|",res));
}
