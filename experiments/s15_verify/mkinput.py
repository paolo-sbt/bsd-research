import csv
D='../../data/'
gen={g['class']:g for g in csv.DictReader(open(D+'s15/generic.csv')) if g['class']}
out=[]
for r in csv.DictReader(open('sample.csv')):
    a=r['ainvs_period'] or r['ainvs_sel']
    P=set(int(x) for x in gen[r['class']]['P_C'].split())
    if r['p_exc']: P.add(int(r['p_exc']))
    out.append('["%s",%s,%s,%s]'%(r['class'],r['N'],a,sorted(P)))
open('input.gp','w').write('{S=['+',\n'.join(out)+'];}\n')
