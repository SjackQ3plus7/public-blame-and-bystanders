"""Read the frozen tables and actual reading paths. No model or generator imports."""
import csv
import gzip
import json
from collections import Counter
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
SCREEN = ROOT / "论文一/第一轮-证伪与定位/screen"
VERIFY = ROOT / "论文一/第二轮-v0.2/verify.py"
SEED = 7294311


def scenes():
    rows = {"fixed": {}, "base": {}}
    with (SCREEN / "scenes.tsv").open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            k, i = r.pop("case"), int(r.pop("scene"))
            if k in rows:
                assert int(r.pop("seed")) == SEED and i not in rows[k]
                rows[k][i] = {a: int(v) for a, v in r.items()}
    assert all(set(subset) == set(range(1024)) for subset in rows.values())
    return rows["fixed"], rows["base"]


def check_counts(fixed, base):
    def yes(col):
        return {i for i, r in fixed.items() if r[col]}

    p, g = yes("P_late"), yes("G_late")
    a, b = yes("P_speakers"), yes("G_speakers")
    added = g - p
    assert 446 in added and 509 in p & g
    assert (len(p), len(g), len(added), len(p - g)) == (166, 181, 15, 0)
    assert yes("P_strict") == yes("G_strict") and len(yes("P_strict")) == 20
    assert p <= a and g <= b and a <= b and (len(a), len(b)) == (811, 839)
    assert (len(added - a), len(added & a & b), len(g & a & b)) == (7, 8, 174)
    assert len((added & a) - yes("P_attackers")) == 5
    print(f"全部配对 {len(p)}→{len(g)}，仅 G {len(added)}，仅 P {len(p-g)}，严格判据同一 {len(yes('P_strict'))} 场")
    print(f"各臂有帖 {len(g)}/{len(b)} − {len(p)}/{len(a)} = {100*(len(g)/len(b)-len(p)/len(a)):.2f} 个百分点")
    print(f"双方有帖 {len(added & a & b)}/{len(a & b)} = {100*len(added & a & b)/len(a & b):.2f} 个百分点，排除 {len(added-a)}/{len(added)} 场")

    def sources(rows):
        return Counter((r["P_late_source"], r["G_late_source"]) for r in rows.values())

    t, pool = sources(fixed), sources(base)
    assert t == {(0, 0): 843, (0, 2): 6, (0, 1): 9, (2, 2): 112, (2, 3): 1, (1, 1): 50, (3, 3): 3}
    assert (pool[0, 2], pool[0, 1], pool[0, 3]) == (4, 3, 0)
    before = sum(v for (x, _), v in t.items() if x == 2)
    after = sum(v for (_, y), v in t.items() if y == 2)
    print(f"从无到仅新/仅旧：固定网 {t[0,2]}/{t[0,1]}，公共池 {pool[0,2]}/{pool[0,1]}。仅新 {before}→{after}，净增 {after-before}")
    return added


def check_paths(fixed, added):
    # Reconstruct the two histories by key, without assuming adjacent rows.
    audit = runpy.run_path(str(SCREEN.parent / "audit_traces.py"))["audit"]
    options = json.loads((SCREEN / "effective.json").read_text(encoding="utf-8"))["fixed"]["options"]
    traces = {}
    with gzip.open(SCREEN / "events_posts.jsonl.gz", "rt", encoding="utf-8") as f:
        for line in f:
            if '"case":"fixed"' not in line:
                continue
            z = json.loads(line)
            i, arm = z["scene"], z["arm"]
            if i not in added and i != 509:
                continue
            assert z["seed"] == SEED and z["case"] == "fixed" and (i, arm) not in traces
            # Reuse the frozen read, parent, author and origin checks on the selected histories.
            out, persons = audit(z, options, False)
            assert all(fixed[i][arm + "_" + k] == value for k, value in out.items())
            attackers = {name for name, values in persons.items() if values[1] > 0}
            posts = {m["id"]: m for m in z["posts"]}
            if i == 446:
                e = z["events"][6]
                assert e[1] == "A2" and e[4] == "s2" and e[6:8] == ["I", "I" if arm == "P" else "R"]
                if arm == "P":
                    assert not out["speakers"]
                else:
                    chain = [posts["m" + str(t)] for t in (7, 13, 27, 35, 46, 49, 64)]
                    assert [m["parent"] for m in chain] == ["s2"] + [m["id"] for m in chain[:-1]]
                    assert [m["author"] for m in chain] == "A2 A1 B1 A3 B2 A3 B2".split()
                    assert "".join(m["action"] for m in chain) == "RCCCRRR"
                    print("446  P 无帖，G 实读路径 s2 →", " → ".join(m["id"] for m in chain))

            # A qualifying triple follows actual parents, not consecutive timestamps.
            triples = []
            for c in posts.values():
                if c["t"] <= 40 or c["action"] != "R":
                    continue
                b = posts[c["parent"]]
                a = posts[b["parent"]]
                if a["t"] <= 8 or a["action"] != "R" or b["action"] != "R":
                    continue
                if a["author"][0] == c["author"][0] != b["author"][0]:
                    triples.append({m["author"] for m in (a, b, c)})
            assert len(triples) == out["triples"]
            traces[i, arm] = attackers, triples, out["late_source"]

    for i, expect in [(446, (0, 2)), (509, (2, 3))]:
        assert tuple(traces[i, arm][2] for arm in "PG") == expect
    print("509  仅新起→混合，两臂已有接力")
    extra = []
    for i in sorted(added):
        prior = traces[i, "P"][0]
        newcomers = [authors - prior for authors in traces[i, "G"][1]]
        assert any(newcomers), i
        if prior:
            extra.append(i)
            print(i, "P 攻击者", sorted(prior), "G 各三连中 P 未攻击者", [sorted(x) for x in newcomers])
    assert extra == [324, 680, 928]
    print(f"新增 {len(added)} 场均有新增者进入至少一条接力，{len(added)-len(extra)} 场 P 无人攻击，另 {len(extra)} 场有额外逐人证据")


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--traces"]):
        raise SystemExit("Run without -O: python -B -X utf8 check_brief.py [--traces]")
    # Require the v1.0 release manifest before invoking the original verifier.
    manifest = VERIFY.with_name("evidence.sha256").read_text(encoding="utf-8").splitlines()
    assert len(manifest) == len({line.split("  ", 1)[1] for line in manifest}) == 51
    runpy.run_path(str(VERIFY), run_name="__main__")
    fixed, base = scenes()
    check_paths(fixed, check_counts(fixed, base))
    print("OK: paired opening checks passed")
