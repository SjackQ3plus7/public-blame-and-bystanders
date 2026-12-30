"""Paired interventions for v1.1. Python 3.10+, standard library."""
import csv
import gzip
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path

import model

ROOT = Path(__file__).resolve().parent
ORIG = ROOT.parent / "发布准备-v1.0/public-blame-and-bystanders"
V = ORIG / "论文一/第一轮-证伪与定位"
RESULT = ROOT / "data"
CFG = ROOT / "settings.json"
PLAN_HASH = "b2af1c0a7fc0aac70e39b555ab0b9c6912fdba86254c98374c98d79fb7c5b96c"
CASES = ["B","N","F","M","NF","NM","FM","NFM","NC","F50","F75","H","Q","T"]
SEEDS = list(range(7294316,7294324))
ROUTES = ["fixed","pool"]
NAMES = ["A0","A1","A2","A3","B0","B1","B2","B3"]
OTHERS = set(NAMES) - {"A0","B0"}
PEERS = sorted(OTHERS)
model.unit = cache(model.unit)


def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()


def plan_for(c, seed, i):
    model.unit.cache_clear()
    plan = model.make_plan(c, seed, i)
    for v in plan["visits"]:
        v["outside"] = model.unit(*v["key"], "rank", "n0")
        v["ranks"] = {}
        v["fixed"] = set(v["fixed"])
    return plan


def play(c, plan, route, condition, arm, pfix):
    """Return summaries plus a lossless record of readings and actions."""
    fixed = route == "fixed"
    gate = "F" in condition
    p = {"F50":.50,"F75":.75}.get(condition, pfix)
    no_in = "N" in condition
    mute = "M" in condition
    hidden = condition == "H"
    short = condition == "T"
    zero = condition == "Q"
    posts = model.opening()
    if arm == "G":
        posts[1].update(target_kind="group",target="A")
    live = posts.copy()
    byid = {m["id"]:m for m in posts}
    attack_first = {}
    speakers = set()
    switches = {}
    outgroup = set()
    links = {}
    s = Counter()
    ev = []
    for v in plan["visits"]:
        t,who,prof = v["t"],v["reader"],v["fresh"]
        seen = None
        best = 2.
        ranks = v["ranks"]
        k = 0
        if t == 9:
            live = [m for m in live if m["t"]]
        while live and live[0]["t"] > 0 and live[0]["t"] + 16 < t:
            live.pop(0)
        for m in live:
            if (m["author"] not in v["fixed"] if fixed else m["author"] == who):
                continue
            if short and m["action"] == "C" and m["t"] + 1 < t:
                continue
            k += 1
            key = m["id"]
            if key not in ranks:
                ranks[key] = model.unit(*v["key"], "rank", key)
            if ranks[key] < best:
                best = ranks[key]
                seen = m
        if not k or (v["outside"] < 1-p if gate else best >= v["outside"]):
            seen = None
        rid = seen["id"] if seen else None
        act = raw = mid = None
        hit = False
        if who in OTHERS:
            s["eligible"] += k > 0
            s["k_sum"] += k
        if not seen:
            status = "unrelated"
        elif who not in OTHERS:
            status = "read_only"
        else:
            status = "read"
            s["read"] += 1
            if seen["action"] == "C":
                s["read_C"] += 1
            else:
                s["read_R"] += 1
            hit = seen["action"] == "R" and seen["target"] in (who,who[0])
            u = v["draws"]["action"]
            probs = c["profiles"][prof][seen["action"]]
            act = raw = model.choose(probs,u)
            if hit and probs[0]-.15 <= u < probs[0]:
                act = "R"
            if seen["action"] == "C":
                if mute:
                    act = "I"
                elif zero and act == "R":
                    act = "C"
            if no_in and act == "R" and seen["author"][0] == who[0]:
                s["blocked"] += 1
                act = "C" if condition == "NC" else "I"
            if act != "I":
                post = model.reply(c,plan["people"],dict(v,action=act),seen)
                posts.append(post)
                mid = post["id"]
                byid[mid] = post
                speakers.add(who)
                if not (hidden and act == "C"):
                    live.append(post)
                if act == "R":
                    s["attacks"] += 1
                    attack_first.setdefault(who,t)
                    cross = post["target"][0] != who[0]
                    if cross:
                        outgroup.add(who)
                        s["cross"] += 1
                    if rid == "s2" and raw == "I":
                        switches[who] = t
                    if seen["action"] == "C":
                        s["C_to_R"] += 1
                    old = t<=8 or (rid in links and links[rid][0])
                    links[mid] = (old,hit,cross)
                    if t>40 and rid in links and seen["t"]>8 and cross:
                        first = byid[seen["parent"]]
                        if first["action"]=="R" and first["t"]>8 and links[rid][2]:
                            s["late"] = 1
                            s["triples"] += 1
                            s["old" if old else "new"] = 1
                            different = first["author"] != who
                            if different:
                                s["three"] = 1
                            if links[first["id"]][2]:
                                s["allout"] = 1
                                if different:
                                    s["out3"] = 1
                            if different and hit and links[rid][1] and links[first["id"]][1]:
                                s["strict"] = 1
        ev.append([t,who,prof,status,rid,int(hit),raw,act,mid,k])
    s.update({"attackers":len(attack_first),"inter":len(outgroup),
              "speakers":len(speakers),"posts":len(posts)-2,
              "no_post":int(not speakers),"source":s["old"]+2*s["new"]})
    for key in ["attackers","inter","late","three","strict","allout","out3","source","triples",
                "speakers","posts","no_post","attacks","cross","eligible","k_sum","read","read_R",
                "read_C","C_to_R","blocked"]:
        s.setdefault(key,0)
    assert s["strict"] <= s["three"] <= s["late"]
    assert s["out3"] <= s["allout"] <= s["late"]
    assert not no_in or (s["attacks"] == s["cross"] and s["late"]==s["allout"])
    assert not (mute or zero or hidden) or not s["new"]
    assert not hidden or not s["read_C"]
    return s,attack_first,switches,ev,posts


FIELDS = "attackers inter late three strict allout out3 source triples speakers posts no_post attacks cross eligible k_sum read read_R read_C C_to_R blocked".split()
PAIR = "only_G only_P earlier_G earlier_P same never switch_earlier switch_only".split()
KEY = ["seed","scene","route","condition"]
HEADER = KEY + [a+"_"+n for a in "PG" for n in FIELDS] + PAIR
TRACE = KEY + ["arm","visitors","profile","k","read_id","hit","raw","action"]


def compare(p,g):
    outcome = Counter()
    for person in PEERS:
        x,y = p[1].get(person,0),g[1].get(person,0)
        code = ("never" if x==y==0 else "only_G" if not x else "only_P" if not y
                else "earlier_G" if y<x else "earlier_P" if x<y else "same")
        outcome[code]+=1
        t = g[2].get(person)
        if t and p[3][t-1][4]=="s2" and p[3][t-1][7]=="I":
            if code=="only_G":
                outcome["switch_only"]+=1
            elif code=="earlier_G":
                outcome["switch_earlier"]+=1
    assert sum(outcome[z] for z in PAIR[:6])==6
    assert outcome["only_G"]-outcome["only_P"]==g[0]["attackers"]-p[0]["attackers"]
    return [p[0][z] for z in FIELDS]+[g[0][z] for z in FIELDS]+[outcome[z] for z in PAIR]


def trace_line(key,side,x,who,prof):
    ev=x[3]
    action = [e[7] or "-" for e in ev]
    for m in x[4][2:]:
        if m["target_kind"]=="group":
            action[m["t"]-1]="G"
    return key+[side,who,prof,",".join(str(e[9])for e in ev),
                ",".join(e[4] or "-" for e in ev),"".join(str(e[5])for e in ev),
                "".join(e[6] or "-" for e in ev),"".join(action)]


def original_checks():
    assert digest(ROOT/"运行前约定.md")==PLAN_HASH
    assert digest(ROOT/"model.py")==digest(ORIG/"阶段一-反复互动/sim/model.py")
    opts=json.loads((V/"screen/effective.json").read_text("utf8"))
    c=opts["base"]["config"]
    assert c==opts["fixed"]["config"]
    reference={}
    with (V/"screen/scenes.tsv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f,delimiter="\t"):
            if r["case"] in ("base","fixed"):
                reference[(int(r["scene"]),r["case"])]=r
    sums={rt:Counter() for rt in ROUTES}
    count=0
    prev=None
    with gzip.open(V/"screen/events_posts.jsonl.gz","rt",encoding="utf8") as f:
        for line in f:
            if '"fixed"' not in line[:95] and '"base"' not in line[:95]:
                continue
            z=json.loads(line)
            if z["case"] not in ("base","fixed"):
                continue
            i=z["scene"]
            if prev!=i:
                plan=plan_for(c,z["seed"],i)
                prev=i
            rt="pool" if z["case"]=="base" else "fixed"
            arm=z["arm"]
            x=play(c,plan,rt,"B",arm,0.)
            assert [e[:-1]for e in x[3]]==z["events"] and x[4]==z["posts"], (i,rt,arm)
            row=reference[(i,z["case"])]
            for k in ("attackers","inter","late","strict","triples","three","attacks","cross","speakers","source"):
                assert x[0][k]==int(row[arm+"_"+("late_source" if k=="source" else k)]),(i,rt,k)
            count+=1
            if arm=="P":
                sums[rt].update(e[-1] for e in x[3]if e[1] in OTHERS and e[-1])
    assert len(reference)==2048 and count==4096
    gates={r:sum(n*k/(k+1) for k,n in hist.items())/sum(hist.values()) for r,hist in sums.items()}
    for i,seed in [(446,7294311),(902,7294314)]:
        plan=plan_for(c,seed,i)
        if i==902:
            with gzip.open(ORIG/"additional/fixed-7294314.jsonl.gz","rt",encoding="utf8") as f:
                record=next(z for z in map(json.loads,f)if z["scene"]==i)
            for arm in "PG":
                x=play(c,plan,"fixed","B",arm,0.)
                assert [e[:-1]for e in x[3]]==record["pair"][arm]["events"]
                assert x[4]==record["pair"][arm]["posts"]
    cfg=dict(plan_sha256=PLAN_HASH,checked_histories=count,calibration=sums,gate=gates,
             seeds=SEEDS,cases=CASES,model=c,engine_sha256=digest(ROOT/"experiment.py"),
             model_sha256=digest(ROOT/"model.py"))
    if CFG.exists():
        assert CFG.read_text("utf8")==json.dumps(cfg,indent=2)+"\n"
    else:
        CFG.write_text(json.dumps(cfg,indent=2)+"\n",encoding="utf8")
    print("PASS: 4096 original trajectories and scenario 902; gates",gates,flush=True)


def checks():
    cfg=json.loads(CFG.read_text("utf8"))
    assert cfg["plan_sha256"]==digest(ROOT/"运行前约定.md")
    assert cfg["engine_sha256"]==digest(ROOT/"experiment.py")
    assert cfg["model_sha256"]==digest(ROOT/"model.py")
    assert cfg["seeds"]==SEEDS and cfg["cases"]==CASES
    return cfg


def batch(seed):
    cfg=checks()
    c=cfg["model"]
    folder=RESULT/str(seed)
    folder.mkdir()
    with gzip.open(folder/"pairs.tsv.gz","xt",encoding="utf8",newline="",compresslevel=3)as f, \
         gzip.open(folder/"visits.tsv.gz","xt",encoding="utf8",newline="",compresslevel=2)as t:
        pairs=csv.writer(f,delimiter="\t",lineterminator="\n")
        visits=csv.writer(t,delimiter="\t",lineterminator="\n")
        pairs.writerow(HEADER)
        visits.writerow(TRACE)
        for i in range(1024):
            plan=plan_for(c,seed,i)
            who="".join(str(NAMES.index(v["reader"]))for v in plan["visits"])
            prof="".join(v["fresh"][0] for v in plan["visits"])
            for rt in ROUTES:
                for case in CASES:
                    key=[seed,i,rt,case]
                    p,g=[play(c,plan,rt,case,a,cfg["gate"][rt])for a in "PG"]
                    pairs.writerow(key+compare(p,g))
                    visits.writerow(trace_line(key,"P",p,who,prof))
                    visits.writerow(trace_line(key,"G",g,who,prof))
            if (i+1)%256==0:
                print(seed,i+1,"of 1024",flush=True)
    return seed


def examples(cfg):
    with (RESULT/"case_pairs.tsv").open("x",encoding="utf8",newline="") as f, \
         gzip.open(RESULT/"examples.jsonl.gz","xt",encoding="utf8")as t:
        out=csv.writer(f,delimiter="\t",lineterminator="\n")
        out.writerow(HEADER)
        for seed,i in [(7294311,446),(7294314,902)]:
            plan=plan_for(cfg["model"],seed,i)
            for case in CASES:
                key=[seed,i,"fixed",case]
                p,g=[play(cfg["model"],plan,"fixed",case,a,cfg["gate"]["fixed"])for a in "PG"]
                out.writerow(key+compare(p,g))
                for side,x in zip("PG",[p,g]):
                    t.write(json.dumps(dict(key=key,arm=side,events=x[3],posts=x[4]),separators=(",",":"))+"\n")


if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in (["baseline"],["run"]):
        raise SystemExit("Use python -B -X utf8 experiment.py baseline or run")
    if sys.argv[1]=="baseline":
        original_checks()
    else:
        cfg=checks()
        RESULT.mkdir()
        examples(cfg)
        with ProcessPoolExecutor(max_workers=4)as pool:
            assert list(pool.map(batch,SEEDS))==SEEDS
        print("DONE: 8192 scenario keys, 229376 paired observations",flush=True)
