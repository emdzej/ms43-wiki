import json, collections, sys
a=json.load(open('data/xdf_430069.json'))['items']; b=json.load(open('data/xdf_430064.json'))['items']
A={i['title']:i for i in a}; B={i['title']:i for i in b}
print('titles 069',len(A),'dups',len(a)-len(A),' 064',len(B),'dups',len(b)-len(B))
common=set(A)&set(B); print('common',len(common),'only069',len(set(A)-set(B)),'only064',len(set(B)-set(A)))
same=0; deltas=collections.Counter(); diffshape=0; moved=[]
for t in common:
    x,y=A[t],B[t]
    if 'address' not in x or 'address' not in y: continue
    d=int(x['address'],16)-int(y['address'],16)
    deltas[d]+=1
    if (x.get('rows'),x.get('cols'),x.get('bits'),x.get('math'))!=(y.get('rows'),y.get('cols'),y.get('bits'),y.get('math')): diffshape+=1
    moved.append((int(y['address'],16),d,t))
print('same addr',deltas[0],'moved',sum(deltas.values())-deltas[0],'shape/math differ',diffshape)
print('top deltas',deltas.most_common(15))
moved.sort()
# piecewise segments of delta along 064 address
seg=[];prev=None
for ad,d,t in moved:
    if prev is None or d!=prev[1]: seg.append([ad,d,1,t]); prev=seg[-1]
    else: prev[2]+=1
print('segments',len(seg))
for s in seg[55:]: print(hex(s[0]),s[1],s[2],s[3])
print('only069 sample',sorted(set(A)-set(B))[:40])
print('only064 sample',sorted(set(B)-set(A))[:40])
