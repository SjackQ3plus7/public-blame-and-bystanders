"""Trace pre-specified patterns; all time indices refer to room-wide visits."""
import csv
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
V = ROOT / "论文一/第一轮-证伪与定位"
H = ROOT / "阶段七-旁人加入与冲突延续"
sys.path.insert(0, str(H))
import engine

SEEDS = (720281, 720282, 7294311)
N = 1024


def replay(seed, scene):
    c = engine.config()
    plan = engine.plan(c, seed, scene)
    play = engine.scene_player()
    pair = {}
    for side in "PG":
        events, posts = play(c, plan, "fixed", side, "quiet")
        fields = ("t", "reader", "profile", "status", "read_id",
                  "hit", "raw", "action", "created_id")
        pair[side] = dict(events=[[e[k] for k in fields] for e in events.values()],
                          posts=list(posts.values()))
    return pair


def paths(arm):
    events = arm["events"]
    by_id = {m["id"]: m for m in arm["posts"]}
    assert len(events) == 80 and len(by_id) == len(arm["posts"])
    assert set(by_id) == {"s1", "s2"} | {e[8] for e in events if e[8]}
    chains = []
    for m in arm["posts"][2:]:
        t = m["t"]
        e = events[t-1]
        parent = by_id[m["parent"]]
        assert (e[0], e[1], e[3], e[4], e[7], e[8]) == (
            t, m["author"], "read", m["parent"], m["action"], m["id"])
        assert parent["t"] < t <= (parent["t"]+16 if parent["t"] else 8)
        if t < 41 or m["action"] != "R":
            continue
        branch = [m]
        while branch[-1]["parent"] and branch[-1]["t"]:
            branch.append(by_id[branch[-1]["parent"]])
        branch.reverse()
        if len(branch) < 4:
            continue
        a,b,c = branch[-3:]
        if (a["t"] > 8 and a["action"] == b["action"] == "R" and
                a["author"][0] == c["author"][0] != b["author"][0]):
            chains.append(branch)
    return chains


def source(branch):
    for m in reversed(branch[1:]):
        if m["action"] == "C":
            return "new"
        if m["t"] <= 8:
            return "old"
    raise ValueError(branch)


def anchored(pair, branch):
    if len(pair["P"]["posts"]) != 2 or branch[0]["id"] != "s2":
        return False
    t = branch[1]["t"]
    p,g = (pair[a]["events"][t-1] for a in "PG")
    return (p[:5] == g[:5] and p[4] == "s2" and not p[5] and g[5]
            and p[6] == g[6] == p[7] == "I" and g[7] == "R"
            and any(m["action"] == "C" for m in branch[2:]))


def inspect_pair(pair):
    p,g = (paths(pair[side]) for side in "PG")
    assert [e[:3] for e in pair["P"]["events"]] == [e[:3] for e in pair["G"]["events"]]
    only = not p and {source(b) for b in g} == {"new"}
    hits = []
    if only:
        for branch in g:
            if not anchored(pair, branch):
                continue
            tail = "".join(m["action"] for m in branch[2:])
            count = len(tail)-len(tail.lstrip("C"))
            clean = count if tail[count:] == "R"*(len(tail)-count) else 0
            hits.append((clean, branch))
    return p,g,only,hits


def frozen():
    pairs = {}
    with gzip.open(V/"screen/events_posts.jsonl.gz", "rt", encoding="utf8") as f:
        for line in f:
            if '"case":"fixed"' not in line:
                continue
            z = json.loads(line)
            assert z["seed"] == 7294311 and z["case"] == "fixed"
            pair = pairs.setdefault(z["scene"], {})
            assert z["arm"] not in pair
            pair[z["arm"]] = dict(events=z["events"], posts=z["posts"])
    assert set(pairs) == set(range(N))
    return pairs


def history():
    with gzip.open(H/"独立验证/逐场.tsv.gz", "rt", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f,delimiter="\t")
                if r["rule"] == "quiet" and r["route"] == "fixed"]
    d = {(int(r["seed"]), int(r["scene"]), r["scope"]): r for r in rows}
    assert len(d) == len(rows) == 4*N
    return d


def original_data():
    d = history()
    with gzip.open(HERE/"history-pairs.jsonl.gz","rt", encoding="utf-8") as src:
        saved = {(x["seed"],x["scene"]):x["pair"] for x in map(json.loads,src)}
    for seed in SEEDS[:2]:
        for i in range(N):
            a,b = (d[seed,i,k] for k in "PG")
            counts = [int(a["late"]), int(b["late"])]
            pair = None
            if counts[0] != counts[1]:
                pair = saved.pop((seed,i))
                if "--check-replay" in sys.argv:
                    assert pair == replay(seed,i)
                for side, ref in zip("PG", (a,b)):
                    arm = pair[side]
                    posts = arm["posts"][2:]
                    chains = paths(arm)
                    assert len(posts) == int(ref["posts"])
                    assert len({m["author"] for m in posts}) == int(ref["speakers"])
                    assert sum(m["action"] == "R" for m in posts) == int(ref["attacks"])
                    assert len({m["author"] for m in posts if m["action"]=="R"}) == int(ref["attackers"])
                    assert len(chains) == int(ref["chains"])
                    if chains:
                        assert [m["t"] for m in chains[0][-3:]] == [int(ref["first_"+k]) for k in "abc"]
            yield seed, i, counts, pair
    assert not saved
    for i,pair in sorted(frozen().items()):
        yield SEEDS[2], i, [int(bool(paths(pair[a]))) for a in "PG"], pair


def summarize(data):
    totals = {}
    cases = []
    for seed,i,counts,pair in data:
        row = totals.setdefault(seed, [0]*9)
        assert i == row[0]
        row[0] += 1
        row[1] += counts[0]
        row[2] += counts[1]
        if counts[0] == counts[1]:
            continue
        p,g,only,hits = inspect_pair(pair)
        assert counts == [int(bool(p)),int(bool(g))]
        ge3, eq3 = any(k >= 3 for k,_ in hits), any(k == 3 for k,_ in hits)
        for j, x in enumerate([bool(g),bool(p),only,bool(hits),ge3,eq3],3):
            row[j] += int(x)
        chain = next((b for k,b in hits if k==3),next((b for k,b in hits if k>=3),
                     hits[0][1] if hits else (g or p)[0]))
        cases.append([seed,i, "G" if g else "P",len(pair["P"]["posts"])-2,
                      *map(int,[only,bool(hits),ge3,eq3]),
                      " ".join(str(m["t"])+m["author"]+m["action"] for m in chain[1:])])
    assert all(r[0]==N and r[2]-r[1]==r[3]-r[4] for r in totals.values())
    return totals, cases


def extra_data():
    for seed in range(7294312,7294316):
        with gzip.open(HERE/f"fixed-{seed}.jsonl.gz","rt",encoding="utf8") as src:
            for i,line in enumerate(src):
                record = json.loads(line)
                assert (record["seed"],record["scene"]) == (seed,i)
                pair = record["pair"]
                counts = []
                for a in "PG":
                    arm = pair[a]
                    chains = paths(arm)
                    score = arm["score"]
                    flags = {source(b) for b in chains}
                    assert len(chains) == score["triples"]
                    assert int(bool(chains)) == score["late"]
                    assert int("old" in flags) + 2*int("new" in flags) == score["late_source"]
                    assert int(bool(arm["posts"][2:])) == int(bool(score["speakers"]))
                    counts.append(score["late"])
                yield seed,i,counts,pair


def tables():
    from itertools import chain
    totals,cases = summarize(chain(original_data(),extra_data()))
    assert list(totals)==list(SEEDS)+list(range(7294312,7294316))
    summary = [["seed","pairs","P_late","G_late","only_G","only_P","only_G_new","pattern","at_least_3","exactly_3"]]
    summary += [[s,*r] for s,r in totals.items()]
    case_table = [["seed","scene","only_side","P_posts","only_G_new","pattern","at_least_3","exactly_3","example_path"], *cases]
    return {"逐种子.tsv":summary,"逐场路径.tsv":case_table}


if __name__ == "__main__":
    import io
    for file,tab in tables().items():
        buf = io.StringIO()
        csv.writer(buf, delimiter="\t",lineterminator="\n").writerows(tab)
        rendered = buf.getvalue()
        if sys.argv[1:] == ["--export"]:
            with (HERE/file).open("x",encoding="utf-8",newline="") as f:
                f.write(rendered)
        else:
            assert sys.argv[1:] in ([],["--check-replay"])
            assert (HERE/file).read_text("utf-8")==rendered
        print(file,"OK",len(tab)-1)
        if file=="逐种子.tsv":
            print(rendered)
        else:
            for row in tab[1:]:
                if row[7]:
                    print(*row)
