"""W1 – Warm Seller emails in the magazine layout (Little Lady). Drafts only: nothing here touches Lofty.
Run: python3 gen_w1.py <outdir>. Writes W1-01..05 plus -N "Hi there" copies and manifest-w1.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
from w1_copy import EMAILS

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    man = []
    for m in EMAILS:
        for hi in (False, True):
            name = f'W1-{m["no"]:02d}' + ('-N' if hi else '')
            h = build(m, hi)
            open(os.path.join(out, name + '.html'), 'w').write(h)
            man.append(dict(name=name, plan='W1', no=m['no'], day=m['day'], hi_there=hi, subject=m['subject'],
                            match_subject=None, file=f'html-w1/{name}.html', chars=len(h), code=m['code']))
    json.dump(man, open(os.path.join(out, 'manifest-w1.json'), 'w'), indent=1)
    print(len(man), 'files')
