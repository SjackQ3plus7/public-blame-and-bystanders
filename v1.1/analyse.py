"""Paired contrasts. These calculations read data only and never import the generator."""
import csv
import gzip
import itertools
import json
import math
import statistics
import sys
from collections import Counter,defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/"settings.json").read_text("utf8"))
SEEDS=CFG["seeds"]
CASES=CFG["cases"]
ROUTES=("fixed","pool")
PER=1024
N=len(SEEDS)*PER
Z=statistics.NormalDist().inv_cdf(1-.05/72)
MAIN=("B","N","F","M","NFM")
PAIR="only_G only_P earlier_G earlier_P same never switch_earlier switch_only".split()
LEVEL="attackers inter late three strict allout out3 triples speakers posts no_post attacks cross eligible k_sum read read_R read_C C_to_R blocked".split()
SECONDARY=("attackers","inter","late","allout","out3","strict","three","posts","speakers",
           "read","read_R","read_C","eligible","no_post","attacks","cross","new_only","old_only","mixed")
BINARY={"late","strict","allout","three","out3","no_post","new_only","old_only","mixed"}
KEYS=["route","condition"]
FILE=ROOT/"data"


def table(rows):
    import io
    b=io.StringIO()
    w=csv.DictWriter(b,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return b.getvalue().encode("utf8")


def interval(hist,scale):
    n=sum(hist.values())
    assert n==N
    total=sum(k*v for k,v in hist.items())
    d=total/n
    var=(sum(k*k*v for k,v in hist.items())-n*d*d)/(n-1)
    se=math.sqrt(max(0,var)/n)
    enough=n-hist[0]>=30
    return dict(n=n,nonzero=n-hist[0],sum_difference=total,scale=scale,
                estimate=d*scale,standard_error=se*scale,
                low=(d-Z*se)*scale if enough else "",high=(d+Z*se)*scale if enough else "")


def calculate():
    totals=defaultdict(Counter)
    single=defaultdict(Counter)
    diff=defaultdict(Counter)
    comparisons=defaultdict(Counter)
    tests=defaultdict(Counter)
    seed_rows=[]
    for seed in SEEDS:
        sub=defaultdict(Counter)
        with gzip.open(FILE/str(seed)/"pairs.tsv.gz","rt",encoding="utf8")as f:
            reader=csv.DictReader(f,delimiter="\t")
            for i,rt in itertools.product(range(PER),ROUTES):
                step={}
                for case in CASES:
                    v=next(reader)
                    assert [v[x]for x in ("seed","scene","route","condition")]==[str(seed),str(i),rt,case]
                    r={k:int(v[k])for k in list(v)[4:]}
                    u=(rt,case)
                    for a in "PG":
                        k=a+"_"
                        assert r[k+"inter"]<=r[k+"attackers"]<=r[k+"speakers"]<=6
                        assert r[k+"out3"]<=r[k+"three"]<=r[k+"late"]<=1
                        assert r[k+"read"]<=r[k+"eligible"]<=60
                        assert int(r[k+"source"]!=0)==r[k+"late"]
                        for z,w in enumerate(("none","old_only","new_only","mixed")):
                            r[k+w]=int(r[k+"source"]==z)
                    assert sum(r[k] for k in PAIR[:6])==6
                    assert r["only_G"]-r["only_P"]==r["G_attackers"]-r["P_attackers"]
                    for k in SECONDARY:
                        p,g=r["P_"+k],r["G_"+k]
                        if g!=p:
                            r[k+("_up" if g>p else "_down")]=1
                        if k in ("inter","late","attackers","allout","strict"):
                            sub[u][k]+=g-p
                    d={k:r["G_"+k]-r["P_"+k]for k in SECONDARY}
                    step[case]=d
                    for k in ("inter","late"):
                        if case in MAIN:
                            tests[rt,case,k][d[k]]+=1
                            if case!="B":
                                tests[rt,case+"-B",k][d[k]-step["B"][k]]+=1
                    both=min(r["P_speakers"],r["G_speakers"])>0
                    r["both_speak"]=int(both)
                    r["both_late_P"]=int(both)*r["P_late"]
                    r["both_late_G"]=int(both)*r["G_late"]
                    for a,b in ("PG","GP"):
                        if r[a+"_late"]>r[b+"_late"]:
                            r[a+"_gain_restart_only"]=r[a+"_new_only"]
                            r[a+"_gain_silent_other"]=r[b+"_no_post"]
                            r[a+"_gain_both"]=r[a+"_new_only"]*r[b+"_no_post"]
                    totals[u].update(r)
                for a,b in [("M","H"),("B","Q"),("B","T"),("B","M"),("Q","M")]:
                    for k in SECONDARY:
                        comparisons[rt,a,b,k][step[a][k]-step[b][k]]+=1
            assert next(reader,None) is None
        for (rt,case),c in sub.items():
            seed_rows.append(dict(seed=seed,route=rt,condition=case,**{key:c[key]for key in ("inter","late","attackers","allout","strict")}))
    details=[]
    for (rt,case),s in totals.items():
        for k in SECONDARY:
            p,g=s["P_"+k],s["G_"+k]
            m=100 if k in BINARY else 1
            up,down=s[k+"_up"],s[k+"_down"]
            if k in BINARY:assert up-down==g-p
            details.append(dict(route=rt,condition=case,outcome=k,n=N,P=p,G=g,change=g-p,
                                scale=m,mean_P=p*m/N,mean_G=g*m/N,estimate=(g-p)*m/N,
                                up=up,down=down,tie=N-up-down))
    intervals=[]
    for (rt,case,k),h in tests.items():
        z=interval(h,100 if k=="late" else 1)
        first=case.split("-")[0]
        calc=lambda t:totals[rt,t]["G_"+k]-totals[rt,t]["P_"+k]
        assert z["sum_difference"]==calc(first)-(calc("B")if "-" in case else 0)
        intervals.append(dict(route=rt,contrast=case,outcome=k,**z))
    assert len(intervals)==36
    bridges=[]
    for (rt,a,b,k),hist in comparisons.items():
        sc=100 if k in BINARY else 1
        val=lambda x:(totals[rt,a][x+"_"+k]-totals[rt,b][x+"_"+k])*sc/N
        p,g=val("P"),val("G")
        assert (g-p)*N==sum(d*m for d,m in hist.items())*sc
        bridges.append(dict(route=rt,contrast=a+"-"+b,outcome=k,scale=sc,P_difference=p,G_difference=g,did=g-p))
    raw=[]
    for (rt,case),c in totals.items():
        keys=[a+"_"+k for a in "PG"for k in LEVEL+["old_only","new_only","mixed"]]
        keys+=PAIR+["both_speak","both_late_P","both_late_G"]
        keys+=[a+"_gain_"+k for a in "PG"for k in ("restart_only","silent_other","both")]
        raw.append(dict(route=rt,condition=case,n=N,**{k:c[k]for k in keys}))
    return {"effects.tsv":details,"intervals.tsv":intervals,"by_seed.tsv":seed_rows,
            "channels.tsv":bridges,"counts.tsv":raw}


if __name__=="__main__":
    assert __debug__
    assert sys.argv[1:] in ([],["--write"])
    write=bool(sys.argv[1:])
    path=ROOT/"results"
    data=calculate()
    if write:path.mkdir(exist_ok=False)
    for name,rows in data.items():
        result=table(rows)
        if write:(path/name).write_bytes(result)
        else:assert (path/name).read_bytes()==result,name
        print(name,len(rows))
    print("PASS",N,"shared keys,",N*28,"pairs, 36 simultaneous intervals, z =",Z)
