"""Check the 36 paired intervals by a separate calculation and trace the two selected examples."""
from collections import defaultdict
from pathlib import Path
import csv
import gzip
import json
import math
import statistics

HERE=Path(__file__).resolve().parent
CFG=json.loads((HERE/"settings.json").read_text("utf8"))
DATA=HERE/"data"
TESTS=["B","N","F","M","NFM"]


def check_intervals():
    samples=defaultdict(list)
    for seed in CFG["seeds"]:
        seen=set()
        baseline={}
        with gzip.open(DATA/str(seed)/"pairs.tsv.gz","rt",encoding="utf8") as f:
            for r in csv.DictReader(f,delimiter="\t"):
                c=r["condition"]
                if c not in TESTS:continue
                rt=r["route"]
                i=int(r["scene"])
                assert int(r["seed"])==seed and 0<=i<1024 and (rt,i,c) not in seen
                seen.add((rt,i,c))
                for y in ("late","inter"):
                    d=int(r["G_"+y])-int(r["P_"+y])
                    samples[rt,c,y].append(d)
                    if c=="B":baseline[rt,i,y]=d
                    else:samples[rt,c+"-B",y].append(d-baseline[rt,i,y])
        assert len(seen)==10240
    z=statistics.NormalDist().inv_cdf(1-.025/36)
    with (HERE/"results/intervals.tsv").open(encoding="utf8") as f:
        expected=list(csv.DictReader(f,delimiter="\t"))
    assert len(samples)==len(expected)==36
    for r in expected:
        arr=samples.pop((r["route"],r["contrast"],r["outcome"]))
        assert len(arr)==8192 and len(arr)-arr.count(0)==int(r["nonzero"])
        unit=100 if r["outcome"]=="late" else 1
        center=statistics.mean(arr)*unit
        half=z*statistics.stdev(arr)*unit/math.sqrt(len(arr))
        assert sum(arr)==int(r["sum_difference"])
        for k,val in [("estimate",center),("low",center-half),("high",center+half)]:
            assert math.isclose(val,float(r[k]),abs_tol=1e-12)
    print("Paired intervals independently checked: 36 across two settings.")


def check_examples():
    def paths(posts):
        index={p["id"]:p for p in posts}
        for post in posts[2:]:
            if post["t"]<=40:continue
            chain=[]
            while post["t"]>0:
                chain.append(post)
                post=index[post["parent"]]
            if len(chain)<3 or chain[2]["t"]<=8: continue
            if any(p["action"]!="R"for p in chain[:3]):continue
            if "".join(p["author"][0]for p in chain[:3])not in ("ABA","BAB"):continue
            yield chain[::-1]
    with (DATA/"case_pairs.tsv").open(encoding="utf8")as f:
        pairs={(int(r["scene"]),r["condition"]):r for r in csv.DictReader(f,delimiter="\t")}
    allpaths={}
    with gzip.open(DATA/"examples.jsonl.gz","rt",encoding="utf8")as f:
        for r in map(json.loads,f):
            seed,i,rt,c=r["key"]
            a=r["arm"]
            assert seed=={446:7294311,902:7294314}[i] and rt=="fixed"
            row=pairs[i,c]
            assert len(r["posts"])-2==int(row[a+"_posts"])
            for m in r["posts"][2:]:
                event=r["events"][m["t"]-1]
                assert m["parent"]==event[4] and m["author"]==event[1] and m["action"]==event[7]
            paths_here=list(paths(r["posts"]))
            assert len(paths_here)==int(row[a+"_triples"])
            assert int(bool(paths_here))==int(row[a+"_late"])
            allpaths[i,c,a]=paths_here
    assert len(allpaths)==56 and len(pairs)==28
    b=allpaths[446,"B","G"][0]
    h=allpaths[446,"H","G"][-1]
    assert [m["t"]for m in b]==[7,13,27,35,46,49,64]
    assert [m["t"]for m in h]==[7,22,27,35,46,49,64]
    assert "".join(m["action"]for m in b)=="RCCCRRR"
    assert all(m["action"]=="R"for m in h)
    for attr in ("t","author","target","target_kind"):
        assert [m[attr]for m in b[-3:]]==[m[attr]for m in h[-3:]]
    assert not allpaths[446,"M","G"] and not allpaths[446,"F","G"]
    orig=allpaths[902,"B","G"][0]
    assert [m["t"]for m in orig]==[8,16,32,40,48,64,74]
    assert orig[-3]["author"]=="A1" and orig[-3]["target"]=="A3"
    assert all(not allpaths[902,c,"G"]for c in ("N","F","M","H"))
    print("Case checks: 446 and 902, all 56 histories. Same final three attacks in 446 B and H.")


if __name__=="__main__":
    assert __debug__
    check_examples()
    check_intervals()
