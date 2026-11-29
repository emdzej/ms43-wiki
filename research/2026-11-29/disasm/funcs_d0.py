import sys; sys.path.insert(0,'$BIMMERZ/ms43-wiki/tools')
import c166_analysis as A
A.load_c166dis()
from c166dis.isa import format_insn
buf=open(sys.argv[1],'rb').read()
an=A.Analysis(buf,log=lambda *a:None); w=an.walk()
lo,hi=int(sys.argv[2],16),int(sys.argv[3],16)
for f in sorted(x for x in w.funcs if lo<=x<hi):
    # function size until next func
    ins=[]; pc=f
    for k in range(400):
        i=w.insns.get(pc)
        if not i: break
        ins.append(i); pc+=i.size
        if pc in w.funcs: break
    ms=[i for i in ins if i.mnem in('EXTP','MOVB','MOV','MULU','DIVLU','MOVBZ')]
    sig=' '.join(sorted(set(i.mnem for i in ins)))
    widths='B' if any(i.mnem=='MOVB' and any(o[0]=='ind' for o in i.ops) for i in ins) else ''
    stores=sorted(set('%04X'%o[1] for i in ins for o in i.ops[:1] if o[0]=='mem'))
    loads=sorted(set('%04X'%o[1] for i in ins for o in i.ops[1:] if o[0]=='mem'))
    print('%06X n=%3d callers=%4d len=%3d st=%s ld=%s  %s'%(f,len(ins),len(w.callers.get(f,())),pc-f,','.join(stores),','.join(loads),format_insn(ins[0]) if ins else ''))
