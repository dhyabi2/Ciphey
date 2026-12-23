# cpu.py ROUNDS THREADS NAME=BIN... : user+sys CPU and wall of each binary on cases, rotating the order
import tomllib, subprocess, time, os, sys, tempfile, shutil, resource, math, statistics
W=os.environ['W']; rounds=int(sys.argv[1]); th=sys.argv[2]; bins=[a.split('=') for a in sys.argv[3:]]
allc=tomllib.load(open(W+'/ciphey/benches/data/search.toml','rb'))['case']
want=os.environ.get('CASES','').split(',')
cases=[c for c in allc if (c['name'] in want if want!=[''] else c['kind']=='no_solution')]
def run(b,text):
    h=tempfile.mkdtemp(dir=os.environ['TMPDIR']); os.mkdir(h+'/.ciphey'); shutil.copy(W+'/ciphey/benches/data/config.toml',h+'/.ciphey/')
    env=dict(os.environ,HOME=h)
    if th!='0': env['RAYON_NUM_THREADS']=th
    a=resource.getrusage(resource.RUSAGE_CHILDREN); t=time.time()
    subprocess.run([b,'-d','-c','20','-t',text],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env=env)
    e=time.time()-t; z=resource.getrusage(resource.RUSAGE_CHILDREN); shutil.rmtree(h)
    return z.ru_utime+z.ru_stime-a.ru_utime-a.ru_stime, e
data={(c['name'],n):[] for c in cases for n,_ in bins}
for r in range(rounds):
    for c in cases:
        for i in range(len(bins)):
            n,b=bins[(i+r)%len(bins)]; data[c['name'],n].append(run(b,c['input']))
base=bins[0][0]
for m,label in ((0,'cpu'),(1,'wall')):
    for c in cases:
        line=f"{label:4} {c['name']:22}"
        for n,_ in bins:
            v=[x[m] for x in data[c['name'],n]]
            lr=[math.log(x[m]/y[m]) for x,y in zip(data[c['name'],n],data[c['name'],base])]
            ci=1.96*statistics.stdev(lr)/math.sqrt(len(lr)) if len(lr)>1 else 0
            line+=f"  {n} {statistics.median(v)*1000:7.0f} ms x{math.exp(statistics.mean(lr)):.3f} ({math.exp(statistics.mean(lr)-ci):.3f}-{math.exp(statistics.mean(lr)+ci):.3f})"
        print(line)
