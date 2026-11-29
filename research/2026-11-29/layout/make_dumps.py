import hashlib, json, sys, importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location('ck', 'tools/ms43_checksum.py'); ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
S = Path('/tmp/ms43-src')
def asc(b): return b.decode('ascii', 'replace').rstrip('\xff').replace('�', '.')
def uif_slots(b):
    used = []
    for i in range(14):
        s = b[0x3C40 + 46 * i:0x3C40 + 46 * (i + 1)]
        if s != b'\xff' * 46: used.append(i + 1)
    return used
files = sorted(p for p in S.glob('*.bin'))
md5s = {p.name: hashlib.md5(p.read_bytes()).hexdigest() for p in files}
notes = {
 'Siemens_MS43_MS430069_E46_M54B25_EU4_LHD.bin': 'Community stock 430069 image (E46 M54B25 EU4 LHD). Reference for the 430069 XDFs and the patchlist: every patch base value matches. ISN area 0x3ED4-0x3F1F is erased (FF).',
 'MS43_private_430069_CC.512KB.bin': 'Stock 430069 with UIF slots 2-14 (0x3C6E-0x3EA2) erased to FF. Program, calibration and every other byte identical to the stock 430069 image, including the donor ECU boot-sector idents (5WK90027) and the erased ISN area. Not a tune.',
 'MS43_private_430066_512KB.bin': "Owner's ECU, 430066, full read. Only dump with an ISN (0x3ED4). Boot ident block 0x3F20-0x3F63 is erased apart from the date string at 0x3F64.",
 'MS43_private_430066_512KB-JMGF.bin': "Owner's 430066 image with boot-sector edits only (664 bytes in 0x3C6E-0x3F63): UIF slots 2-14 erased, 0x3F00-0x3F1F filled with an FFFE pattern, 'REGENSBU' written at 0x3F20 and '6577355404--' + 8 bytes at 0x3F50. Program and calibration byte-identical to the base read. All checksums unchanged.",
 'MS43_private_430066_512KB-JMGF-tunex.bin': 'Byte-identical to the -JMGF image (same MD5). Despite the name, no calibration change.',
 'MS43_private_430066_64KB.bin': "64 KB calibration of the owner's ECU; equals 0x70000-0x7FFFF of the 430066 512 KB read byte for byte.",
 'MS43_calibration.bin': 'Same file as MS43_private_430066_64KB.bin (same MD5).',
 'test.bin': 'Same file as MS43_private_430066_64KB.bin (same MD5).',
}
out = []
for p in files:
    raw = p.read_bytes()
    _, full, cal_only = ck.load(str(p))
    res = ck.check_all(full, cal_only)
    d = {'file': p.name, 'size': len(raw), 'md5': md5s[p.name], 'sha256': hashlib.sha256(raw).hexdigest(),
         'format': '64 KB calibration (file 0 = flash 0x70000)' if cal_only else '512 KB full flash',
         'same_as': sorted(n for n, m in md5s.items() if m == md5s[p.name] and n != p.name),
         'sw': ck.cal_sw(full),
         'cal_ident': asc(bytes(full[0x70000:0x70010])),
         'cal_dataset': asc(bytes(full[0x70040:0x7004C])),
         'checksums': {r['name']: {'at': f"0x{r['at']:05X}", 'stored': None if r['stored'] is None else f"0x{r['stored']:X}",
                                   'computed': None if r['computed'] is None else f"0x{r['computed']:X}",
                                   'ok': r['computed'] is not None and r['stored'] == r['computed'],
                                   'ranges': [[f"0x{s:05X}", f"0x{t:05X}"] for s, t in r['ranges']]} for r in res},
         'note': notes.get(p.name)}
    d['checksums_valid'] = all(v['ok'] for v in d['checksums'].values())
    if not cal_only:
        b = bytes(full)
        d.update({
         'program_ident': asc(b[0x6FFB2:0x6FFF0]),
         'hw_numbers_program': asc(b[0x6FE80:0x6FEB4]),
         'boot_factory_ident': asc(b[0x3F80:0x3FBE]),
         'boot_part_ident': asc(b[0x3FDA:0x4000]),
         'boot_block_ident_0x3F50': asc(b[0x3F50:0x3F5C]) or None,
         'boot_block2_ident_0x869A': asc(b[0x869A:0x86A6]),
         'isn_area_0x3ED4': b[0x3ED4:0x3F20].hex() if b[0x3ED4:0x3F20] != b'\xff' * 0x4C else 'erased',
         'uif_slots_used': uif_slots(b),
         'uif1_sw_byte': f"0x{b[0x3C6B]:02X}",
        })
    out.append(d)
Path('data/dumps.json').write_text(json.dumps({'generated': '2026-11-29', 'tool': 'tools/ms43_checksum.py', 'dumps': out}, indent=1) + '\n')
for d in out: print(d['file'], d['md5'], d['sw'], d['checksums_valid'], d.get('hw_numbers_program','')[:7], d.get('isn_area_0x3ED4','')[:20], d.get('uif_slots_used'))
