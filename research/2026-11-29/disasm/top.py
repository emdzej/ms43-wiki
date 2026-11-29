import sys; sys.path.insert(0,'$BIMMERZ/ms43-wiki/tools')
import c166_analysis as A
A.load_c166dis()
from c166dis.isa import format_insn
from c166dis.jumptab import _back
buf=open(sys.argv[1],'rb').read()
an=A.Analysis(buf,log=lambda *a:None); w=an.walk()
import pickle
top=sorted(w.callers.items(),key=lambda kv:-len(kv[1]))[:40]
for t,cs in top:
    # typical arg setup: preceding 3 insns of a sample call site
    c=sorted(cs)[len(cs)//2]
    pre=[format_insn(i) for i in _back(w,c,3)]
    print('%06X calls=%4d  e.g. %06X: %s'%(t,len(cs),c,' | '.join(pre)))
