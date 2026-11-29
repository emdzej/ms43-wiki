"""Disassemble around a pc in either image: BIN69=... BIN66=... python3 -I peek.py 69:0C4C34:8 66:0C4C6E:8"""
import sys
sys.path.insert(0,'tools'); import c166_analysis as ca
ca.load_c166dis('../c166dis')
from c166dis.isa import format_insn
import functools
@functools.lru_cache(None)
def an(p):
    b=open(p,'rb').read(); a=ca.Analysis(b,log=lambda *x:None); a.walk(); return a
import os
P69=os.environ['BIN69']; P66=os.environ['BIN66']  # paths to the 430069 / 430066 images
for spec in sys.argv[1:]:
    w,pc,n=spec.split(':'); pc=int(pc,16); n=int(n)
    A=an(P69 if w=='69' else P66)
    ps=sorted(A.w.insns); import bisect; k=bisect.bisect_left(ps,pc)
    print('=== ',w,hex(pc))
    for p in ps[max(0,k-n):k+n]: print('  %06X %s'%(p,format_insn(A.w.insns[p])))
