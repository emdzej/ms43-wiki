# Render markdown snippets from data/*.json into research/.../comms/snippets/.
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.abspath(os.path.join(R, '../../..'))
sys.path.insert(0, os.path.join(R, 'scripts'))
from translations import EN
J = json.load(open(os.path.join(WIKI, 'data/sgbd_jobs.json')))
F = json.load(open(os.path.join(WIKI, 'data/fault_codes.json')))
P = json.load(open(os.path.join(WIKI, 'data/pinout.json')))
OUT = os.path.join(R, 'snippets'); os.makedirs(OUT, exist_ok=True)
def w(name, text): open(os.path.join(OUT, name), 'w').write(text.rstrip() + '\n')
def esc(s): return (s or '').replace('|', '\\|').replace('<', '&lt;')
def fmtnum(x):
    if x is None: return '?'
    if x == int(x) and abs(x) < 1e6: return str(int(x))
    return ('%.8f' % x).rstrip('0').rstrip('.')
def scale(f):
    a, b = f['factor'], f['offset']
    s = 'raw' if a == 1 else ('raw × %s' % fmtnum(a) if a >= 0 else '−raw × %s' % fmtnum(-a))
    if b: s += (' − %s' % fmtnum(-b)) if b < 0 else (' + %s' % fmtnum(b))
    return s

# ---------- job groups
def group(n):
    if n.startswith('FS_'): return 'fault'
    if 'SYSTEMCHECK' in n or n.startswith(('STATUS_VERSTELLZEIT', 'STATUS_DICHTHEIT')): return 'check'
    if n in ('STATUS_PROG_STAT_EWS', 'STEUERN_SYNC_MODE', 'STATUS_SYNC_MODE', 'MEHRFACHSTARTWERTABGLEICH'): return 'ews'
    if n.startswith('STEUERN_'): return 'act'
    if '_ABGLEICH_' in n: return 'trim'
    if n.startswith('ADAPT_') or n.endswith('_LOESCHEN') or n.startswith('KW_GEBER'): return 'adapt'
    if n.startswith('STATUS_') and n not in ('STATUS_DATENSATZ', 'STATUS_CODIER_CHECKSUMME'): return 'status'
    return 'ident'
TITLES = [('ident', 'Identification, session and memory'), ('fault', 'Fault memory'), ('status', 'Live data (STATUS_*)'),
          ('check', 'System checks'), ('act', 'Actuator tests (STEUERN_*)'), ('trim', 'Trim adjustments'),
          ('adapt', 'Adaptation and counter resets'), ('ews', 'EWS 3')]
def results(j):
    names = [r['name'] for r in j['results'] if r['name'] != 'JOB_STATUS']
    # collapse STATUS_x / STAT_x duplicates
    seen = []; 
    for n in names:
        k = re.sub(r'^STATUS_', 'STAT_', n)
        if k not in seen: seen.append(k)
    if not seen: return '–'
    s = ', '.join('`%s`' % x for x in seen[:4])
    return s + (' +%d more' % (len(seen) - 4) if len(seen) > 4 else '')
def args(j):
    return ', '.join('`%s`' % a['name'] for a in j['arguments']) or '–'
def tel(j):
    t = j['telegrams']
    if not t: return '–'
    return '<br>'.join('`%s`' % x for x in t)
out = []
for g, title in TITLES:
    rows = [j for j in J['jobs'] if group(j['name']) == g]
    out.append('### %s (%d)\n' % (title, len(rows)))
    out.append('| Job | Request | Arguments | Results | SGBD comment |\n|---|---|---|---|---|')
    for j in rows:
        name = '`%s`' % j['name'] + (' ¹' if j['used_in_inpa'] else '')
        out.append('| %s | %s | %s | %s | %s |' % (name, tel(j), args(j), results(j), esc(j['comment'])))
    out.append('')
w('jobs.md', '\n'.join(out))

# ---------- status blocks (BETRIEBSWTAB grouped by telegram)
blocks = {}
for f in J['betriebswtab']:
    if f['data_type'] in ('arg',) or not f['telegram'] or 'X' in f['telegram']: continue
    blocks.setdefault(f['telegram'], []).append(f)
order = sorted(blocks, key=lambda t: (t.split()[2], t.split()[3] if len(t.split()) > 3 else ''))
out = []
for t in order:
    rows = sorted(blocks[t], key=lambda f: (f['byte'], f['name']))
    seen = set(); body = []
    for f in rows:
        key = (f['name'], f['byte'], f['factor'], f['offset'])
        if key in seen: continue
        seen.add(key)
        w_ = 2 if f['data_type'] in ('u16be', 'u16le', 's16be', 's16le') else 1
        rng = str(f['byte']) if w_ == 1 else '%d–%d' % (f['byte'], f['byte'] + 1)
        body.append('| %s | `%s` | %s | %s | %s | `%s` |' % (rng, f['name'], f['data_type'], scale(f), esc(f['unit']) or '–', f['job']))
    out.append((t, '#### `%s`\n\n| Bytes | Name | Type | Value | Unit | Job |\n|---|---|---|---|---|---|\n%s\n' % (t, '\n'.join(body))))
w('blocks_0b.md', '\n'.join(x for t, x in out if t.split()[2] == '0B'))
w('blocks_other.md', '\n'.join(x for t, x in out if t.split()[2] != '0B'))

# ---------- ADC channels
out = ['| Channel | Job(s) | Request |', '|---|---|---|']
ch = {}
for j in J['jobs']:
    for t in j['telegrams']:
        if t.startswith('12 09 0B 02 0E'):
            ch.setdefault(t.split()[-1], []).append(j['name'])
for c in sorted(ch):
    out.append('| `0x%s` | %s | `12 09 0B 02 0E 00 00 %s` |' % (c, ', '.join('`%s`' % n for n in ch[c]), c))
w('adc.md', '\n'.join(out))

# ---------- actuators
argrows = {}
for f_ in J['betriebswtab']:
    if f_['data_type'] == 'arg': argrows.setdefault(f_['job'], []).append(f_)
out = ['| Job | Request | Argument | Encoding (SGBD) |', '|---|---|---|---|']
for j in J['jobs']:
    if group(j['name']) != 'act': continue
    enc = ''
    fl = argrows.get(j['name']) or (argrows.get('STEUERN_EV_x') if re.match(r'STEUERN_EV_\d_ARG', j['name']) else None) or []
    enc = '; '.join('`%s`: value / %s %s' % (f['name'], fmtnum(f['factor']), esc(f['unit'])) for f in fl)
    out.append('| `%s` | %s | %s | %s |' % (j['name'], tel(j), args(j), enc or '–'))
w('actuators.md', '\n'.join(out))

# ---------- bits
def bits_tbl(rows):
    o = ['| Byte | Mask | Value | Name |', '|---|---|---|---|']
    for b in rows: o.append('| %d | `%s` | `%s` | `%s` |' % (b['byte'], b['mask'], b['value'], b['name']))
    return '\n'.join(o)
names = [b['name'] for b in J['bits']]
i_fgr = names.index('STAT_ENDSTUFE_DK')
i_dig = names.index('STAT_S_KO')
w('bits_config.md', bits_tbl(J['bits'][:i_dig]))
w('bits_digital.md', bits_tbl(J['bits'][i_dig:i_fgr]))
w('bits_fgr.md', bits_tbl(J['bits'][i_fgr:]))
w('bits_obd.md', bits_tbl(J['obd_bits']))
w('jobresult.md', '\n'.join(['| Status | Text |', '|---|---|'] + ['| `%s` | `%s` |' % (r['status'], r['text']) for r in J['jobresult'] if r['status'] != '0xXY']))

# ---------- faults
out = ['| Code | Hex | BMW text (SGBD) | English | Fault types, bits 0–3 (set) | Environment conditions (UW 1–4) |', '|---|---|---|---|---|---|']
for f in F['faults']:
    envs = ', '.join('`%s`' % e['name'] for e in f['environment'] if e) or '–'
    tb = f['fault_type_bits'] or {}
    types = '; '.join('%d: %s' % (i, tb['bit%d' % i]['set']) for i in range(4) if tb.get('bit%d' % i, {}).get('set')) or '–'
    out.append('| %03d | `%s` | %s | %s | %s | %s |' % (f['code'], f['hex'], esc(f['text']), esc(EN[f['code']]), esc(types), envs))
w('faults.md', '\n'.join(out))
out = ['| ID | Name | Unit | Value |', '|---|---|---|---|']
for e in F['environment_conditions']:
    out.append('| `%s` | `%s` | %s | %s |' % (e['id'], e['name'], esc(e['unit']), scale(e)))
w('envs.md', '\n'.join(out))
out = ['| ID | Text |', '|---|---|'] + ['| `%s` | %s |' % (t['id'].replace('0X', '0x'), esc(t['text'])) for t in F['fault_type_texts'] if t['text'] != '@']
w('arttexte.md', '\n'.join(out))

# ---------- pinout
for c in P['connectors']:
    rows = [p for p in P['pins'] if p['connector'] == c['id']]
    o = ['| Pin | Type | Signal | Connects to | Variant differences |', '|---|---|---|---|---|']
    for p in rows:
        groups = {}
        for k, v in p['variants'].items():
            txt = '%s%s' % (('[%s] ' % v['type']) if v['type'] else '', v['signal'] + (' → ' + v['connects_to'] if v['connects_to'] else ''))
            groups.setdefault(txt, []).append(k)
        def label(ks):
            if len(ks) == 2 and all(k.startswith('automatic') for k in ks): return 'automatic'
            if len(ks) == 2 and all(k.startswith('manual') for k in ks): return 'manual'
            if len(ks) == 2 and all(k.endswith('from 2001/09') for k in ks): return 'from 2001/09'
            return ' and '.join(ks)
        var = '; '.join('**%s:** %s' % (label(ks), txt) for txt, ks in groups.items())
        o.append('| %d | %s | %s | %s | %s |' % (p['pin'], p['type'] or '–', esc(p['signal']), esc(p['connects_to']) or '–', esc(var) or ''))
    w('pins_%s.md' % c['id'], '\n'.join(o))
print('ok', os.listdir(OUT))
