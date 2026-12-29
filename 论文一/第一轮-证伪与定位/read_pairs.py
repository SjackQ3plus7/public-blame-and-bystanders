"""Summarize paired scene differences. No simulation imports."""
import csv, math, statistics
from collections import defaultdict, Counter
from pathlib import Path

H=Path(__file__).resolve().parent


def cdf(k,n,p):
    return sum(math.comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))


def root(k,n,target):
    a,b=0.,1.
    for _ in range(64):
        mid=(a+b)/2
        if cdf(k,n,mid)>target:
            a=mid
        else:
            b=mid
    return (a+b)/2


def interval(k,n):
    tail=.05/72
    return (root(k-1,n,1-tail) if k else 0,root(k,n,tail) if k<n else 1)


def calculate(sets):
    result=[]
    for k,rows in sets.items():
        n=len(rows)
        def d(field):
            return [r["G_"+field]-r["P_"+field] for r in rows]
        s={"case":k,"n":n}
        for a in "PG":
            for field in ("speakers","pre","silent","attackers","attacks","repeats","intra","inter","cross","late","three","strict","only","early","voice"):
                col=a+"_"+field
                s[col]=sum(r[col] for r in rows)
            for w in ("early","late"):
                for j,label in enumerate(("none","old","new","mix")):
                    s[a+"_"+w+"_"+label]=sum(r[a+"_"+w+"_source"]==j for r in rows)
        for field in ("direct_only","direct_early"):
            s[field]=sum(r[field] for r in rows)
        for field in ("attackers","inter","intra","speakers","repeats","late","strict"):
            z=d(field)
            s["net_"+field]=sum(z)
        for f in ("attackers","late"):
            z=d(f)
            s[f+"_pos"]=sum(i>0 for i in z)
            s[f+"_neg"]=sum(i<0 for i in z)
        s["both_pos"]=sum(i>0 and j>0 for i,j in zip(d("attackers"),d("late")))
        s["silentP_n"]=sum(x["P_speakers"]==0 for x in rows)
        for f in ("attackers","late"):
            s["silentP_net_"+f]=sum(z for r,z in zip(rows,d(f)) if r["P_speakers"]==0)
        z=d("attackers")
        s["gain"]=sum(z)/n
        e=statistics.stdev(z)/math.sqrt(n)
        for alpha,label in ((.05,"95"),(.05/18,"sim")):
            width=statistics.NormalDist().inv_cdf(1-alpha/2)*e
            s["lower_"+label]=s["gain"]-width
            s["upper_"+label]=s["gain"]+width
        a,b=s["late_pos"],s["late_neg"]
        m=a+b
        s["late_pp"]=100*(a-b)/n
        if n==1024:
            s["p"]=min(1,2*sum(math.comb(m,i) for i in range(min(a,b)+1))/2**m)
            s["adj"]=min(1,18*s["p"])
            endpoints=[100*d0*(2*r0-1) for d0 in interval(m,n) for r0 in interval(a,m)]
            s["late_low_pp"],s["late_high_pp"]=min(endpoints),max(endpoints)
        result.append({key:(round(v,7) if isinstance(v,float) else v) for key,v in s.items()})
    return result


if __name__=="__main__":
    data=defaultdict(list)
    for folder in ("screen","local"):
        if not (H/folder).exists():
            continue
        with (H/folder/"scenes.tsv").open() as inp:
            for r in csv.DictReader(inp,delimiter="\t"):
                k=r.pop("case")
                assert int(r["scene"])==len(data[k])
                data[k].append({z:int(q) for z,q in r.items()})
    for size in (None,192,256,512):
        out=calculate({k:rows[:size] for k,rows in data.items() if size is None or len(rows)>=size})
        with (H/("paired_"+str(size or "all")+".tsv")).open("x",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(out[0]),delimiter="\t",lineterminator="\n")
            w.writeheader()
            w.writerows(out)

