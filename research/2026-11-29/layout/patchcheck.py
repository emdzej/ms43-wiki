import json
S='/tmp/ms43-src/'
b69=open(S+'Siemens_MS43_MS430069_E46_M54B25_EU4_LHD.bin','rb').read()
b66=open(S+'MS43_private_430066_512KB.bin','rb').read()
d=json.load(open('data/patchlist.json'))
prog_crc=[(0x10000,0x1FFFF),(0x20000,0x2FFFB),(0x30000,0x3FCB9),(0x40000,0x4A8CB),(0x50000,0x5FFF7),(0x60000,0x6EFFF)]
def region(a,n):
    e=a+n-1
    if e<0x10000: return 'boot sector (no CRC)' if not (a<=0x308D) else 'boot (Boot CRC)'
    if a>=0x70000:
        if 0x73000<=a<0x74000: return 'cal CRC block'
        return 'calibration'
    tags=['program']
    if not any(s<=a and e<=t for s,t in prog_crc): tags.append('OUTSIDE program CRC')
    if a<0x53BF8 and e>=0x50000: tags.append('IN program add32')
    return ' '.join(tags)
out=[]
for i in d['items'][11:]:
    if i['kind']!='patch': continue
    for e in i.get('entries',[]):
        a=int(e['address'],16); n=e['size']
        base=bytes.fromhex(e['base']) if e.get('base') else None
        pat=bytes.fromhex(e['patch'])
        m69 = 'n/a' if base is None else ('base' if b69[a:a+n]==base else 'patched' if b69[a:a+n]==pat else 'DIFF')
        m66 = 'n/a' if base is None else ('base' if b66[a:a+n]==base else 'patched' if b66[a:a+n]==pat else 'DIFF')
        print(f"{i['title'][:52]:52} {e['name'][:28]:28} {e['address']} {n:4} {region(a,n):34} 069:{m69:7} 066:{m66}")
