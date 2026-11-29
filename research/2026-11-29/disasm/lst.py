import sys; sys.path.insert(0,'$BIMMERZ/c166dis')
from c166dis import *
buf=open('/tmp/ms43-src/Siemens_MS43_MS430069_E46_M54B25_EU4_LHD.bin','rb').read()
W=[(0x000000,0x00BFFF,0x0),(0x070000,0x07FFFF,0x70000),(0x090000,0x0EFFFF,0x10000)]
img=Image(buf,W)
a=int(sys.argv[1],16); n=int(sys.argv[2])
for _ in range(n):
    try: i=img.decode(a)
    except Exception as e: print('%06X ?? %s'%(a,e)); a+=2; continue
    print('%06X  %-10s %s'%(a,i.raw.hex(),format_insn(i))); a+=i.size
