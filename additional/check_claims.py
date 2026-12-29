"""Verify person-level and per-message claims against the recorded events."""
from paths_check import V, HERE, gzip, csv, json
import collections

with gzip.open(V/'screen/people.tsv.gz','rt') as f:
 people=[r for r in csv.DictReader(f,delimiter='\t') if r['case']=='base' and r['seed']=='7294311']
assert len(people)==len({(r['scene'],r['person']) for r in people})==6144
counts=collections.Counter()
by=collections.Counter()
switch={(int(r['scene']),r['person']) for r in people if int(r['G_switch'])}
for r in people:
 a,b=[int(r[arm+'_attacks']) for arm in 'PG'];p,g=[int(r[arm+'_attack'])for arm in 'PG']
 k='both' if a*b else 'P' if a else 'G' if b else 'neither'
 counts[k,'people']+=1
 counts[k,'change']+=b-a
 counts[k,'P']+=a
 counts[k,'G']+=b
 counts[k,'repeat']+=max(0,b-1)-max(0,a-1)
 by['new' if not p*g and g else 'exit' if not p*g and p else 'same' if p==g!=0 else 'none' if p==g==0 else 'earlier' if p>g else 'later']+=1
assert (counts["both","repeat"],counts["G","repeat"],counts["P","repeat"])==(141,79,0)
assert (counts["both","people"],counts["G","people"],counts["P","people"])==(5084,81,1)
assert by==dict(same=4943,none=978,new=81,exit=1,earlier=135,later=6)
print("Repeat attack differences by paired participation:",141,79,0)
d={}
with gzip.open(V/'screen/events_posts.jsonl.gz','rt')as f:
 for line in f:
  if '"case":"base"' not in line:continue
  a=json.loads(line)
  if a["seed"]==7294311:d[a["scene"],a["arm"]]=a['events']
hits=set()
for i in range(1024):
 for p,g in zip(d[i,'P'],d[i,'G']):
  if p[4]==g[4]=='s2' and g[3]=='read' and g[1][0]=='A' and p[7]=='I' and g[7]=='R':
   assert p[:5]==g[:5] and p[5]==0 and g[5]==1 and p[6]==g[6]=='I'
   hits.add((i,g[1]))
assert switch==hits
print('direct',len(hits),collections.Counter('new' if r['P_attack']=='0' else 'early' if int(r['G_attack'])<int(r['P_attack']) else 'other' for r in people if (int(r['scene']),r['person'])in hits))

assert sum(int(r['P_attack'])==0 for r in people if (int(r['scene']),r['person']) in hits)==30
assert sum(0<int(r['G_attack'])<int(r['P_attack']) for r in people if (int(r['scene']),r['person']) in hits)==98

with (V/"screen/scenes.tsv").open(encoding="utf-8-sig") as f:
    rows={int(r["scene"]):r for r in csv.DictReader(f,delimiter="\t") if r["case"]=="fixed" and int(r["seed"])==7294311}
assert set(rows)==set(range(1024))
def group(key):
    return {k for k,r in rows.items() if int(r[key])}
added=group('G_late')-group('P_late')
assert group("P_strict")==group("G_strict") and len(group("G_strict"))==20
assert len(added)==15 and not added&group('G_strict') and len(added&group('G_three'))==8
old={k for k,r in rows.items() if int(r['G_late_source']) in (1,3)}
assert len(old)==63 and len(old&group("P_late"))==54
assert len(added-old-group('P_speakers'))==5
assert len(added-group('P_speakers'))==7
print("Fixed: same 20 strict scenes, 8 of 15 with three authors, 5 of 15 both excluded and restart-only")
with gzip.open(HERE/'fixed-7294314.jsonl.gz','rt') as f:
    record=next(a for a in map(json.loads,f) if a['scene']==902)
g=record['pair']['G']
p=record['pair']['P']
assert len(p["posts"])==2 and len(g["posts"])==15
assert [(m["t"],m["author"],m['target']) for m in g['posts'] if m['t'] in [48,64,74]]==[(48,"A1","A3"),(64,"B2","A"),(74,"A1","B")]
assert g["events"][47][4]=='m40' and g["events"][63][4]=='m48' and g["events"][73][4]=='m64'
print("Seed 7294314 scene 902: actual targets A3, A, B")
