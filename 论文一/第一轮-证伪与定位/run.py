"""New paired histories, with no writes to older experiments."""
from pathlib import Path
from collections import Counter
from functools import cache
import json, sys, csv, gzip, math, hashlib, time

HOME = Path(__file__).resolve().parent
SIM = HOME.parents[1]/"阶段一-反复互动"/"sim"
sys.path.insert(0,str(SIM))
import model
D = json.loads((HOME/"design.json").read_text("utf-8-sig"))
BASE = json.loads((SIM/"example.json").read_text("utf-8-sig"))
model.unit = cache(model.unit)
SEED = D["seed"]


def run(plan, c, opt, arm):
    n = opt["N"]
    messages = {m["id"]:m for m in model.opening()}
    if arm == "G":
        messages["s2"].update(target_kind="group",target="A")
    events = []
    persons = {p:[0,0,0,0,0,0,0] for p in plan["people"] if p not in model.FOUNDERS}
    # First voice, first attack, count, first hit, read s2, direct switch, cross count
    links = {}
    summaries = Counter()
    for visit in plan["visits"]:
        t, who = visit["t"], visit["reader"]
        prof = visit["fresh"] if opt["profile"]=="fresh" else plan["stable"][who]
        shown = model.display(c,plan,visit,opt["route"],messages.values())
        rid = shown["read_id"]
        h,raw,a,mid = False,None,None,None
        if shown["status"] == "read":
            par = messages[rid]
            x = persons[who]
            if rid == "s2":
                x[4] = t
            h = par["action"]=="R" and par["target"] in (who,who[0])
            if h and not x[3]:
                x[3] = t
            prob = c["profiles"][prof][par["action"]]
            u = visit["draws"]["action"]
            a = raw = model.choose(prob,u)
            cap = prob[0]+(prob[1] if opt["rule"]=="talk" else 0)
            if h and cap-opt["transfer"] <= u < cap:
                assert raw==("C" if opt["rule"]=="talk" else "I")
                a = "R"
            if a=="R" and par["author"][0]==who[0] and opt["same_keep"]<1:
                if model.unit(*visit["key"],"retain")>=opt["same_keep"]:
                    a = "C"
            if a!="I":
                m = model.reply(c,plan["people"],dict(visit,action=a),par)
                mid=m["id"]
                messages[mid]=m
                if not x[0]:
                    x[0]=t
            if a=="R":
                if not x[1]:
                    x[1]=t
                x[2]+=1
                x[6]+=who[0]!=par["author"][0]
                if rid=="s2" and raw!="R":
                    x[5]=1
                old=t<=n or (rid in links and links[rid][0])
                links[mid]=(old,h)
                if rid in links and par["t"]>n and par["author"][0]!=who[0]:
                    g=messages[par["parent"]]
                    if g["t"]>n and g["action"]=="R" and g["author"][0]!=par["author"][0]:
                        window="early" if t<=5*n else "late"
                        summaries[window+"_"+("old" if old else "new")]=1
                        if window=="late":
                            summaries["triples"]+=1
                            if g["author"]!=who:
                                summaries["three"]=1
                                if h and links[rid][1] and links[g["id"]][1]:
                                    summaries["strict"]=1
        events.append([t,who,prof,shown["status"],rid,int(h),raw,a,mid])
    s={}
    for w in ("early","late"):
        s[w+"_source"]=summaries[w+"_old"]+2*summaries[w+"_new"]
    s["late"]=int(bool(s["late_source"]))
    s.update({k:summaries[k] for k in ("triples","three","strict")})
    xs=persons.values()
    s.update(speakers=sum(x[0]>0 for x in xs),attackers=sum(x[1]>0 for x in xs),
             pre=sum(x[3]>0 and (not x[0] or x[3]<=x[0]) for x in xs),
             silent=sum(x[3]>0 and not x[0] for x in xs),
             attacks=sum(x[2] for x in xs),cross=sum(x[6] for x in xs),
             inter=sum(x[6]>0 for x in xs),intra=sum(x[2]>x[6] for x in xs))
    s["repeats"]=s["attacks"]-s["attackers"]
    return s,persons,events,list(messages.values())


def config(opt):
    n=opt["N"]
    c=dict(BASE,scenes=1,rounds=10,founders_until=0,seed_until=n,lifetime=2*n,
           group_probability=opt["group"],per_group=n//2,profiles={})
    if opt["degree"]=="density":
        c.update(same=3,cross=5)
    for who, by in BASE["profiles"].items():
        c["profiles"][who]={}
        for kind,(i,b,r) in by.items():
            factor=opt["q"]/.125 if kind=="C" else opt["base_R"]
            c["profiles"][who][kind]=[i,b+r*(1-factor),r*factor]
    return c


def write_set(levels,folder):
    folder.mkdir()
    conf={k:dict(D["defaults"],**o) for k,lim,o in levels}
    cc={k:config(o) for k,o in conf.items()}
    settings={k:dict(options=conf[k],config=dict(cc[k],scenes=lim)) for k,lim,_ in levels}
    (folder/"effective.json").write_text(json.dumps(settings,indent=1),"utf-8")
    roll={k:Counter() for k in conf}
    start=time.monotonic()
    with gzip.open(folder/"events_posts.jsonl.gz","wt",encoding="ascii",compresslevel=1) as trace, \
         gzip.open(folder/"people.tsv.gz","wt",encoding="ascii",compresslevel=2,newline="") as raw, \
         (folder/"scenes.tsv").open("x",encoding="ascii",newline="") as fout:
        person=csv.writer(raw,delimiter="\t",lineterminator="\n")
        out=csv.writer(fout,delimiter="\t",lineterminator="\n")
        hdr=["seed","scene","case"]
        person.writerow(hdr+["person"]+[a+"_"+b for a in "PG" for b in
                        ("voice","attack","attacks","hit","s2","switch","cross")])
        first=True
        for j in range(max(x[1] for x in levels)):
            model.unit.cache_clear()
            plans={}
            for k,lim,_ in levels:
                if j>=lim:
                    continue
                c,opt=cc[k],conf[k]
                sig=(opt["N"],c["same"],c["cross"])
                if sig not in plans:
                    plans[sig]=model.make_plan(c,SEED,j)
                plan=plans[sig]
                key=[SEED,j,k]
                results={}
                nums={}
                for a in "PG":
                    s,by,ev,ps=run(plan,c,opt,a)
                    results[a]=by
                    nums.update({a+"_"+z:v for z,v in s.items()})
                    trace.write(json.dumps(dict(seed=SEED,scene=j,case=k,arm=a,events=ev,posts=ps),separators=(",",":"))+"\n")
                extra=Counter()
                for who,p in results["P"].items():
                    g=results["G"][who]
                    person.writerow(key+[who]+p+g)
                    direct=g[5] and p[4]==g[4]
                    for a,b in [("G", "P"),("P", "G")]:
                        x,y=results[a][who],results[b][who]
                        extra[a+"_only"]+=int(x[1]>0 and not y[1])
                        extra[a+"_early"]+=int(0<x[1]<y[1])
                        extra[a+"_voice"]+=int(x[0]>0 and not y[0])
                    extra["direct_only"]+=int(direct and not p[1])
                    extra["direct_early"]+=int(direct and 0<g[1]<p[1])
                nums.update(extra)
                assert nums["G_only"]-nums["P_only"]==nums["G_attackers"]-nums["P_attackers"]
                if first:
                    names=list(nums)
                    out.writerow(hdr+names)
                    first=False
                out.writerow(key+[nums[z] for z in names])
                roll[k].update(nums)
            if (j+1)%128==0:
                print(folder.name,j+1,round(time.monotonic()-start,1),flush=True)
    def signs(r):
        return [r["G_attackers"]-r["P_attackers"],r["G_late"]-r["P_late"],
                r["G_early"]-r["G_only"],r["G_late_source"]]
    # Reconstruct net source counts without combining the categorical codes.
    for r in roll.values():
        r["G_late_source"]=0
    with (folder/"scenes.tsv").open() as src:
        for x in csv.DictReader(src,delimiter="\t"):
            roll[x["case"]]["G_late_source"]+={"0":0,"1":-1,"2":1,"3":0}[x["G_late_source"]]
    return {k:signs(r) for k,r in roll.items()}


if __name__=="__main__":
    assert __debug__
    for f in ("运行前约定.md","design.json","run.py"):
        print(f,hashlib.sha256((HOME/f).read_bytes()).hexdigest(),flush=True)
    main=write_set(D["levels"],HOME/"screen")
    print("screen",main,flush=True)
    if any(a*b<0 for a,b in zip(main["base"],main["low"])):
        print("local",write_set(D["follow"],HOME/"local"),flush=True)

