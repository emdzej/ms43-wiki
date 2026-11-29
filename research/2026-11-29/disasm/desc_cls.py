import sys; sys.path.insert(0,'$BIMMERZ/ms43-wiki/tools')
import c166_analysis as A
A.load_c166dis()
from c166dis.isa import format_insn
buf=open(sys.argv[1],'rb').read()
an=A.Analysis(buf,log=lambda *a:None); w=an.walk()
fs=[int(x,16) for x in sys.argv[2].split(',')]
for f in fs:
    ins=[]; pc=f
    for k in range(400):
        i=w.insns.get(pc)
        if not i: break
        ins.append(i); pc+=i.size
        if pc in w.funcs: break
    fields=sorted(set(o[3] for i in ins[:8] for o in i.ops if o[0]=='ind' and o[1]==12 and o[2] in('d','')))
    seq=[]
    prev=None
    for i in ins:
        t=format_insn(i)
        if (i.mnem in('CMP','CMPB') and any(o[0]=='ind' for o in i.ops)) or (prev is not None and prev.mnem=='EXTP') or i.mnem in('DIVLU','DIVU','MULU'):
            seq.append(i.mnem+('['+('b' if i.byte else 'w')+']' if i.mnem.startswith('MOV') else ''))
        prev=i
    # compress
    c=[]
    for s in seq:
        if not c or c[-1]!=s: c.append(s)
    print('%06X fields=%s :: %s'%(f,[hex(x) for x in fields],' '.join(c)))
