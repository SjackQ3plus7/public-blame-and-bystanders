"""Read-only verification using stored scene and person records. No simulator imports."""
from pathlib import Path
import csv, gzip, json, statistics, math, hashlib, sys, subprocess
from collections import Counter, defaultdict

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
V=HERE.parent/"第一轮-证伪与定位"
OLD=ROOT/"阶段七-旁人加入与冲突延续"
if not __debug__:
    raise RuntimeError("Assertions are required. Remove -O.")


def rows(p):
    with (gzip.open if p.suffix==".gz" else open)(p,'rt',encoding="utf-8-sig",newline="") as src:
        yield from csv.DictReader(src,delimiter="\t")


def tails(k,n,target):
    # Invert P(X <= k) using binomial probability ratios.
    l,h=0.,1.
    for _ in range(64):
        p=(l+h)/2
        term=(1-p)**n
        c=term
        for i in range(k):
            term*=(n-i)*p/((i+1)*(1-p))
            c+=term
        if c>target: l=p
        else: h=p
    return (l+h)/2


def exact_bounds(k,n):
    a=.05/72
    return (0 if not k else tails(k-1,n,1-a),1 if k==n else tails(k,n,a))


def close(x,y):
    assert math.isclose(float(x),float(y),abs_tol=5.01e-8),(x,y)


def check():
    spec=json.loads((V/"design.json").read_text(encoding="utf-8-sig"))
    ns={k:n for k,n,_ in spec["levels"]+spec["follow"]}
    pop={k:o.get("N",8) for k,n,o in spec["levels"]+spec["follow"]}
    tab=defaultdict(dict)
    people=defaultdict(Counter)
    for part in ["screen","local"]:
        for row in rows(V/part/"scenes.tsv"):
            case=row.pop("case")
            j=int(row.pop("scene"))
            assert int(row.pop("seed"))==spec["seed"] and j not in tab[case]
            tab[case][j]={k:int(x) for k,x in row.items()}
        for row in rows(V/part/"people.tsv.gz"):
            case=row["case"]
            assert int(row["seed"])==spec["seed"]
            a,b=[int(row[x+"_attack"]) for x in "PG"]
            tag=("neither" if a==b==0 else "P_only" if not b else "G_only" if not a else
                 "same" if a==b else "G_early" if b<a else "P_early")
            c=people[case]
            c[tag]+=1
            if int(row["G_switch"]) and row["P_s2"]==row["G_s2"]:
                c["direct_"+tag[2:]]+=1
    assert {k:len(e) for k,e in tab.items()}==ns and sum(ns.values())==12512
    expected=0
    for size in ("all","192","256","512"):
        seen=set()
        for r in rows(V/("paired_"+size+".tsv")):
            key=r["case"]
            n=ns[key] if size=="all" else int(size)
            assert key not in seen and int(r["n"])==n
            seen.add(key)
            data=[tab[key][i] for i in range(n)]
            v=Counter()
            for z in data:
                for col,i in z.items():
                    if col.endswith("_source"):
                        v[col[:-6]+("none","old","new","mix")[i]]+=1
                    else:
                        v[col]+=i
                for name in ("attackers","inter","intra","speakers","repeats","late","strict"):
                    diff=z["G_"+name]-z["P_"+name]
                    v["net_"+name]+=diff
                    v[name+"_pos"]+=int(diff>0)
                    v[name+"_neg"]+=int(diff<0)
                    if not z["P_speakers"]:
                        v["silentP_net_"+name]+=diff
                v["silentP_n"]+=not z["P_speakers"]
                v["both_pos"]+=z["G_late"]>z["P_late"] and z["G_attackers"]>z["P_attackers"]
            changes=[z["G_attackers"]-z["P_attackers"] for z in data]
            mean=sum(changes)/n
            se=(sum((x-mean)**2 for x in changes)/(n*(n-1)))**.5
            v["gain"]=mean
            for width,name in ((.05,"95"),(.05/18,"sim")):
                t=statistics.NormalDist().inv_cdf(1-width/2)*se
                v["lower_"+name]=mean-t
                v["upper_"+name]=mean+t
            a,b=v["late_pos"],v["late_neg"]
            v["late_pp"]=100*(a-b)/n
            if n==1024:
                v["p"]=min(1,sum(math.comb(a+b,i) for i in range(min(a,b)+1))/2**(a+b-1))
                v["adj"]=min(1,v["p"]*18)
                ends=[100*d*(2*t-1) for d in exact_bounds(a+b,n) for t in exact_bounds(a,a+b)]
                v["late_low_pp"]=min(ends)
                v["late_high_pp"]=max(ends)
                print(key, "mean %.5f"%mean, "late",a,b,"adjusted %.7f"%v["adj"])
            for col,x in r.items():
                if col not in ("case","n") and x:
                    close(v[col],x)
                    expected+=1
            if size=="all":
                c=people[key]
                for f in ("G_early","P_early","G_only","P_only","direct_only","direct_early"):
                    assert c[f]==v[f],(key,f)
                assert sum(c[x] for x in ("P_only","G_only","same","neither","P_early","G_early"))==n*(pop[key]-2)
        assert seen=={k for k in ns if size=="all" or ns[k]>=int(size)}
    fixed=list(tab["fixed"].values())
    assert all(x["P_strict"]==x["G_strict"] for x in fixed)
    plus=[x for x in fixed if x["G_late"]>x["P_late"]]
    assert (len(plus),sum(x["G_three"] for x in plus),sum(x["G_strict"] for x in plus),sum(not x["P_speakers"] for x in plus))==(15,8,0,7)
    old=defaultdict(dict)
    for r in rows(OLD/"独立验证"/"逐场.tsv.gz"):
        if r["route"]=="fixed" and r["rule"]=="quiet":
            old[r["seed"],r["scene"]][r["scope"]]=int(r["late"])
    assert len(old)==2048
    for seed,up,down in (("720281",7,1),("720282",6,0)):
        ds=[x["G"]-x["P"] for (s,j),x in old.items() if s==seed]
        assert (len(ds),ds.count(1),ds.count(-1))==(1024,up,down)
    print("OK: 12512 paired condition-scenes,",expected,"summary cells. Historical fixed checks passed.")


if __name__=="__main__":
    manifest=HERE/"evidence.sha256"
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8-sig").splitlines():
            sha,name=line.split("  ",1)
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
        print("Evidence hashes verified.")
    check()
    if "--traces" in sys.argv:
        subprocess.run([sys.executable,"-B","-X","utf8",str(V/"audit_traces.py")],check=True)

