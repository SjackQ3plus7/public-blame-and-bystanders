"""Independent audit. No project imports. Read events and posts, not cached chain flags."""
from pathlib import Path
import csv,gzip,json,hashlib
from collections import Counter,defaultdict
from functools import lru_cache

HERE=Path(__file__).resolve().parent
D=json.loads((HERE/"design.json").read_text(encoding="utf-8-sig"))
stats=Counter()
examples={}
cases=Counter()
@lru_cache(maxsize=20000)
def uniform(*args):
    h=hashlib.blake2b(json.dumps(args,separators=(",",":")).encode(),digest_size=8).hexdigest()
    return (int(h,16)//2048)/9007199254740992


def check_draws(z,o,people,posts):
    base=(z["seed"],z["scene"])
    n=o["N"]
    graph={}
    if o["route"]=="fixed":
        groups={g:sorted([p for p in people if p[0]==g],key=lambda p:uniform(*base,"network",1,p)) for g in "AB"}
        ds,dc=(3,5) if o["degree"]=="density" else (1,2)
        for p in people:
            own=groups[p[0]]
            opp=groups["B" if p[0]=="A" else "A"]
            j=own.index(p)
            graph[p]=set((own+own)[j+1:j+1+ds]+(opp+opp)[j:j+dc])
            assert p not in graph[p] and len(graph[p])==ds+dc
    first={}
    for t,p,profile,status,rid,h,raw,a,mid in z["events"]:
        key=(*base,t,p)
        cycle=(t-1)//n+1
        if (t-1)%n==0:
            arrivals=sorted(people,key=lambda x:uniform(*base,"arrival",cycle,x))
        assert p==arrivals[(t-1)%n]
        new="active" if uniform(*key,"profile")<.5 else "quiet"
        first.setdefault(p,new)
        assert profile==(new if o["profile"]=="fresh" else first[p])
        elig=[]
        for q in z["posts"]:
            if q["t"]>=t:
                break
            if q["author"]==p or (graph and q["author"] not in graph[p]):
                continue
            if t>(n if q["t"]==0 else q["t"]+2*n):
                continue
            if o["route"]=="tree":
                u=q["parent"]
                while u and uniform(*key,"expand",u)<.8:
                    u=posts[u]["parent"]
                if u:
                    continue
            elig.append(q["id"])
        rank=lambda s:uniform(*key,"rank",s)
        best=min(elig,key=rank) if elig else None
        expected=best if best and rank("topic" if o["route"]=="tree" else best)<rank("n0") else None
        assert rid==expected,(base,t,p,rid,expected)
        assert status==("unrelated" if not rid else "read_only" if p[1:]=="0" else "read")
        if status!="read":
            continue
        active=profile=="active"
        attack=posts[rid]["action"]=="R"
        silence=(.15 if active else .55) if attack else (.25 if active else .65)
        rate=(.6 if active else .15)*o["base_R"] if attack else (1.6 if active else .4)*o["q"]
        x=uniform(*key,"action")
        original="R" if x>=1-rate else "I" if x<silence else "C"
        assert original==raw
        change=h and ((o["rule"]=="quiet" and raw=="I" and x>=silence-o["transfer"]) or
                      (o["rule"]=="talk" and raw=="C" and x>=1-rate-o["transfer"]))
        actual="R" if change else raw
        if actual=="R" and posts[rid]["author"][0]==p[0] and uniform(*key,"retain")>=o["same_keep"]:
            actual="C"
        assert a==actual
        if mid and a=="R":
            target=posts[rid]["author"]
            broad=uniform(*key,"scope")<o["group"]
            assert posts[mid]["target"]==(target[0] if broad else target)
            assert posts[mid]["target_kind"]==("group" if broad else "person")
    stats["rank_histories"]+=1
    stats["rank_visits"]+=10*n


def audit(z,o,deep):
    n=o["N"]
    posts={m["id"]:m for m in z["posts"]}
    assert len(posts)==len(z["posts"])
    people={g+str(j) for g in "AB" for j in range(n//2)}
    peers=sorted(people-{"A0","B0"})
    ev=z["events"]
    assert len(ev)==10*n
    assert posts["s1"]["target"]=="B0" and posts["s2"]["target"]==("A" if z["arm"]=="G" else "A0")
    assert posts["s1"]["author"]=="A0" and posts["s2"]["author"]=="B0"
    assert all(posts[s]["t"]==0 and posts[s]["action"]=="R" for s in ("s1","s2"))
    for i in range(0,10*n,n):
        assert {e[1] for e in ev[i:i+n]}==people
    if deep:
        check_draws(z,o,people,posts)
    read=defaultdict(list)
    voice=defaultdict(list)
    hit=set()
    written={"s1","s2"}
    for idx,(t,p,prof,status,rid,h,raw,a,mid) in enumerate(ev,1):
        assert t==idx
        if rid:
            assert rid in written
            q=posts[rid]
            assert q["author"]!=p and 0<t-q["t"]<= (n if q["t"]==0 else 2*n)
            if t-q["t"]==(n if q["t"]==0 else 2*n):
                stats["expiry_reads"]+=1
        if status!="read":
            assert (not rid or p not in peers) and raw is None and a is None and not mid and not h
            continue
        assert p in peers and rid
        affected=(q["target_kind"]=="person" and q["target"]==p) or (q["target_kind"]=="group" and q["target"]==p[0])
        assert bool(h)==(affected and q["action"]=="R")
        if affected:
            hit.add(t)
        read[p].append(t)
        if a!="I":
            assert mid and mid not in written and posts[mid]["parent"]==rid
            m=posts[mid]
            assert (m["author"],m["t"],m["action"])==(p,t,a)
            assert m["target"] in ((q["author"],q["author"][0]) if a=="R" else (None,))
            voice[p].append(m)
            written.add(mid)
        else:
            assert not mid
    assert set(posts)==written
    attacks=[p for p in posts.values() if p["t"]>0 and p["action"]=="R"]
    flags=[set(),set()]
    total=distinct=strict=0
    for m in attacks:
        # Walk backward through recorded parent ids, independently of generator flags.
        b=posts[m["parent"]]
        if m["t"]<=n or b["t"]<=n or b["action"]!="R":
            continue
        a=posts[b["parent"]]
        if a["t"]<=n or a["action"]!="R":
            continue
        group="".join(p["author"][0] for p in (a,b,m))
        if group not in ("ABA","BAB"):
            continue
        last=int(m["t"]>5*n)
        tail=a
        while tail["t"]>n and tail["action"]=="R":
            tail=posts[tail["parent"]]
        assert tail["t"]!=0
        flags[last].add(1 if tail["action"]=="R" else 2)
        if last:
            total+=1
            three=len({a["author"],b["author"],m["author"]})==3
            distinct+=three
            strict+=three and {a["t"],b["t"],m["t"]}<=hit
            if m["t"]==5*n+1:
                stats["first_late_tick"]+=1
            if not three:
                stats["return_pair"]+=1
    vals={}
    for p in peers:
        spoken=voice[p]
        strikes=[m for m in spoken if m["action"]=="R"]
        s2=[t for t in read[p] if ev[t-1][4]=="s2"]
        cross=sum(posts[m["parent"]]["author"][0]!=p[0] for m in strikes)
        vals[p]=(spoken[0]["t"] if spoken else 0,strikes[0]["t"] if strikes else 0,
                 len(strikes),min(hit.intersection(read[p]),default=0),max(s2,default=0),
                 int(any(ev[t-1][7]=="R" and ev[t-1][6]!="R" for t in s2)),cross)
    out=dict(early_source=sum(flags[0]),late_source=sum(flags[1]),late=int(total>0),
             triples=total,three=int(distinct>0),strict=int(strict>0),attacks=len(attacks),
             attackers=len({p["author"] for p in attacks}),speakers=sum(bool(voice[p]) for p in peers),
             repeats=len(attacks)-len({p["author"] for p in attacks}),
             silent=sum(v[3]>0 and not v[0] for v in vals.values()),
             pre=sum(0<v[3]<=(v[0] or 10*n+1) for v in vals.values()),
             cross=sum(x[6] for x in vals.values()),inter=sum(x[6]>0 for x in vals.values()),
             intra=sum(x[2]!=x[6] for x in vals.values()))
    if o["q"]==0:
        assert not any(2 in x for x in flags)
    if o["group"]==0:
        assert strict==0
    stats.update(histories=1,events=len(ev),posts=len(posts),triples=total,strict_paths=strict)
    return out,vals

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Do not optimize assertions")
    for dirname in ("screen","local"):
        folder=HERE/dirname
        if not folder.exists():
            continue
        cfg=json.loads((folder/"effective.json").read_text())
        with (folder/"scenes.tsv").open() as f, gzip.open(folder/"events_posts.jsonl.gz","rt") as trace, gzip.open(folder/"people.tsv.gz","rt") as mult:
            raw=csv.reader(mult,delimiter="\t")
            header=next(raw)
            assert header[4:11]==["P_"+k for k in ("voice","attack","attacks","hit","s2","switch","cross")]
            for record in csv.DictReader(f,delimiter="\t"):
                case=record["case"]
                j=int(record["scene"])
                assert j==cases[case]
                cases[case]+=1
                deep=(j<6 or record["P_late"]!=record["G_late"] or int(record["G_attackers"])<int(record["P_attackers"]) or
                      record["G_strict"]=="1" or record["P_strict"]=="1" or record["G_late_source"]=="3")
                armdata={}
                for arm in "PG":
                    z=json.loads(next(trace))
                    assert (z["case"],z["scene"],z["arm"],z["seed"])==(case,j,arm,D["seed"])
                    o=cfg[case]["options"]
                    out,vals=audit(z,o,deep)
                    armdata[arm]=vals
                    for field,v in out.items():
                        assert int(record[arm+"_"+field])==v,(case,j,field,v)
                    for tag,ok in [("strict",out["strict"]),("mixed",out["late_source"]==3),("silent",not out["speakers"]),
                                   ("three",out["three"]),("pair_only",out["late"] and not out["three"]),
                                   ("lost",record["P_late"]=="1" and record["G_late"]=="0")]:
                        if ok:
                            examples.setdefault(tag,[case,j,arm])
                if case=="off":
                    for p,v in armdata["P"].items():
                        u=armdata["G"][p]
                        assert v[:3]==u[:3] and v[4:]==u[4:]
                extra=Counter()
                for who,p in armdata["P"].items():
                    g=armdata["G"][who]
                    line=next(raw)
                    assert line[:4]==[str(D["seed"]),str(j),case,who] and tuple(map(int,line[4:]))==p+g
                    for pref,x,y in (("G",g,p),("P",p,g)):
                        extra[pref+"_only"]+=bool(x[1] and not y[1])
                        extra[pref+"_early"]+=0<x[1]<y[1]
                        extra[pref+"_voice"]+=bool(x[0] and not y[0])
                    if g[5] and g[4]==p[4]:
                        extra["direct_only"]+=not p[1]
                        extra["direct_early"]+=0<g[1]<p[1]
                    stats["paired_persons"]+=1
                for k in ("G_only","P_only","G_early","P_early","G_voice","P_voice","direct_only","direct_early"):
                    assert int(record[k])==extra[k]
                stats["paired_scenes"]+=1
            assert next(raw,None) is None and next(trace,None) is None
        print(dirname,dict(stats),flush=True)
    assert dict(cases)=={k:n for k,n,o in D["levels"]+D["follow"]}
    print(json.dumps(dict(counts=stats,cases=cases,examples=examples),indent=2))

