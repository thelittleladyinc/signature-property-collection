"""Run: python3 gen_low_open.py <outdir>. Uses gen_hv.build, then moves the block the subject promises (the home page
button, or the reply question) to right after the opening. Run track_links.py last."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build, gap
from low_open_copy import EMAILS


def center_cover(h):
    """On a phone the cover photo drops under the title; center it there. On a computer the two halves fill the row, so nothing moves."""
    a = '<div style="font-size: 0; text-align: left"><div style="display: inline-block; width: 100%; max-width: 380px; '
    assert h.count(a) == 1
    return h.replace(a, a.replace('text-align: left', 'text-align: center') + 'text-align: left; ')


def move_up(h, m):
    """Lift the action or ask panel (with the gap after it) to just before the numbered list."""
    ask_start = '<tr><td style="padding: 0 32px"><div style="background-color: #F3EFEA; padding: 24px 24px 16px">'
    act_start = '<tr><td style="padding: 0 32px"><div style="background-color: #F3EFEA; border-left: 4px'
    start, g = (act_start, gap(30)) if m['order'] == 'action' else (ask_start, gap())
    list_start = '<tr><td style="padding: 0 32px"><div style="border-top: 2px solid'
    assert h.count(start) == 1 and h.count(list_start) == 1
    i = h.index(start)
    j = h.index(g, i) + len(g)
    block, h = h[i:j], h[:i] + h[j:]
    k = h.index(list_start)
    return h[:k] + block + h[k:]


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    man = []
    for m in EMAILS:
        for hi in (False, True):
            name = f'{m["plan"].upper()}-{m["no"]:02d}' + ('-N' if hi else '')
            h = center_cover(move_up(build(m, hi), m))
            open(os.path.join(out, name + '.html'), 'w').write(h)
            man.append(dict(name=name, plan=m['plan'].upper(), no=m['no'], day=m['day'], hi_there=hi, subject=m['subject'],
                            match_subject=m['match_subject'], file=f'html-low-open/{name}.html', chars=len(h), code=m['code']))
    json.dump(man, open(os.path.join(out, 'manifest-low-open.json'), 'w'), indent=1)
