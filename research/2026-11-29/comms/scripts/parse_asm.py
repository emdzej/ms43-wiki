import re, sys, json
lines = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
jobs = {}; order=[]; cur=None
for ln in lines:
    m = re.match(r'^(\w+) @ 0x([0-9A-F]+)$', ln)
    if m:
        cur = m.group(1); order.append(cur)
        jobs[cur] = dict(addr=m.group(2), arrays=[], tabs=[], seeks=[], ergs=[], strs=[], ops=set())
        last_str=None; continue
    if cur is None: continue
    j = jobs[cur]
    m = re.search(r'\]\s+(\w+)\s*(.*)$', ln)
    if not m: continue
    op, rest = m.group(1), m.group(2)
    j['ops'].add(op)
    for a in re.findall(r'\{([^}]*)\}', rest):
        bs = re.findall(r'\$([0-9A-F]{2})\.B', a)
        if bs: 
            s=' '.join(bs)
            if s not in j['arrays']: j['arrays'].append(s)
    sm = re.match(r'move\s+S1,"(.*)"$', rest) if op=='move' else None
    if op=='move':
        sm = re.match(r'S\d+,"(.*)"$', rest)
        if sm: last_str = sm.group(1); j['strs'].append(last_str)
    if op=='tabset':
        t = re.match(r'"(.*)"', rest)
        if t: j['tabs'].append(t.group(1))
    if op=='tabseek':
        t = re.match(r'"(\w+)",S1', rest)
        if t and t.group(1)=='NAME' and j['tabs'] and j['tabs'][-1].lower()=='betriebswtab':
            if last_str and last_str not in j['seeks']: j['seeks'].append(last_str)
    if op in ('ergs','ergr','ergi','ergl','ergd','ergw','ergb','ergy','ergc'):
        t = re.match(r'"(\w+)"', rest)
        if t and t.group(1) not in j['ergs']: j['ergs'].append(t.group(1))
for k in jobs: jobs[k]['ops']=sorted(jobs[k]['ops'])
json.dump({'order':order,'jobs':jobs}, open(sys.argv[2],'w'), indent=1)
print(len(order))
