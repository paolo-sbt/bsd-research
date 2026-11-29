\\ Dump Manin-symbol value tables of the plus / minus modular symbol of E0 (prime level N).
\\ The caller defines N, ain (a-invariants) and sgn (+1 / -1) before reading this file.
default(parisizemax, 3000000000);
E=ellinit(ain);
[M,xs]=msfromell(E,sgn);
gm(i)=if(i==1,[1,0,0,1],[0,-1,1,i-2]);
ev(i)=my(g=gm(i));mseval(M,xs,[if(g[4]==0,oo,g[2]/g[4]), if(g[3]==0,oo,g[1]/g[3])]);
vals=vector(N+1,i,ev(i));
D=lcm(apply(denominator,vals));
fn=Str("bsd-research/data/twist2/table_",N,"_",if(sgn>0,"p","m"),".txt");
write1(fn,Str(N," ",D,"\n"));
for(i=1,N+1,write(fn,vals[i]*D));
print("N=",N," sgn=",sgn," D=",D," v(0,oo)=",mseval(M,xs,[0,oo]));
