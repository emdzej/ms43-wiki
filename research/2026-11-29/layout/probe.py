import json, collections, difflib
S='/tmp/ms43-src/'
b69=open(S+'Siemens_MS43_MS430069_E46_M54B25_EU4_LHD.bin','rb').read()
b66=open(S+'MS43_private_430066_512KB.bin','rb').read()
# byte alignment of the calibration via difflib (block matches)
c69=b69[0x70000:0x80000]; c66=b66[0x70000:0x80000]
sm=difflib.SequenceMatcher(None,c69,c66,autojunk=False)
blocks=[m for m in sm.get_matching_blocks() if m.size>=8]
json.dump([(m.a,m.b,m.size) for m in blocks],open('research/2026-11-29/layout/align_69_66.json','w'))
print('blocks',len(blocks),'matched bytes',sum(m.size for m in blocks))
def map69(a):
    for m in blocks:
        if m.a<=a<m.a+m.size: return a-m.a+m.b
    return None
items=json.load(open('data/xdf_430069.json'))['items']
res=collections.Counter(); deltas=collections.Counter(); per=[]
for it in items:
    a=int(it['address'],16)-0x70000
    n=it.get('rows',1)*it.get('cols',1)*it['bits']//8
    s=map69(a); e=map69(a+n-1)
    if s is None or e is None or e-s!=n-1:
        res['unmapped/changed']+=1; per.append((it['title'],a,None)); continue
    d=s-a; deltas[d]+=1; res['same' if d==0 else 'shifted']+=1; per.append((it['title'],a,d))
print(res); print(deltas.most_common(20))
# segments of delta across the 069 address space
per2=sorted([p for p in per if p[2] is not None],key=lambda p:p[1])
seg=[]
for t,a,d in per2:
    if not seg or seg[-1][1]!=d: seg.append([a,d,1,t])
    else: seg[-1][2]+=1
print('delta segments',len(seg))
for s in seg: print(hex(s[0]+0x70000),s[1],s[2],s[3])
json.dump(per,open('research/2026-11-29/layout/xdf069_on_066.json','w'))
