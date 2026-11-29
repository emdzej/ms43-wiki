# Parse WDS "Pin assignments" pages (wdsx/.data/info/E46_PA6000*.md) into JSON.
import re, sys, json
def parse(path):
    txt = open(path, encoding='utf-8').read()
    secs = re.split(r'^## Pin assignments at plug connector (X\d+)\s*$', txt, flags=re.M)
    out = {}
    for i in range(1, len(secs), 2):
        conn = secs[i]; body = re.split(r'^## ', secs[i+1], flags=re.M)[0]
        lines = [l for l in body.split('\n') if l != '']
        k = next(j for j,c in enumerate(lines) if c.startswith('Measuring notes'))
        lines = lines[k+1:]
        starts=[]; expect=1
        for idx,l in enumerate(lines):
            if l.strip()==str(expect): starts.append(idx); expect+=1
        starts.append(len(lines))
        rows=[]
        for a,b in zip(starts, starts[1:]):
            grp=[x.strip() for x in lines[a+1:b]]
            rows.append(dict(pin=int(lines[a].strip()), type=grp[0] if grp else '', description=grp[1] if len(grp)>1 else '',
                             connection=grp[2] if len(grp)>2 else '', notes=' '.join(x for x in grp[3:] if x)))
        out[conn]=rows
    return out
res = {p.split('/')[-1].replace('.md',''): parse(p) for p in sys.argv[2:]}
json.dump(res, open(sys.argv[1],'w'), indent=1, ensure_ascii=False)
for k,v in res.items():
    print(k, {c:len(r) for c,r in v.items()})
