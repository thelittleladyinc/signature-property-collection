"""Home Value (HV1 / HV2) emails in the expired plans' magazine layout. Drafts only: nothing here touches Lofty.

Run: python3 gen_hv.py <outdir>. Writes HV1-01..04, HV2-01..04, each with a -N "Hi there" copy, plus manifest-hv.json.
Days and subjects are the live ones (day-1 subjects decide the day-90 hand-off; never change them here).
"""
import html, json, os, sys

ASSET = 'https://intelligence.homeownerdb.com/brand/email/'  # permanent host since Dec 21 (sellerintelligence dashboard/public/brand/email)
PAGE = '#custom_field_Custom Field Web Page#'
CAL = 'https://calendly.com/thelittleladysellshomes/30min'
NEWS = 'https://www.thelittleladysellshomes.com/newsletter.html'
SANS = 'Arial, Helvetica, sans-serif'
SERIF = "Georgia, 'Times New Roman', serif"

BRANDS = {
    'little': dict(masthead='The Homeowner Letter', name='The Little Lady Sells Homes', dark='#0A0A0A', accent='#B30000',
                   light='#E57373', panel='#F3EFEA', rule='#D8D2CC', muted='#6B5F57', sig='sig-red.png',
                   tag='Little Lady, Big Marketing.', cover='vest-hips-cover.jpg'),
    'signature': dict(masthead='The Signature Letter', name='Signature Property Collection', dark='#141415', accent='#B86F7A',
                      light='#DEB3A5', panel='#F8F6F4', rule='#E7D9D5', muted='#6B5F57', sig='sig-rose.png',
                      tag='Signature Property Collection', cover='vest-camera-cover.jpg'),
}


def e(s):
    """Escape for HTML, then turn every non-ASCII character into an entity (matches the expired files)."""
    return html.escape(s, quote=False).encode('ascii', 'xmlcharrefreplace').decode()


def utm(url, code):
    sep = '&amp;' if '?' in url else '?'
    return f'{url}{sep}utm_source=lofty&amp;utm_medium=email&amp;utm_campaign={code}'


def p(text, size=17, color='#0A0A0A', raw=False):
    body = text if raw else e(text)
    return f'<p style="margin: 0 0 16px; font-family: {SANS}; font-size: {size}px; line-height: 1.6; color: {color}">{body}</p>'


def gap(h=34):
    return f'<tr><td style="height: {h}px; line-height: {h}px; font-size: 0">&nbsp;</td></tr>'


def button(href, label, bg, fg):
    return (f'<a href="{href}" target="_blank" style="display: inline-block; background-color: {bg}; color: {fg}; text-decoration: none; '
            f'padding: 16px 28px; font-family: {SANS}; font-size: 16px; font-weight: bold">{e(label)} &rarr;</a>')


def build(m, hi_there):
    b = BRANDS[m['brand']]
    code = m['code']
    rows = []
    # masthead strip
    rows.append(f'<tr><td style="padding: 14px 32px; background-color: #FBF9F6"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="border-collapse: collapse; "><tbody><tr>'
                f'<td style="font-family: {SANS}; font-size: 10px; font-weight: bold; letter-spacing: 3px; text-transform: uppercase; color: {b["dark"]}">{e(m.get("masthead") or b["masthead"])}</td>'
                f'<td align="right" style="font-family: {SANS}; font-size: 10px; font-weight: bold; letter-spacing: 3px; text-transform: uppercase; color: {b["accent"]}">No. {m["no"]:02d} &middot; {e(m["kicker"])}</td></tr></tbody></table></td></tr>')
    # cover
    t1, t2 = m['title']
    rows.append(f'<tr><td style="background-color: {b["dark"]}; border-top: 6px solid {b["accent"]}; padding: 0"><div style="font-size: 0; text-align: left">'
                f'<div style="display: inline-block; width: 100%; max-width: 380px; vertical-align: bottom; font-size: 16px; box-sizing: border-box; padding: 40px 24px 32px 32px">'
                f'<div style="font-family: {SANS}; font-size: 10px; font-weight: bold; letter-spacing: 3px; text-transform: uppercase; color: {b["light"]}; padding-bottom: 16px">{e(b["name"])}</div>'
                f'<div style="font-family: {SERIF}; font-weight: bold; font-size: 38px; line-height: 1.05; color: #FFFFFF; padding-bottom: 16px">{e(t1)} <i style="color: {b["light"]}">{e(t2)}</i></div>'
                f'<div style="width: 48px; height: 2px; background: {b["light"]}; font-size: 0; line-height: 0">&nbsp;</div>'
                f'<div style="font-family: {SERIF}; font-style: italic; font-size: 17px; line-height: 1.45; color: #E7E2DC; padding-top: 16px">{e(m["dek"])}</div></div>'
                f'<div style="display: inline-block; width: 100%; max-width: 220px; vertical-align: bottom; font-size: 16px; box-sizing: border-box; padding: 0; line-height: 0; text-align: center">'
                f'<img src="{ASSET}{b["cover"]}" width="220" height="385" alt="Christine Gwinnup" style="display: inline-block; width: 220px; max-width: 100%; height: auto; border: 0"></div></div></td></tr>')
    # opening
    greet = 'Hi there,' if hi_there else 'Hi #lead_first_name#,'
    first = m['body'][0]
    drop = (f'<span style="font-family: {SERIF}; font-size: 40px; line-height: 1; color: {b["accent"]}; font-weight: bold">{e(first[0])}</span>{e(first[1:])}')
    inner = p(greet) + p(drop, raw=True) + ''.join(p(x) for x in m['body'][1:])
    rows.append(f'<tr><td style="padding: 36px 32px 14px">{inner}</td></tr>')
    # optional ledger / list panel
    if m.get('list'):
        head, items, note = m['list']
        li = ''.join(
            f'<tr><td width="1%" valign="top" style="padding: 0 16px 14px 0; font-family: {SERIF}; font-size: 22px; line-height: 1.2; color: {b["accent"]}; white-space: nowrap">{e(k)}</td>'
            f'<td valign="top" style="padding: 0 0 14px; font-family: {SANS}; font-size: 16px; line-height: 1.5; color: #0A0A0A"><strong>{e(t)}</strong> {e(d)}</td></tr>' for k, t, d in items)
        notehtml = f'<div style="font-family: {SANS}; font-size: 13px; line-height: 1.5; color: {b["muted"]}; padding-top: 4px">{e(note)}</div>' if note else ''
        rows.append(f'<tr><td style="padding: 0 32px"><div style="border-top: 2px solid {b["dark"]}; border-bottom: 1px solid {b["rule"]}; padding: 20px 0 10px">'
                    f'<div style="font-family: {SANS}; font-size: 11px; font-weight: bold; letter-spacing: 3px; text-transform: uppercase; color: {b["accent"]}; padding-bottom: 14px">{e(head)}</div>'
                    f'<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="border-collapse: collapse; "><tbody>{li}</tbody></table>{notehtml}</div></td></tr>')
        rows.append(gap(30))
    # optional outside links (Past Client Care: check the big sites too)
    if m.get('links'):
        head, items = m['links']
        li = ''.join(f'<tr><td style="padding: 0 0 12px; font-family: {SANS}; font-size: 16px; line-height: 1.5; color: #0A0A0A"><a href="{u}" target="_blank" style="color: {b["accent"]}; font-weight: bold">{e(t)} &rarr;</a> {e(d)}</td></tr>' for t, u, d in items)
        rows.append(f'<tr><td style="padding: 0 32px"><div style="border-top: 2px solid {b["dark"]}; border-bottom: 1px solid {b["rule"]}; padding: 20px 0 8px">'
                    f'<div style="font-family: {SANS}; font-size: 11px; font-weight: bold; letter-spacing: 3px; text-transform: uppercase; color: {b["accent"]}; padding-bottom: 14px">{e(head)}</div>'
                    f'<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="border-collapse: collapse; "><tbody>{li}</tbody></table></div></td></tr>')
        rows.append(gap(30))
    # primary action panel
    act = m['action']
    if act['kind'] != 'reply':
        rows.append(f'<tr><td style="padding: 0 32px"><div style="background-color: {b["panel"]}; border-left: 4px solid {b["accent"]}; padding: 24px 24px">'
                    f'<div style="font-family: {SERIF}; font-size: 24px; line-height: 1.2; color: #0A0A0A; padding-bottom: 10px">{e(act["head"])}</div>'
                    f'{p(act["text"], size=15, color="#4A403A")}{button(act["href"], act["label"], b["accent"], "#FFFFFF")}'
                    + (f'<div style="font-family: {SANS}; font-size: 13px; line-height: 1.5; color: {b["muted"]}; padding-top: 14px">{e(act["small"])}</div>' if act.get('small') else '')
                    + '</div></td></tr>')
        rows.append(gap(30))
    # video
    if m.get('video'):
        vid, line, cap = m['video']
        href = f'https://www.youtube.com/watch?v={vid}&amp;utm_source=lofty&amp;utm_medium=email&amp;utm_campaign={code}'
        rows.append(f'<tr><td style="background-color: {b["dark"]}; padding: 36px 32px"><p style="margin: 0 0 20px; font-family: {SERIF}; font-size: 22px; line-height: 1.35; color: #FFFFFF">{e(line)}</p>'
                    f'<a href="{href}" target="_blank" style="text-decoration: none"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" width="536" height="302" alt="{e(cap)}" style="display: block; width: 100%; max-width: 536px; height: auto; border: 0"></a>'
                    f'<a href="{href}" target="_blank" style="display: block; padding-top: 12px; font-family: {SERIF}; font-style: italic; font-size: 18px; line-height: 1.3; color: #FFFFFF; text-decoration: none">&#9654; {e(cap)}</a></td></tr>')
        rows.append(gap())
    # reply / your turn panel
    if m.get('ask'):
        head, text = m['ask']
        rows.append(f'<tr><td style="padding: 0 32px"><div style="background-color: {b["panel"]}; padding: 24px 24px 16px"><div style="width: 40px; height: 2px; background: {b["accent"]}; font-size: 0; line-height: 0; margin: 0 0 10px">&nbsp;</div>'
                    f'<div style="font-family: {SANS}; font-size: 11px; font-weight: bold; letter-spacing: 3px; text-transform: uppercase; color: {b["accent"]}">Your turn</div>'
                    f'<div style="font-family: {SERIF}; font-size: 24px; line-height: 1.25; color: #0A0A0A; padding: 10px 0 12px">{e(head)}</div>{p(text, size=16, color="#4A403A")}</div></td></tr>')
        rows.append(gap())
    # proof line
    if m.get('proof'):
        big, small = m['proof']
        rows.append(f'<tr><td style="padding: 0 32px"><div style="border-top: 1px solid #0A0A0A; padding-top: 20px"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="border-collapse: collapse; "><tbody><tr>'
                    f'<td width="1%" valign="baseline" style="padding: 0 18px 0 0; font-family: {SERIF}; font-size: 36px; line-height: 1; color: {b["accent"]}; white-space: nowrap">{e(big)}</td>'
                    f'<td valign="baseline" style="font-family: {SANS}; font-size: 15px; line-height: 1.45; color: #4A403A">{e(small)}</td></tr></tbody></table></div></td></tr>')
        rows.append(gap())
    # closing color block (always the home page, the steady door)
    cb = m['close']
    rows.append(f'<tr><td style="background-color: {b["accent"]}; padding: 40px 32px; color: #FFFFFF"><div style="font-family: {SERIF}; font-size: 34px; line-height: 1.12; color: #FFFFFF; padding-bottom: 14px">{e(cb["head"])}</div>'
                f'<p style="margin: 0 0 20px; font-family: {SANS}; font-size: 17px; line-height: 1.6; color: #FFFFFF">{e(cb["text"])}</p>'
                + (button(cb['href'], cb['label'], '#FFFFFF', b['accent']) if cb.get('href') else '')
                + (f'<div style="font-family: {SANS}; font-size: 14px; color: #FFFFFF; padding-top: 18px">{e(cb["alt_text"])} <a href="{cb["alt_href"]}" target="_blank" style="color: #FFFFFF; font-weight: bold">{e(cb["alt_label"])}</a></div>' if cb.get('alt_href') else '')
                + '</td></tr>')
    # signature
    social = ''.join(f'<td style="padding: 0 10px 0 0"><a href="{u}" target="_blank"><img src="https://intelligence.homeownerdb.com/brand/email/{n.lower()}.png" width="26" height="26" alt="{n}" style="display: block; width: 26px; height: 26px; border: 0"></a></td>'
                     for n, u in [('Facebook', 'https://www.facebook.com/thelittleladysellshomes/'), ('Instagram', 'https://www.instagram.com/thelittleladysellshomes/'),
                                  ('YouTube', 'https://www.youtube.com/@thelittleladysellshomes'), ('TikTok', 'https://www.tiktok.com/@thelittleladysellshomes')])
    rows.append(f'<tr><td style="padding: 32px 32px 28px"><div style="font-size: 0; text-align: left"><div style="display: inline-block; width: 100%; max-width: 170px; vertical-align: middle; font-size: 16px; box-sizing: border-box; padding: 0 20px 12px 0">'
                f'<img src="{ASSET}{b["sig"]}" width="150" height="150" alt="Christine Gwinnup" style="display: block; width: 150px; height: 150px; border: 0"></div>'
                f'<div style="display: inline-block; width: 100%; max-width: 360px; vertical-align: middle; font-size: 16px; box-sizing: border-box; padding: 0"><div style="font-family: {SANS}; font-size: 14px; line-height: 1.5; color: #0A0A0A">'
                f'<div style="font-family: {SERIF}; font-style: italic; font-size: 30px; line-height: 1.1; color: {b["accent"]}; padding-bottom: 6px">Christine</div>'
                f'<div style="font-weight: bold">Christine Gwinnup, Real Estate Agent</div><div>{e(b["name"])}, LPT Realty</div>'
                f'<div><a href="tel:+13037094262" style="color: #0A0A0A; text-decoration: none">303-709-4262</a></div>'
                f'<div style="font-family: {SERIF}; font-style: italic; color: {b["accent"]}">{e(b["tag"])}</div>'
                f'<div style="padding-top: 8px"><table role="presentation" width="auto" cellspacing="0" cellpadding="0" border="0" style="border-collapse: collapse; "><tbody><tr>{social}</tr></tbody></table></div></div></div></div></td></tr>')
    if m.get('ps'):
        rows.append(f'<tr><td style="padding: 0 32px 30px"><div style="border-top: 1px solid {b["rule"]}; padding-top: 16px; font-family: {SANS}; font-size: 16px; line-height: 1.6; color: #0A0A0A">'
                    f'<strong style="font-family: {SERIF}; font-style: italic; color: {b["accent"]}">P.S.</strong> {e(m["ps"])}</div></td></tr>')
    rows.append(f'<tr><td style="background-color: {b["dark"]}; color: #CFC8BE; padding: 22px 32px; font-family: {SANS}; font-size: 12px; line-height: 1.6">'
                f'<p style="margin: 0 0 6px">LPT Realty office &middot; 5660 Greenwood Plaza Blvd, Suite 410, Greenwood Village, CO 80111</p>'
                f'<p style="margin: 0 0 6px">If you&rsquo;re currently working with another real estate agent, please disregard this email. It is not intended to interfere with that relationship.</p>'
                f'<p style="margin: 0">Equal Housing Opportunity &middot; <a href="https://noco-newsletter.onrender.com/email-choices" target="_blank" style="color: {b["light"]}">Manage my emails</a></p></td></tr>')
    return (f'<div class="crm-ckeditor-email-wrap" style="color: #0A0A0A; font-size: 16px; font-family: {SANS}; line-height: 1.5">'
            f'<div style="display: none; max-height: 0; overflow: hidden; opacity: 0">{e(m["pre"])}</div>'
            f'<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="border-collapse: collapse; max-width: 600px; margin: 0 auto; background-color: #FBF9F6"><tbody>'
            + ''.join(rows) + '</tbody></table></div>')


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from hv_copy import EMAILS
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    man = []
    for m in EMAILS:
        for hi in (False, True):
            name = f'{m["plan"].upper()}-{m["no"]:02d}' + ('-N' if hi else '')
            h = build(m, hi)
            open(os.path.join(out, name + '.html'), 'w').write(h)
            man.append(dict(name=name, plan=m['plan'].upper(), no=m['no'], day=m['day'], hi_there=hi, subject=m['subject'],
                            match_subject=None, file=f'html-hv/{name}.html', chars=len(h), code=m['code']))
    json.dump(man, open(os.path.join(out, 'manifest-hv.json'), 'w'), indent=1)
    print(len(man), 'files')
