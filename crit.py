# crit.py A_HOME B_HOME : geometric mean of B/A of criterion's medians, and the ids that moved most
import json, math, sys, pathlib, statistics
def load(h):
    out={}
    for p in pathlib.Path(h).glob('**/new/estimates.json'):
        out[json.load(open(p.parent/'benchmark.json'))['full_id']]=json.load(open(p))['median']['point_estimate']/1e6
    return out
a,b=load(sys.argv[1]),load(sys.argv[2]); ids=sorted(set(a)&set(b)); lr=[math.log(b[i]/a[i]) for i in ids]
ci=1.96*statistics.stdev(lr)/math.sqrt(len(lr))
print(f"{len(ids)} benchmarks, B/A {math.exp(statistics.mean(lr)):.3f} ({math.exp(statistics.mean(lr)-ci):.3f}-{math.exp(statistics.mean(lr)+ci):.3f})")
for i in sorted(ids,key=lambda i:-abs(math.log(b[i]/a[i])))[:12]: print(f"  {i}: {a[i]:.1f} -> {b[i]:.1f} ms")
