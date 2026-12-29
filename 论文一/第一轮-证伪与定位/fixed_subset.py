"""Descriptive subset check using the stored histories only."""
from pathlib import Path
HOME=Path(__file__).resolve().parent
from collections import Counter
import csv,json,gzip
def read(p):
  with open(HOME/p) as f: return [x for x in csv.DictReader(f,delimiter="\t") if x["case"]=="fixed"]
rows=read("screen/scenes.tsv")
important={int(x["scene"]) for x in rows if x["G_late"]=="1" and x["P_late"]=="0"}
print("strict changes",Counter((r["P_strict"],r["G_strict"]) for r in rows))
print("onlyG, three, strict, active P, src", Counter((r["G_three"],r["G_strict"],int(r["P_speakers"])>0,r["G_late_source"]) for r in rows if int(r["scene"]) in important))
print("resp",len(important),sorted(important))
with gzip.open(HOME/"screen/events_posts.jsonl.gz","rt") as src:
 groups=Counter()
 for line in src:
  if '"case":"fixed"' not in line:continue
  z=json.loads(line)
  if z["scene"] not in important: continue
  m={q['id']:q for q in z['posts']}
  strikes={q['author'] for q in m.values() if q["t"]>0 and q['action']=="R"}
  if z['arm']=="P":
   prior=strikes;continue
  late=[]
  for q in m.values():
   if q['t']<41:continue
   b=m[q['parent']];a=m[b['parent']]
   if a['t']>8 and all(y['action']=='R' for y in [a,b,q]) and a['author'][0]==q['author'][0]!=b['author'][0]:
    late.append({y['author'] for y in (a,b,q)})
  groups[(any(t-prior for t in late),any(t.isdisjoint(prior) for t in late))]+=1
  print(z['scene'],[sorted(t) for t in late],sorted(prior))
 print("any onlyG, all onlyG in some triple",dict(groups))
