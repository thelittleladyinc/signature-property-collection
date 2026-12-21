(() => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const vis = el => !!(el && el.offsetParent && el.getBoundingClientRect().width > 0);
  const norm = s => (s || '').replace(/\u2019/g, "'").replace(/\s+/g, ' ').trim().toLowerCase();
  const V = Date.now();
  window.__fetchRaw = p => fetch('https://api.github.com/repos/thelittleladyinc/signature-property-collection/contents/email-assets/' + p + '?ref=claude/project-thread-2j5ui2', { headers: { Accept: 'application/vnd.github.raw' }, cache: 'reload' });
  window.__loadMan = async () => { const [a, b] = await Promise.all([window.__fetchRaw('html/manifest.json').then(r => r.json()), window.__fetchRaw('html/manifest-older.json').then(r => r.json())]); window.__man = a.concat(b); return window.__man.length; };
  window.__panTo = dy => { const svg = document.querySelector('svg.lf-canvas-overlay'); if (!svg) return false; svg.dispatchEvent(new WheelEvent('wheel', { deltaY: dy, bubbles: true, cancelable: true, clientX: 900, clientY: 400 })); return true; };
  window.__fire = el => { const r = el.getBoundingClientRect(); const o = { bubbles: true, cancelable: true, clientX: r.x + r.width / 2, clientY: r.y + r.height / 2, button: 0 }; for (const t of ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click']) el.dispatchEvent(t.startsWith('pointer') ? new PointerEvent(t, o) : new MouseEvent(t, o)); };
  window.__emailNodes = () => [...document.querySelectorAll('span.title')].filter(s => /auto email/i.test(s.textContent)).map(s => s.closest('.custom-html-node'));
  window.__cardSubject = n => { const m = n.textContent.replace(/\s+/g, ' ').match(/Subject is (.*)$/); return m ? m[1].trim() : ''; };
  window.__nodeBySubject = s => window.__emailNodes().filter(n => norm(window.__cardSubject(n)) === norm(s));
  window.__visEd = () => { if (!window.CKEDITOR) return null; const list = Object.values(CKEDITOR.instances).filter(e => e.container && vis(e.container.$)); return list[list.length - 1] || null; };
  window.__panelSubject = () => [...document.querySelectorAll('input')].filter(i => vis(i) && i.getBoundingClientRect().x > 1000 && i.value)[0] || null;
  window.__panelSave = () => [...document.querySelectorAll('button')].filter(b => vis(b) && b.textContent.trim() === 'Save' && b.getBoundingClientRect().x > 1100)[0] || null;
  window.__openEl = async (n) => { for (let tries = 0; tries < 40; tries++) { const r = n.getBoundingClientRect(); if (r.top > 120 && r.bottom < 700) { window.__fire(n.querySelector('span.title')); return 'opened'; } window.__panTo(r.top < 120 ? -300 : 300); await sleep(250); } return 'not in view'; };
  let lastData = '';
  window.__waitPanel = async (want) => { for (let w = 0; w < 50; w++) { const s = window.__panelSubject(); const ed = window.__visEd(); if (s && ed && norm(s.value) === norm(want)) { const d = ed.getData(); if (d.length > 100 && d !== lastData) { lastData = d; return { s, ed, d }; } } await sleep(300); } return null; };
  const strip = h => { const doc = new DOMParser().parseFromString(h.replace(/<style[\s\S]*?<\/style>/g, ''), 'text/html'); return norm(doc.body.textContent.replace(/\u00a0/g, ' ')); };
  const codes = h => JSON.stringify([...new Set([...h.matchAll(/[?&](?:amp;)?c=([a-z0-9-]+)/g)].map(m => m[1]).concat([...h.matchAll(/[?&](?:amp;)?to=([a-z0-9-]+)/g)].map(m => m[1])).concat([...h.matchAll(/utm_campaign=([a-z0-9-]+)/g)].map(m => m[1])).concat([...h.matchAll(/youtube\.com\/watch\?v=([\w-]+)/g)].map(m => m[1])))].sort());
  window.__same = (a, b) => strip(a) === strip(b) && codes(a) === codes(b);
  window.__syncPlan = async (planKey, hi, only) => {
    const res = { ok: [], bad: [], changed: 0 }; window.__sres = res; lastData = '';
    const list = window.__man.filter(m => m.plan === planKey && !!m.hi_there === !!hi && (!only || only.includes(m.no))).sort((a, b) => a.no - b.no);
    for (const t of list) {
      try {
        let want = t.match_subject || t.subject; let nodes = window.__nodeBySubject(want); if (nodes.length === 0 && t.match_subject) { want = t.subject; nodes = window.__nodeBySubject(want); }
        if (nodes.length !== 1) { res.bad.push(t.no + ': ' + nodes.length + ' nodes for ' + t.subject); continue; }
        const html = await window.__fetchRaw('html/' + t.name + '.html').then(r => r.text());
        const o = await window.__openEl(nodes[0]); if (o !== 'opened') { res.bad.push(t.no + ':' + o); continue; }
        let p = await window.__waitPanel(want); if (!p) { await window.__openEl(nodes[0]); p = await window.__waitPanel(want); } if (!p) { res.bad.push(t.no + ': panel never showed'); continue; }
        const subjOk = norm(p.s.value) === norm(t.subject); if (subjOk && window.__same(p.d, html)) { res.ok.push(t.no + ': same'); continue; }
        if (!subjOk) { const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set; setter.call(p.s, t.subject); p.s.dispatchEvent(new Event('input', { bubbles: true })); p.s.dispatchEvent(new Event('change', { bubbles: true })); await sleep(300); }
        p.ed.setData(html); await sleep(900);
        const now = p.ed.getData(); lastData = now;
        const okBody = window.__same(now, html);
        const sv = window.__panelSave(); if (!sv) { res.bad.push(t.no + ': no save'); continue; }
        sv.click(); await sleep(1800); res.changed++;
        res.ok.push(t.no + ': replaced' + (okBody ? '' : ' BODY?') + (subjOk ? '' : ' +subject'));
      } catch (e) { res.bad.push(t.no + ':' + (e && e.message)); }
    }
    res.done = true; return res;
  };
  window.__go = async (planKey, hi, only) => { for (let i = 0; i < 40 && window.__emailNodes().length < 13; i++) await sleep(500); if (!window.__man) await window.__loadMan(); return window.__syncPlan(planKey, hi, only); };
  return 'v9 ready, nodes ' + window.__emailNodes().length;
})()
