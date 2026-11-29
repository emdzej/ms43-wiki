# Build data/sgbd_jobs.json, data/fault_codes.json, data/pinout.json and markdown snippets
# from the ediabasx decompiles of MS430DS0.prg + parsed WDS pin pages.
import re, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # research/.../comms
WIKI = os.path.abspath(os.path.join(R, '../../..'))
DATA = os.path.join(WIKI, 'data')
src = open(os.path.join(R, 'MS430DS0.b2v'), encoding='utf-8').read()
asm = json.load(open(os.path.join(R, 'MS430DS0.asm.json')))
sim = json.load(open(os.path.join(R, 'MS430DS0.tel.json')))
hdr = {j['name']: j for j in json.load(open(os.path.join(R, 'MS430DS0.jobs.json')))}
ipo = set(l.strip() for l in open(os.path.join(R, 'ipo_ms430_strings.txt')))

def tab(name):
    m = re.search(r'TBEG "%s"\nHEAD (.*?)\n(.*?)\nTEND' % name, src, re.S)
    head = re.findall(r'"([^"]*)"', m.group(1))
    rows = [re.findall(r'"([^"]*)"', l) for l in m.group(2).split('\n') if l.startswith('LINE')]
    return [dict(zip(head, r)) for r in rows]

def num(s):
    s = s.strip().replace(',', '.')
    try: return float(s)
    except: return None

DT = {'1': 'bit', '2': 'u8', '3': 's8', '4': 'u16le', '5': 'u16be', '6': 's16le', '7': 's16be', '0': 'arg'}
def spaced(t):
    t = t.upper()
    return ' '.join(t[i:i+2] for i in range(0, len(t), 2))

bw = tab('BETRIEBSWTAB')
bw_fields = []
for r in bw:
    bw_fields.append(dict(name=r['NAME'], telegram=spaced(r['TELEGRAM']) if r['TELEGRAM'] else '',
        byte=int(r['BYTE']), data_type=DT.get(r['DATA_TYPE'], r['DATA_TYPE']), factor=num(r['FACT_A']), offset=num(r['FACT_B']),
        unit=r['MEAS'], job=r['JOBNAME']))
bw_by_name = {}
for f in bw_fields: bw_by_name.setdefault(f['name'], []).append(f)

jobs = []
for name in asm['order']:
    a = asm['jobs'][name]; h = hdr.get(name, {})
    sm = sim.get(name, dict(sent=[], origins=[]))
    tels = []
    for t in sm['sent']:
        if t.startswith('xx') and len(sm['origins']) == 1:
            # linear simulation lost the index register (branchy arithmetic); the
            # argument byte is the last one of the template (checked for LL_ABGLEICH_VERSTELLEN)
            t = ' '.join(sm['origins'][0].split()[:-1] + ['xx'])
        if t != '?' and t not in tels: tels.append(t)
    # literal telegrams never used as a template of a sent frame (alternative branches)
    for l in [x for x in a['arrays'] if x.startswith('12 ')]:
        if l not in sm['origins'] and l not in tels: tels.append(l)
    fields = []
    for sk in a['seeks']:
        cand = bw_by_name.get(sk, [])
        # prefer the row whose JOBNAME matches
        best = [c for c in cand if c['job'] == name] or cand[:1]
        for c in best:
            fields.append(c)
            if c['telegram'] and 'X' not in c['telegram'] and c['data_type'] != 'arg' and c['telegram'] not in tels:
                tels.append(c['telegram'])
    jobs.append(dict(name=name, comment=h.get('comment', ''), arguments=h.get('args', []), results=h.get('results', []),
                     telegrams=tels, betriebswtab=[{k: v for k, v in f.items() if k != 'job'} for f in fields],
                     tables=sorted(set(a['tabs'])), used_in_inpa=name in ipo))

meta = dict(sgbd='MS430DS0.prg', ecu='MS 43.0 fuer M54 mit EWS 3', revision='2.00', origin='BMW TI-431 Schaller',
    md5='659f08900f5fb4f3c78405c590ebf0e4', decompiler='ediabasx decompile (--source and assembly)',
    notes=['telegrams: request frames without the trailing XOR byte; "xx" = byte filled from a job argument or computed at run time',
           'betriebswtab.byte is an offset into the full response frame (0 = address, 1 = length, 2 = status)',
           'value = raw * factor + offset; data types: u8/s8, u16be/u16le, s16be/s16le, bit',
           'used_in_inpa: job name appears in the strings of NCSEXPER/SGDAT/ms430.ipo (heuristic)'])
bits = [dict(name=r['NAME'], byte=int(r['BYTE']), mask=r['MASK'], value=r['VALUE']) for r in tab('BITS')]
obd_bits = [dict(name=r['NAME'], byte=int(r['BYTE']), mask=r['MASK'], value=r['VALUE']) for r in tab('OBD_BITS')]
jobresult = [dict(status=r['SB'], text=r['STATUS_TEXT']) for r in tab('JOBRESULT')]
json.dump(dict(meta=meta, jobresult=jobresult, betriebswtab=bw_fields, bits=bits, obd_bits=obd_bits, jobs=jobs), open(os.path.join(DATA, 'sgbd_jobs.json'), 'w'), indent=1, ensure_ascii=False)

# ---------- fault codes
ort = tab('FORTTEXTE'); uw = {r['UWNR'].upper(): r for r in tab('FUMWELTTEXTE')}
art = {r['ARTNR'].upper(): r['ARTTEXT'] for r in tab('FARTTEXTE')}
amx = {r['ORT'].upper(): r for r in tab('FARTMATRIX')}
faults = []
for r in ort:
    if r['ORT'] in ('0x00', '0xXY'): continue
    code = int(r['ORT'], 16)
    envs = []
    for k in ('UW_1', 'UW_2', 'UW_3', 'UW_4'):
        u = uw.get(r[k].upper())
        if r[k] == '0x00' or not u: envs.append(None); continue
        envs.append(dict(id=r[k], name=u['UWTEXT'], unit=u['UWEINH'], factor=num(u['UWF_A']), offset=num(u['UWF_B'])))
    m = amx.get(r['ORT'].upper())
    types = None
    if m:
        types = {}
        for i in range(1, 9):
            t0, t1 = m['A%d_0' % i].upper(), m['A%d_1' % i].upper()
            types['bit%d' % (i-1)] = dict(clear=art.get(t0, t0) if t0 != '0X00' else None, set=art.get(t1, t1) if t1 != '0X00' else None)
    faults.append(dict(code=code, hex='%02X' % code, text=r['ORTTEXT'].strip(), environment=envs, fault_type_bits=types))
json.dump(dict(meta=dict(sgbd='MS430DS0.prg', revision='2.00', table='FORTTEXTE / FUMWELTTEXTE / FARTMATRIX / FARTTEXTE',
    notes=['code = DS2 fault location byte (F_ORT_NR); BMW tools print it as decimal (hex)',
           'environment value = raw * factor + offset (FUMWELTTEXTE UWF_A / UWF_B)',
           'fault_type_bits: per bit of F_ART_BYTE, the FARTTEXTE text shown when the bit is clear / set']),
    environment_conditions=[dict(id=k, name=v['UWTEXT'], unit=v['UWEINH'], factor=num(v['UWF_A']), offset=num(v['UWF_B'])) for k, v in uw.items() if k not in ('0X00', '0XXY')],
    fault_type_texts=[dict(id=k, text=v) for k, v in art.items() if k != '0X00'],
    faults=faults), open(os.path.join(DATA, 'fault_codes.json'), 'w'), indent=1, ensure_ascii=False)

# ---------- pinout
pa = json.load(open(os.path.join(R, 'pa6000.json')))
var = {'E46_PA6000E': 'manual, up to 2001/09', 'E46_PA6000F': 'automatic, up to 2001/09',
       'E46_PA6000J': 'manual, from 2001/09', 'E46_PA6000K': 'automatic, from 2001/09'}
base = pa['E46_PA6000E']
pins = []
for conn, rows in base.items():
    for i, r in enumerate(rows):
        entry = dict(connector=conn, pin=r['pin'], type=r['type'], signal=r['description'], connects_to=r['connection'], variants={})
        for v in ('E46_PA6000F', 'E46_PA6000J', 'E46_PA6000K'):
            o = pa[v][conn][i]
            if (o['type'], o['description'], o['connection']) != (r['type'], r['description'], r['connection']):
                entry['variants'][var[v]] = dict(type=o['type'], signal=o['description'], connects_to=o['connection'])
        pins.append(entry)
json.dump(dict(meta=dict(source='BMW WDS (E46), component A6000 pin assignment pages, extracted to wdsx/.data/info/E46_PA6000{E,F,J,K}.md',
    base_variant='E46_PA6000E: ' + var['E46_PA6000E'],
    variant_pages={k: var[k] for k in var},
    type_legend={'E': 'input (Eingang)', 'A': 'output (Ausgang)', 'E/A': 'bidirectional', 'M': 'ground (Masse)'},
    notes=['types are copied verbatim from WDS and are not always consistent (e.g. injector outputs are listed as E)']),
    connectors=[dict(id='X60001', pins=9, module=1), dict(id='X60002', pins=24, module=2), dict(id='X60003', pins=52, module=3),
                dict(id='X60004', pins=40, module=4), dict(id='X60005', pins=9, module=5)],
    pins=pins), open(os.path.join(DATA, 'pinout.json'), 'w'), indent=1, ensure_ascii=False)
print(len(jobs), 'jobs;', len(faults), 'faults;', len(pins), 'pins;', len(bw_fields), 'betriebswtab rows')
