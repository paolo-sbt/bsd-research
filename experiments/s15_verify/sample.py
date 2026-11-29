import csv,glob,random,collections
D='bsd-research/data/'
gen=list(csv.DictReader(open(D+'s15/generic.csv')))
gen=[g for g in gen if g['class']]
ex=[e for e in csv.DictReader(open(D+'s15/exceptions.csv')) if e['class']]
sel={r['class']:r for r in csv.DictReader(open(D+'sel10k/sel10k_2part.csv'))}
per={}
for f in glob.glob(D+'s15_inputs/period_*.csv'):
    for r in csv.DictReader(open(f)):
        if r['class']: per[r['class']]=r
rng=random.Random(20261129)
out=[]
def pick(lst,k):
    lst=sorted(lst,key=lambda x:x['class'] if 'class' in x else str(x))
    return rng.sample(lst,k)
import glob as _g
_cov=collections.defaultdict(list)
for f in _g.glob(D+'s15/coverage_*.csv'):
    for r in csv.DictReader(open(f)):
        if r['class']: _cov[r['class']].append(r['status'])
closed=[g for g in gen if g['status']=='closed' and g['class'] in per and all(x=='closed' for x in _cov[g['class']])]
print('pool',len(closed),collections.Counter(g['type'] for g in closed))
for t,k in (('NS',20),('S',15),('CM',5)):
    for g in pick([g for g in closed if g['type']==t],k): out.append(('closed-'+t,g['class'],''))
codes=['E-P2','E-IDX','E-ADD0','E-TORS','E-REDUC','E-INPUT','E-CM','E-LB']
seen=set(o[1] for o in out)
for c in codes:
    cls=sorted(set(e['class'] for e in ex if e['code']==c)-seen)
    for cl in rng.sample(cls,2):
        p=[e['p'] for e in ex if e['class']==cl and e['code']==c][0]
        out.append(('exc-'+c,cl,p)); seen.add(cl)
cond=sorted(g['class'] for g in gen if g['status']=='conditional' and g['class'] not in seen)
for cl in rng.sample(cond,10): out.append(('conditional',cl,'')); seen.add(cl)
w=csv.writer(open('bsd-research/experiments/s15_verify/sample.csv','w'))
w.writerow(['kind','class','p_exc','N','ainvs_period','ainvs_sel'])
for k,cl,p in out:
    N=''.join(ch for ch in cl if ch.isdigit())
    a1=per.get(cl,{}).get('ainvs_min','').replace(' ','')
    a2=sel.get(cl,{}).get('ainvs','').replace(' ','')
    w.writerow([k,cl,p,N,a1,a2])
print(len(out))
