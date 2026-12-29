"""Check recurrence from event order, independent of backward path classification."""
from pathlib import Path
import csv,json,gzip,itertools,collections,re
here=Path(__file__).resolve().parent
def readgz(p):
    with gzip.open(p,'rt',encoding='utf-8') as f:
        for row in f:yield json.loads(row)
def forward(pair):
    totals=[]
    roots={p[0] for p,g in zip(pair['P']['events'],pair['G']['events']) if p[4]==g[4]=='s2' and p[1]==g[1] and p[7]=='I' and g[7]=='R'}
    for label in ['P','G']:
        arm=pair[label]
        byid={m['id']:m for m in arm['posts']}
        seq={'s1':[],'s2':[]}
        active=set()
        for e in arm['events']:
            t,w,pr,status,rid,h,raw,action,mid=e
            if status=='read':
                prev=byid[rid]
                assert bool(h)==(prev['action']=='R' and prev['target'] in (w,w[0]))
                if raw!=action:assert raw=='I' and action=='R' and h
            if not mid:continue
            assert rid in seq and byid[mid]['parent']==rid and byid[mid]['author']==w
            seq[mid]=chain=seq[rid]+[(t,w,action)]
            if len(chain)<3 or t<41:continue
            last=chain[-3:]
            if last[0][0]<=8 or any(a!='R' for _,_,a in last) or ''.join(w[0] for _,w,_ in last) not in ('ABA','BAB'):continue
            acts=''.join(a for _,_,a in chain)
            if any(tick<=8 and 'C' not in acts[j:] for j,(tick,person,action) in enumerate(chain)):active.add('old')
            else:active.add('fresh')
            if label=='G' and len(pair['P']['posts'])==2 and chain[0][0] in roots and 'C' in acts:
                active.add('match')
                if re.fullmatch('RC{3,}R{3,}',acts):active.add('long')
                if re.fullmatch('RC{3}R{3,}',acts):active.add('exact')
        totals.append(active)
    p,g=totals
    new=not p and bool(g) and 'old' not in g
    return [1,int(bool(p)),int(bool(g)),int(not p and bool(g)),int(not g and bool(p)),int(new),*[int(new and k in g) for k in ['match','long','exact']]]
expect=list(csv.reader((here/'逐种子.tsv').read_text('utf-8').splitlines(),delimiter='\t'))[1:]
cases=set()
for row in expect[3:]:
    seed=int(row[0]); tallies=[0]*9
    for record in readgz(here/f'fixed-{seed}.jsonl.gz'):
        r=forward(record['pair'])
        if r[-3]:cases.add((seed,record['scene']))
        tallies=[a+b for a,b in zip(tallies,r)]
    print(seed,tallies);assert tallies==list(map(int,row[1:]))
saved=list(csv.DictReader((here/'逐场路径.tsv').read_text('utf-8').splitlines(),delimiter='\t'))
assert cases=={(int(r['seed']),int(r['scene']))for r in saved if r['pattern']=='1' and int(r['seed'])>7294311}
for z in readgz(here/'history-pairs.jsonl.gz'):
    r=forward(z['pair'])
    row=next(row for row in saved if int(row['seed'])==z['seed'] and int(row['scene'])==z['scene'])
    assert r[-4:]==[int(row[k]) for k in ['only_G_new','pattern','at_least_3','exactly_3']]
print('independent forward reconstruction',len(cases),'matched, 14 historical pairs OK')
