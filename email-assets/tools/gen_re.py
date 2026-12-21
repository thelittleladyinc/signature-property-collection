"""Reactivation emails (RE-1 Little Lady, RE-2 Signature) in the magazine layout. Drafts only: nothing here touches Lofty.
Run: python3 gen_re.py <outdir>. Writes RE1-01..03, RE2-01..03 plus -N "Hi there" copies and manifest-re.json.
Email 3's subject is new in both plans; match_subject holds the live subject so the loader can find the step."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
from re_copy import EMAILS

OLD_SUBJECT = {('re1', 3): 'Here whenever you’re ready', ('re2', 3): 'Here when the timing is right'}

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    man = []
    for m in EMAILS:
        for hi in (False, True):
            name = f'{m["plan"].upper()}-{m["no"]:02d}' + ('-N' if hi else '')
            h = build(m, hi)
            open(os.path.join(out, name + '.html'), 'w').write(h)
            man.append(dict(name=name, plan=m['plan'].upper(), no=m['no'], day=m['day'], hi_there=hi, subject=m['subject'],
                            match_subject=OLD_SUBJECT.get((m['plan'], m['no'])), file=f'html-re/{name}.html', chars=len(h), code=m['code']))
    json.dump(man, open(os.path.join(out, 'manifest-re.json'), 'w'), indent=1)
    print(len(man), 'files')
