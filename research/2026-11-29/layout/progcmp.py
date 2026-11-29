import collections
S='/tmp/ms43-src/'
a=open(S+'Siemens_MS43_MS430069_E46_M54B25_EU4_LHD.bin','rb').read()
b=open(S+'MS43_private_430066_512KB.bin','rb').read()
for lo,hi,name in ((0,0x10000,'boot 0x00000-0x0FFFF'),(0x10000,0x70000,'program'),(0x70000,0x80000,'cal')):
    same=sum(1 for i in range(lo,hi) if a[i]==b[i]); print(name,'same-offset bytes %.1f%%'%(100*same/(hi-lo)))
CH=64
for lo in range(0x10000,0x70000,0x10000):
    found=0; ff=0; offs=collections.Counter()
    for p in range(lo,lo+0x10000,CH):
        c=a[p:p+CH]
        if c==b'\xff'*CH: ff+=1; continue
        q=b.find(c, max(0,p-0x4000), p+0x4000)
        if q>=0: found+=1; offs[q-p]+=1
    tot=0x10000//CH-ff
    print(hex(lo),'non-FF chunks',tot,'found in 066 %.1f%%'%(100*found/max(tot,1)),'top shifts',offs.most_common(4))
