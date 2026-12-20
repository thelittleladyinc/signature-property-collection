import re, sys, html, json
SRC = '/tmp/land'
OUT = '/tmp/land/out'
import os; os.makedirs(OUT, exist_ok=True)

SUBJECT = 'What a photo of your land can\u2019t show'
PRE = 'The view from the back fence never makes it into the listing photos.'
KICK = 'For acreage'
HEAD = 'Land doesn&rsquo;t fit <i style="color: {acc}">in a photo.</i>'
DEK = 'Acreage buyers want to feel the place before they ever drive out.'
BODY = [
 ('A', ' listing photo of acreage shows a house and a lot of sky. It can&rsquo;t show the drive in, how far the shop sits from the house, or what you see from the back fence.'),
 (None, 'That&rsquo;s the job I give the video. A buyer can walk the property from wherever they are, so the people who call have already seen whether it fits.'),
 (None, 'Before you relist, I&rsquo;d want to know what makes your land work: the outbuildings, the fencing, any water rights, how the road holds up after a snowstorm. Each of those belongs in the video and the description.'),
]
# The log cabin video's default thumbnail is the old "Proudly Presents" curtain card; frame 2 shows the land.
THUMB = {'XzmrJS3zUI0': 'hq2'}
BAND = 'Three properties, filmed for the land.'
VIDS = [('5W3w3-0U4eg', '35 acres outside Nunn'), ('XzmrJS3zUI0', 'A log cabin on 10 acres near Cheyenne'), ('dCyU9WVBNZ0', '45 acres in Carr, sold')]
REPLY = 'How many acres do you have, and what&rsquo;s on them? Reply and tell me what you&rsquo;d want a buyer to see first.'
STAT = ('4,300+', 'views on these three land videos')
PS = ' If there&rsquo;s equipment, animals or a shop full of things you&rsquo;d leave behind, tell me early. On land, what stays can matter to a buyer as much as the house.'

def one(pat, repl, s, flags=re.S):
    n = len(re.findall(pat, s, flags))
    assert n == 1, (pat, n)
    return re.sub(pat, lambda m: repl(m) if callable(repl) else repl, s, flags=flags)

def build(tpl, code, hi_there):
    s = open(f'{SRC}/{tpl}.html').read()
    old = re.search(r'utm_campaign=([\w-]+)', s).group(1)
    sig = tpl.startswith('E3') or tpl.startswith('O3')
    acc = '#DEB3A5' if sig else '#E57373'
    cap = re.search(r'<span style="(font-family: Georgia[^"]*font-size: 40px[^"]*)">', s).group(1)
    ink = '#141415' if sig else '#0A0A0A'
    s = one(r'(<div style="display: none[^>]*>).*?(</div>)', lambda m: m.group(1) + PRE + m.group(2), s)
    s = one(r'No\. \d\d &middot; [^<]*', KICK, s)
    s = one(r'(font-size: 38px[^>]*>).*?(</div>)', lambda m: m.group(1) + HEAD.format(acc=acc) + m.group(2), s)
    s = one(r'(italic; font-size: 17px; line-height: 1\.45[^>]*>).*?(</div>)', lambda m: m.group(1) + DEK + m.group(2), s)
    p = f'<p style="margin: 0 0 16px; font-family: Arial, Helvetica, sans-serif; font-size: 17px; line-height: 1.6; color: {ink}">'
    greet = 'Hi there,' if hi_there else 'Hi #lead_first_name#,'
    body = p + greet + '</p>' + ''.join(p + (f'<span style="{cap}">{c}</span>' if c else '') + t + '</p>' for c, t in BODY)
    s = one(r'(<td style="padding: 36px 32px 14px">).*?(</td></tr>)', lambda m: m.group(1) + body + m.group(2), s)
    u = lambda vid: f'https://www.youtube.com/watch?v={vid}&amp;utm_source=lofty&amp;utm_medium=email&amp;utm_campaign={code}'
    cap_style = "font-family: Georgia, 'Times New Roman', serif; font-style: italic; line-height: 1.3; color: #FFFFFF; text-decoration: none"
    def vid(v, t, w, h, fs, pad):
        return (f'<div style="display: inline-block; width: 100%; max-width: {w + pad[1]}px; vertical-align: top; font-size: 16px; box-sizing: border-box; padding: 0 {pad[1]}px 20px 0">'
                f'<a href="{u(v)}" target="_blank" style="text-decoration: none"><img src="https://i.ytimg.com/vi/{v}/{THUMB.get(v, 'hqdefault')}.jpg" width="{w}" height="{h}" alt="{t}" style="display: block; width: 100%; max-width: {w}px; height: auto; border: 0"></a>'
                f'<a href="{u(v)}" target="_blank" style="display: block; padding-top: 12px; {cap_style}; font-size: {fs}px">&#9654; {t}</a></div>')
    (v1, t1), (v2, t2), (v3, t3) = VIDS
    band = (f'<p style="margin: 0 0 20px; font-family: Georgia, \'Times New Roman\', serif; font-size: 22px; line-height: 1.35; color: #FFFFFF">{BAND}</p>'
            f'<div style="font-size: 0; text-align: left">{vid(v1, t1, 536, 302, 18, (0, 0))}</div>'
            f'<div style="font-size: 0; text-align: left">{vid(v2, t2, 256, 144, 15, (0, 24))}{vid(v3, t3, 256, 144, 15, (0, 0))}</div>')
    s = one(r'(<td style="background-color: #(?:0A0A0A|141415); padding: 36px 32px">).*?(</td></tr>)', lambda m: m.group(1) + band + m.group(2), s)
    s = one(r'(font-size: 22px; line-height: 1\.3; color: #(?:0A0A0A|141415)">)[^<]*(?:<[^/][^>]*>[^<]*</[^>]*>[^<]*)*(</td>)', lambda m: m.group(1) + REPLY + m.group(2), s)
    s = one(r'(white-space: nowrap">)[^<]*(</td><td[^>]*>)[^<]*(</td>)', lambda m: m.group(1) + STAT[0] + m.group(2) + STAT[1] + m.group(3), s)
    s = one(r'(P\.S\.</strong>)[^<]*(<)', lambda m: m.group(1) + PS + m.group(2), s)
    s = s.replace(f'utm_campaign={old}', f'utm_campaign={code}').replace(f'?c={old}', f'?c={code}')
    assert old not in s, old
    assert '!' not in re.sub(r'<!--.*?-->|<![^>]*>', '', s), 'exclamation'
    for bad in ['Gold Stone', 'Ault', 'Gila']:
        assert bad not in s, bad
    return s

manifest = []
for plan, tpl, code in [('E2', 'E2-08', 'e2-land'), ('E3', 'E3-08', 'e3-land'), ('O2', 'O2-08', 'e2o-land'), ('O3', 'O3-08', 'e3o-land')]:
    for n in (False, True):
        name = f'{plan}-LAND' + ('-N' if n else '')
        out = build(tpl, code, n)
        open(f'{OUT}/{name}.html', 'w').write(out)
        manifest.append({'name': name, 'plan': plan, 'hi_there': n, 'subject': SUBJECT, 'file': f'{name}.html', 'chars': len(out)})
json.dump(manifest, open(f'{OUT}/manifest-land.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(manifest, indent=1, ensure_ascii=False)[:600])
