import csv,glob,re,collections
from fractions import Fraction
D='../../data/'
def rd(f): return [r for r in csv.DictReader(open(f)) if r.get('class')]
gen={r['class']:r for r in rd(D+'s15/generic.csv')}
cov=collections.defaultdict(dict)
for f in glob.glob(D+'s15/coverage_*.csv'):
    for r in rd(f): cov[r['class']][r['p']]=r
exc=collections.defaultdict(list)
for r in rd(D+'s15/exceptions.csv'): exc[r['class']].append(r)
p2={r['class']:r for r in rd(D+'s15_inputs/p2_r0.csv')}
per={}
for f in glob.glob(D+'s15_inputs/period_*.csv'):
    for r in rd(f): per[r['class']]=r
sel={r['class']:r for r in rd(D+'sel10k/sel10k_2part.csv')}
sample=rd('sample.csv')
K=collections.defaultdict(dict); PP=collections.defaultdict(dict); ERR={}
for l in open('out.txt'):
    t=l.rstrip('\n').split('|')
    if t[0]=='K': K[t[1]][t[2]]=t[3:]
    elif t[0]=='P': PP[t[1]][int(t[2])]=t[3:]
    elif t[0]=='ERR': ERR[t[1]]=t[2]
def primes_of(n):
    out=[];d=2
    while n>1:
        if n%d==0:
            out.append(d)
            while n%d==0:n//=d
        d+=1
    return out
def cpl(cl,p):
    N=int(K[cl]['N'][0]); ps=primes_of(N)
    tv=[int(x) for x in K[cl]['cprod'][2].strip('[]').split(',')]
    return tv[ps.index(p)] if p in ps else 1
mism=[];notes=[];nchk=0
def cmp(cl,field,data,rec):
    global nchk; nchk+=1
    if str(data)!=str(rec): mism.append((cl,field,data,rec))
def flags(s):
    d={}
    for kv in s.split(';'):
        k,_,v=kv.partition('='); d[k]=v
    return d
rows=[]
for s in sample:
    cl=s['class']; kind=s['kind']
    if cl in ERR: mism.append((cl,'gp error',ERR[cl],'')); continue
    k=K[cl]; g=gen[cl]; r=int(g['r'])
    cmp(cl,'conductor N',s['N'],k['N'][0])
    cmp(cl,'ainvs minimal (period vs recomputed)',s['ainvs_period'] or s['ainvs_sel'],'['+k['minmodel'][0].replace(' ','').strip('[]')+']')
    if cl in sel:
        sr=sel[cl]
        cmp(cl,'sel10k ainvs vs recomputed',sr['ainvs'].replace(' ',''),'['+k['minmodel'][0].replace(' ','').strip('[]')+']')
        cmp(cl,'root number (sel10k)',sr['root'],k['root'][0])
        cmp(cl,'torsion order (sel10k)',sr['tors'],k['cprod'][4])
        cmp(cl,'cprod (sel10k tam)',sr['tam'],k['cprod'][0])
        cmp(cl,'r1 (sel10k)',sr['r1'],k['rank2'][0].strip('[]').split(',')[0].strip())
        cmp(cl,'r2 (sel10k)',sr['r2'],k['rank2'][0].strip('[]').split(',')[1].strip())
        cmp(cl,'s (sel10k)',sr['s'],k['rank2'][0].strip('[]').split(',')[2].strip())
    else: notes.append((cl,'not in sel10k'))
    cmp(cl,'analytic rank vs class r',g['r'],k['ar'][0])
    exp_root=(-1)**r
    cmp(cl,'root number vs (-1)^r',exp_root,k['root'][0])
    # periods / x
    if cl in per:
        pr=per[cl]
        cmp(cl,'ainvs_min (period)',pr['ainvs_min'].replace(' ',''),'['+k['minmodel'][0].replace(' ','').strip('[]')+']')
        # Omega: compare to omega_lo..hi
        om=float(k['Omega'][0]); lo=float(pr['omega_lo']); 
        nchk+=1
        if abs(om-lo)>1e-12*max(1,om) and abs(om/ int(pr['ncomp']) - lo)>1e-12 : mism.append((cl,'Omega (period omega_lo; ncomp=%s)'%pr['ncomp'],pr['omega_lo'][:25],k['Omega'][0][:25]))
    if r==0:
        x=k['x'][0]; xq=Fraction(k['xq'][0]); err=float(k['xq'][2].replace(' ',''))
        nchk+=1
        if abs(err)>1e-30: mism.append((cl,'L/Omega not rational-recognized',x[:32],k['xq'][0]))
        xs=[]
        if cl in per and per[cl]['x_claim']: xs.append(('period x_claim',per[cl]['x_claim']))
        if cl in p2 and p2[cl]['x']: xs.append(('p2_r0 x',p2[cl]['x']))
        for nm,v in xs: cmp(cl,nm+' vs L/Omega',Fraction(v),xq)
        if cl in sel and sel[cl]['n0']:
            sr=sel[cl]
            pin=Fraction(int(sr['n0']),int(sr['ninf'])*int(sr['M0'])*int(sr['g']))
            cmp(cl,'sel10k n0/(ninf*M0*g) vs L/Omega',pin,xq)
        if cl in p2 and p2[cl]['n']:
            q=p2[cl]; 
            cmp(cl,'p2_r0 T',q['T'],k['cprod'][4]); cmp(cl,'p2_r0 cprod',q['cprod'],k['cprod'][0])
            sha=Fraction(k['Sha'][0]); 
            cmp(cl,'ord2 Sha_an (p2_r0)',q['ord2_San'],(PP[cl][2][3] if 2 in PP[cl] else '?'))
            cmp(cl,'p2_r0 r1',q['r1'],k['rank2'][0].strip('[]').split(',')[0].strip())
            cmp(cl,'p2_r0 r2',q['r2'],k['rank2'][0].strip('[]').split(',')[1].strip())
            cmp(cl,'p2_r0 s',q['s'],k['rank2'][0].strip('[]').split(',')[2].strip())
    # per-prime
    P=[int(p) for p in g['P_C'].split()]
    unions=set(PP[cl])
    if kind.startswith('closed') or kind=='conditional':
        rowsp=cov[cl]
        for p in P:
            c=rowsp.get(str(p))
            if c is None: mism.append((cl,'coverage row missing for p=%d'%p,'',''));continue
            f=flags(c['flags']); pp=PP[cl][p]
            cmp(cl,'p=%d red'%p,f['red'],pp[0])
            if f['ap']!='': cmp(cl,'p=%d ap'%p,f['ap'],pp[1])
            cmp(cl,'p=%d irr'%p,f['irr'],pp[2])
            cmp(cl,'p=%d tors(p|T)'%p,f['tors'],pp[4].replace('1','1').replace('0','0'))
            cmp(cl,'p=%d c_p'%p,f['cp'],cpl(cl,p))
            cmp(cl,'p=%d T'%p,f['T'],k['cprod'][4])
            cmp(cl,'p=%d cm (disc, 0=non-CM)'%p,f['cm'],pp[6])
            if r==0 and c['v_an']!='': cmp(cl,'p=%d v_an=ord_p Sha_an'%p,c['v_an'],pp[3])
            if f['ap']!='' and 'ord' in f and f['ord']!='' and pp[0]=='good': cmp(cl,'p=%d ord'%p,f['ord'],int(int(pp[1])%p!=0))
        if kind.startswith('closed'):
            if g['status']!='closed': mism.append((cl,'status','closed',g['status']))
            for p in unions:
                pp=PP[cl][p]
                need = (pp[3] not in ('NA','0')) or pp[4]=='1' or pp[5]=='1'
                if need and p not in P and str(p) not in cov[cl]:
                    mism.append((cl,'prime silently skipped p=%d'%p,'not in P_C/pair rows','ord_p Sha=%s p|T=%s p|cprod=%s'%(pp[3],pp[4],pp[5])))
            # all coverage rows closed?
            for p in P:
                if cov[cl][str(p)]['status']!='closed': mism.append((cl,'p=%d row status'%p,'closed',cov[cl][str(p)]['status']))
    else:
        for e in exc[cl]:
            if e['p']!=s['p_exc'] and False: continue
        e=[e for e in exc[cl] if e['p']==s['p_exc'] and e['code']==kind[4:]][0]; p=int(e['p']); pp=PP[cl][p]
        cmp(cl,'exc p=%d red'%p,e['red_p'],pp[0])
        if e['ap']!='': cmp(cl,'exc p=%d ap'%p,e['ap'],pp[1])
        cmp(cl,'exc p=%d irr'%p,e['irr'],pp[2])
        cmp(cl,'exc p=%d tors'%p,e['tors'],pp[4])
        if r==0 and e['v_an']!='': cmp(cl,'exc p=%d v_an'%p,e['v_an'],pp[3])
        cmp(cl,'exc type CM vs elliscm!=0',e['type']=='CM',int(pp[6])!=0)
    rows.append((kind,cl,r,k['N'][0],k['root'][0],k['ar'][0],k['x'][0][:12] if r==0 else '-',k['cprod'][4],k['cprod'][0],k['rank2'][0].replace(' ',''),'/'.join(str(PP[cl][p][3]) for p in sorted(PP[cl]) if PP[cl][p][3] not in('0','NA')) or '-'))
print('checks',nchk,'mismatches',len(mism))
for m in mism: print(m)
for n in notes: print(n)
import json; json.dump(rows,open('rows.json','w'))
