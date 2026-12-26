// Loads the counted-link copies (email-assets/tracked) into the Lofty plan open in the editor.
// Run lofty-loader.js first, set window.__trkBase to this folder's raw address at a full commit id, then
//   __trk('check', 'W1', false)   reads every email and changes nothing
//   __trk('load', 'W1', false)    replaces a body only when its words, pictures and page codes match ours
// Words that changed since the live copy: set window.__trkOld to the folder holding what is live now, so only a body
// that matches that copy or the new one is replaced.
// Poll window.__trkres. Run 'check' again after 'load': every line must say "tracked" before Save Smart Plan.
(() => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const norm = s => (s || '').replace(/\u2019/g, "'").replace(/\s+/g, ' ').trim().toLowerCase();
  const uniq = (h, re) => JSON.stringify([...new Set([...h.replace(/&amp;/g, '&').matchAll(re)].map(m => m[1]))].sort());
  const text = h => norm(new DOMParser().parseFromString(h.replace(/<style[\s\S]*?<\/style>/g, ''), 'text/html').body.textContent.replace(/\u00a0/g, ' '));
  const go = h => uniq(h, /\/go\/([a-z0-9-]+\/[a-z0-9-]+)/g);
  const diff = (a, b) => [text(a) === text(b) ? '' : 'words', uniq(a, /<img[^>]+src="([^"]+)"/g) === uniq(b, /<img[^>]+src="([^"]+)"/g) ? '' : 'pictures', uniq(a, /[?&]((?:c|to)=[a-z0-9-]+)/g) === uniq(b, /[?&]((?:c|to)=[a-z0-9-]+)/g) ? '' : 'page codes'].filter(Boolean).join('+');
  window.__trk = async (mode, plan, hi) => {
    const res = { mode, plan, lines: [], bad: [], replaced: 0, tracked: 0 }; window.__trkres = res;
    try {
      const man = await fetch(window.__trkBase + 'manifest.json').then(r => r.json());
      const list = man.filter(m => m.plan === plan && !!m.hi_there === !!hi).sort((a, b) => a.no - b.no);
      for (let i = 0; i < 40 && window.__emailNodes().length < list.length; i++) await sleep(500);
      res.nodes = window.__emailNodes().length; res.expected = list.length;
      if (res.nodes !== res.expected) { res.bad.push('email count differs'); res.done = true; return res; }
      for (const t of list) {
        const nodes = window.__nodeBySubject(t.subject);
        if (nodes.length !== 1) { res.bad.push(t.no + ': ' + nodes.length + ' nodes for ' + t.subject); continue; }
        const r = await fetch(window.__trkBase + t.name + '.html'); const html = await r.text();
        if (!r.ok || html.length < 2000) { res.bad.push(t.no + ': file did not load'); continue; }
        let p = null;
        for (let k = 0; k < 2 && !p; k++) { await window.__openEl(nodes[0]); p = await window.__waitPanel(t.subject); }
        if (!p) { res.bad.push(t.no + ': panel never showed'); continue; }
        let d = diff(p.d, html), stale = false;
        if (d && window.__trkOld) { const old = await fetch(window.__trkOld + t.name + '.html').then(x => x.ok ? x.text() : ''); if (old && !diff(p.d, old)) { if (mode !== 'load') { res.lines.push(t.no + ': earlier copy, not tracked yet'); continue; } d = ''; stale = true; } }
        if (d) { res.bad.push(t.no + ': live differs in ' + d); continue; }
        if (!stale && go(p.d) === go(html)) { res.tracked++; res.lines.push(t.no + ': tracked'); continue; }
        if (mode !== 'load') { res.lines.push(t.no + ': matches, not tracked yet'); continue; }
        p.ed.setData(html); await sleep(900);
        const now = p.ed.getData();
        if (diff(now, html) || go(now) !== go(html)) { res.bad.push(t.no + ': editor did not take it'); continue; }
        const sv = window.__panelSave(); if (!sv) { res.bad.push(t.no + ': no Save button'); continue; }
        sv.click(); await sleep(2500); res.replaced++; res.lines.push(t.no + ': replaced');
      }
    } catch (e) { res.bad.push('stopped: ' + (e && e.message)); }
    res.done = true; return res;
  };
  return 'tracked loader ready';
})()
