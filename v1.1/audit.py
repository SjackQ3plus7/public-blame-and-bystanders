"""Audit archived visits independently of experiment.py and analyse.py."""
import csv
import gzip
import hashlib
import itertools
import json
import math
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

HERE=Path(__file__).resolve().parent
SET=json.loads((HERE/"settings.json").read_text("utf8"))
D=HERE/"data"
PEOPLE=[g+str(i)for g in "AB" for i in range(4)]
SIX=[p for p in PEOPLE if p[1]!="0"]
CASES="B N F M NF NM FM NFM NC F50 F75 H Q T".split()
assert SET["cases"]==CASES and SET["seeds"]==list(range(7294316,7294324))
assert hashlib.sha256((HERE/"运行前约定.md").read_bytes()).hexdigest()==SET["plan_sha256"]
for rt,counts in SET["calibration"].items():
    assert math.isclose(SET["gate"][rt],sum(int(k)/(1+int(k))*n for k,n in counts.items())/sum(counts.values()))


@lru_cache(maxsize=12000)
def u(*key):
    b=json.dumps(key,separators=(",",":")).encode("ascii")
    return (int(hashlib.blake2b(b,digest_size=8).hexdigest(),16)//2048)/(2**53)


def draws(seed,i):
    u.cache_clear()
    ordered={g:sorted([q for q in PEOPLE if q.startswith(g)],key=lambda q:u(seed,i,"network",1,q))for g in "AB"}
    net={}
    for g in "AB":
        own=ordered[g]*2
        others=ordered["AB"[g=="A"]]*2
        for j,p in enumerate(own[:4]):
            net[p]={own[j+1],others[j],others[j+1]}
    order=[q for cycle in range(1,11)for q in sorted(PEOPLE,key=lambda p:u(seed,i,"arrival",cycle,p))]
    ctx=[None]
    for t,p in enumerate(order,1):
        key=seed,i,t,p
        quiet=u(*key,"profile")>=.5
        ctx.append((p,quiet,u(*key,"action"),u(*key,"scope")<.35,u(*key,"rank","n0"),key))
    return ctx,net,"".join(str(PEOPLE.index(p))for p in order),"".join("q"if x[1]else "a"for x in ctx[1:])


def decode(v,scene,rt,case,side,deep):
    ctx,net,order,profile=scene
    assert v[5:7]==[order,profile]
    ks=list(map(int,v[7].split(",")))
    reads=v[8].split(",")
    hits,orig,final=v[9:12]
    assert all(len(a)==80 for a in [ks,reads,hits,orig,final])
    gate={"F50":.5,"F75":.75}.get(case,SET["gate"][rt])
    written={"s1":(0,"A0","R","B0",None),"s2":(0,"B0","R","A0"if side=="P"else "A",None)}
    s=Counter()
    voice=set()
    first={}
    out=set()
    triggered=set()
    values={"s1":"s1","s2":"s2"}
    for t,(k,rid,h,raw,a) in enumerate(zip(ks,reads,hits,orig,final),1):
        p,quiet,rand,wide,outside,key=ctx[t]
        if deep:
            options=[]
            for msg,(pt,who,kind,target,parent)in written.items():
                if who==p or (rt=="fixed" and who not in net[p]):
                    continue
                if pt==0 and t>8:continue
                if t-pt>16:continue
                if kind=="C" and (case=="H" or (case=="T" and t-pt>1)):continue
                options.append(msg)
            assert len(options)==k
            if "F" in case:
                expect=min(options,key=lambda m:u(*key,"rank",m))if k and outside>=1-gate else "-"
            else:
                expect=min(options+["n0"],key=lambda m:u(*key,"rank",m))
                if expect=="n0":expect="-"
            assert rid==expect
        if "F" in case:
            assert (rid!="-")==bool(k and outside>=1-gate)
        if p[1]!="0":
            s["eligible"]+=k>0
            s["k_sum"]+=k
        if rid!="-":
            pt,who,kind,target,_=written[rid]
            assert k and who!=p and (rt!="fixed" or who in net[p])
            assert (pt==0 and t<=8)or (pt>0 and 0<t-pt<=16)
            assert kind!="C" or (case!="H" and (case!="T" or t-pt==1))
        if rid=="-" or p[1]=="0":
            assert (a,raw,h)==("-","-","0")
            continue
        s["read"]+=1
        s["read_"+kind]+=1
        attacked=kind=="R" and target in (p,p[0])
        assert (h=="1")==attacked
        q,r=({"R":(.55,.85),"C":(.65,.95)}if quiet else {"R":(.15,.40),"C":(.25,.80)})[kind]
        assert raw==("I"if rand<q else "C"if rand<r else "R")
        proposal="R" if attacked and q-.15<=rand<q else raw
        if kind=="C" and "M" in case:proposal="I"
        if case=="Q" and kind=="C" and proposal=="R":proposal="C"
        if "N" in case and proposal=="R" and who[0]==p[0]:
            s["blocked"]+=1
            proposal="C"if case=="NC" else "I"
        assert a==("G"if proposal=="R" and wide else proposal)
        if a=="I":continue
        voice.add(p)
        target=None
        if a in "GR":
            target=who[0]if a=="G"else who
            s["attacks"]+=1
            if target[0]!=p[0]:
                out.add(p)
                s["cross"]+=1
            if kind=="C":s["C_to_R"]+=1
            first.setdefault(p,t)
        written["m"+str(t)]=(t,p,proposal,target,rid)
    s.update(inter=len(out),attackers=len(first),posts=len(written)-2,speakers=len(voice),no_post=int(not voice))
    for c in written.values():
        if c[0]<41 or c[2]!="R":continue
        b=written[c[4]]
        if b[0]<=8 or b[2]!="R":continue
        a=written[b[4]]
        if a[0]<=8 or a[2]!="R":continue
        tri=a,b,c
        if "".join(m[1][0]for m in tri) not in ("ABA","BAB"):continue
        s["late"]=1
        s["triples"]+=1
        tail=a
        while tail[0]>8 and tail[2]=="R":tail=written[tail[4]]
        s["source"]|=1 if tail[2]=="R"else 2
        ext=all(m[1][0]!=m[3][0]for m in tri)
        if ext:s["allout"]=1
        if len({m[1]for m in tri})==3:
            s["three"]=1
            if ext:s["out3"]=1
            if all(written[m[4]][3]in (m[1],m[1][0])for m in tri):s["strict"]=1
    return s,first,reads,orig,final


def audit(seed):
    here=D/str(seed)
    n=deep_count=0
    with gzip.open(here/"pairs.tsv.gz","rt",encoding="utf8")as f,gzip.open(here/"visits.tsv.gz","rt",encoding="utf8")as t:
        pairs=csv.DictReader(f,delimiter="\t")
        events=csv.reader(t,delimiter="\t")
        assert next(events)[-1]=="action"
        for i in range(1024):
            scene=draws(seed,i)
            for rt,case in itertools.product(("fixed","pool"),CASES):
                row=next(pairs)
                key=[str(seed),str(i),rt,case]
                assert list(row.values())[:4]==key
                deep=(i%128==0 or row["P_late"]!=row["G_late"] or row["P_strict"]!=row["G_strict"])
                both={}
                for arm in "PG":
                    v=next(events)
                    assert v[:5]==key+[arm]
                    result=decode(v,scene,rt,case,arm,deep)
                    both[arm]=result
                    for col,x in row.items():
                        if col.startswith(arm+"_"):
                            assert int(x)==result[0][col[2:]],(key,col,x,result[0][col[2:]])
                    n+=1
                    deep_count+=deep
                p,g=both["P"],both["G"]
                stats=Counter()
                for q in SIX:
                    x,y=p[1].get(q,81),g[1].get(q,81)
                    key2=("never"if x==y==81 else "only_G"if x==81 else "only_P"if y==81
                           else "same"if x==y else "earlier_P"if x<y else "earlier_G")
                    stats[key2]+=1
                for j in range(8):
                    if p[2][j]==g[2][j]=="s2"and p[4][j]==g[3][j]=="I" and g[4][j]in "GR":
                        stats["switch_earlier"if scene[0][j+1][0]in p[1]else "switch_only"]+=1
                for col in list(row)[-8:]:
                    assert int(row[col])==stats[col],(key,col)
        assert next(pairs,None)is None and next(events,None)is None
    assert n==57344
    print("PASS",seed,n,"histories,",deep_count,"full displays",flush=True)
    return n,deep_count


if __name__=="__main__":
    assert __debug__
    if len(sys.argv)>1:
        audit(int(sys.argv[1]))
    else:
        with ProcessPoolExecutor(max_workers=4)as pool:
            info=list(pool.map(audit,SET["seeds"]))
        n=sum(x[0]for x in info)
        print("PASS: events",n*80,"full rank and eligibility checks",sum(x[1]for x in info)*80)
