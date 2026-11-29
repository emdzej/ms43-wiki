import sys
def runs(a,b,gap=16):
    out=[];s=None;last=None
    for i in range(min(len(a),len(b))):
        if a[i]!=b[i]:
            if s is None: s=i
            elif i-last>gap: out.append((s,last)); s=i
            last=i
    if s is not None: out.append((s,last))
    return out
a=open(sys.argv[1],'rb').read(); b=open(sys.argv[2],'rb').read()
off=int(sys.argv[3],16) if len(sys.argv)>3 else 0
if off: a=a[off:off+len(b)]
r=runs(a,b,int(sys.argv[4]) if len(sys.argv)>4 else 16)
print(len(r),'runs', sum(e-s+1 for s,e in r),'bytes span')
for s,e in r[:200]: print(hex(s+off),hex(e+off),e-s+1)
