import re, sys, json
src = open(sys.argv[1], encoding='utf-8', errors='replace').read()
# split jobs
parts = re.split(r'\njob \(\n', src)
jobs = []
for p in parts[1:]:
    hdr, _, body = p.partition('\n)\n')
    name = re.search(r'name\s*:\s*(\w+);', hdr).group(1)
    cm = re.search(r'comment\s*:\s*"(.*)";', hdr)
    args = re.findall(r'argument\s*:\s*(\w+),\s*(\w+)(?:,\s*"(.*?)")?;', hdr)
    res = re.findall(r'result\s*:\s*(\w+),\s*(\w+)(?:,\s*"(.*?)")?;', hdr)
    arrays = re.findall(r'\{(0x[0-9A-Fa-f]{2}(?:, 0x[0-9A-Fa-f]{2})*)\}', body)
    tels = []
    for a in arrays:
        b = [x[2:].upper() for x in a.split(', ')]
        s = ' '.join(b)
        if b[0] == '12' and s not in tels:
            tels.append(s)
    tabs = sorted(set(re.findall(r'tabset\("(\w+)"\)', body)))
    xfn = sorted(set(re.findall(r'\b(x\w+)\(', body)))
    strs = re.findall(r'S\d+ = "([^"]*)";', body)
    jobs.append(dict(name=name, comment=cm.group(1) if cm else '', args=[{'name':a,'type':t,'comment':c} for a,t,c in args],
                     results=[{'name':a,'type':t,'comment':c} for a,t,c in res], telegrams=tels, tables=tabs, calls=xfn, strings=strs, lines=body.count('\n')))
json.dump(jobs, open(sys.argv[2],'w'), indent=1, ensure_ascii=False)
print(len(jobs))
