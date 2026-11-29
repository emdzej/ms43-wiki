# Fill <!-- GEN:name --> markers in templates/*.md with snippets/name.md and write docs pages.
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.abspath(os.path.join(R, '../../..'))
PAGES = {'pinout.md': 'docs/pinout.md', 'ds2.md': 'docs/communication/ds2.md', 'fault-codes.md': 'docs/communication/fault-codes.md'}
for t, dst in PAGES.items():
    tp = os.path.join(R, 'templates', t)
    if not os.path.exists(tp): continue
    txt = open(tp).read()
    txt = re.sub(r'<!-- GEN:(\w+) -->', lambda m: open(os.path.join(R, 'snippets', m.group(1) + '.md')).read().rstrip(), txt)
    os.makedirs(os.path.dirname(os.path.join(WIKI, dst)), exist_ok=True)
    open(os.path.join(WIKI, dst), 'w').write(txt)
    print('wrote', dst)
