"""One bounded, fixed-network seed replication. Use an empty destination."""
import gzip
import json
import sys
from paths_check import V, HERE, N, SEEDS, frozen

sys.path.insert(0,str(V))
import run as original


def generate():
    opt = dict(original.D["defaults"], route="fixed")
    assert original.SEED == SEEDS[-1] == 7294311
    assert ("fixed", N, {"route":"fixed"}) in [tuple(x) for x in original.D["levels"]]
    config = original.config(opt)

    def play(seed, i):
        original.model.unit.cache_clear()
        plan = original.model.make_plan(config,seed,i)
        pair = {}
        for arm in "PG":
            score, _, events, posts = original.run(plan,config,opt,arm)
            pair[arm] = dict(events=events,posts=posts,score=score)
        return pair

    baseline = frozen()
    for i in (0,446,509,1023):
        for side,material in play(original.SEED,i).items():
            for key in ("events","posts"):
                assert material[key] == baseline[i][side][key]
    del baseline
    for seed in range(7294312,7294316):
        with gzip.open(HERE/f"fixed-{seed}.jsonl.gz","xt",encoding="utf8",compresslevel=5) as out:
            for i in range(N):
                record = dict(seed=seed,scene=i,pair=play(seed,i))
                out.write(json.dumps(record,separators=(",",":"))+"\n")
        print(seed, N, "pairs saved",flush=True)


if __name__ == "__main__":
    generate()
