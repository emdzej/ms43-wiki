# Heuristic linear simulation of telegram construction in an ediabasx asm dump.
# Output per job: {"sent": [...], "origins": [...]} where origins are the literal
# templates the sent telegrams were built from.
import re, sys, json
lines = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
out = {}; cur = None; st = None
REG = re.compile(r'^[LIB]\d$')
def lit(s): return re.findall(r'\$([0-9A-F]{2})\.B', s)
for ln in lines:
    m = re.match(r'^(\w+) @ 0x[0-9A-F]+$', ln)
    if m:
        cur = m.group(1); out[cur] = dict(sent=[], origins=[]); st = dict(regs={}, stack=[], S={}); continue
    if cur is None: continue
    m = re.search(r'\]\s+(\w+)\s*(.*)$', ln)
    if not m: continue
    op, rest = m.group(1), m.group(2).strip()
    ops = [x.strip() for x in re.split(r',(?![^{]*\})', rest)] if rest else []
    R = st['regs']; S = st['S']
    def val(x):
        mm = re.match(r'#\$([0-9A-F]+)\.[LIB]$', x)
        if mm: return int(mm.group(1), 16)
        if re.match(r'^L\d$', x): return R.get(x)
        return None
    if op == 'move' and len(ops) == 2:
        d, s = ops
        if re.match(r'^L\d$', d): R[d] = val(s); continue
        if re.match(r'^S\d+$', d):
            if s.startswith('{'):
                b = lit(s); S[d] = dict(b=b, o=' '.join(b))
            elif re.match(r'^S\d+$', s) and S.get(s): S[d] = dict(b=list(S[s]['b']), o=S[s]['o'])
            else: S[d] = None
            continue
        mm = re.match(r'^(S\d+)\[(L\d)\]$', d)
        if mm and s == 'B0':
            e = S.get(mm.group(1)); idx = R.get(mm.group(2)); v = R.get('L0')
            if e is not None and idx is not None:
                while len(e['b']) <= idx: e['b'].append('??')
                e['b'][idx] = ('%02X' % (v & 0xFF)) if v is not None else 'xx'
            continue
        if REG.match(d): R['L' + d[1]] = None
        continue
    if op == 'push' and ops: st['stack'].append(val(ops[0])); continue
    if op == 'pop' and ops:
        v = st['stack'].pop() if st['stack'] else None
        if re.match(r'^L\d$', ops[0]): R[ops[0]] = v
        continue
    if op == 'xsend' and len(ops) == 2:
        src = ops[1]
        if src.startswith('{'):
            b = lit(src); t = ' '.join(b); o = t
        else:
            e = S.get(src); t = ' '.join(e['b']) if e else '?'; o = e['o'] if e else None
        out[cur]['sent'].append(t)
        if o and o not in out[cur]['origins']: out[cur]['origins'].append(o)
        continue
    if ops and REG.match(ops[0]) and op not in ('comp', 'test', 'push'):
        k = ops[0]; R['L' + k[1]] = None
json.dump(out, open(sys.argv[2], 'w'), indent=1)
