// No RealScout links or wording on the site (Christine, Nov 29, 2026: "remove outdated
// RealScout messaging"; buyers go to Lofty, home values to her own HomeownerDB page).
//
// Removed that day: the mountain pages' "Search Live Mountain Listings With Christine"
// RealScout button (build/build.py) and the area map's RealScout link for an empty area
// (build/assets/js/explore-map.js). Pinned here:
//   1. the source: no realscout.com address and no RealScout wording in what the
//      builder and the site's own scripts can put on a page (comments aside);
//   2. the built site/ (tests/run-all.sh builds it first): no page links to
//      realscout.com or names RealScout.
// RealScout itself is not cancelled; only the site's messaging is gone.
"use strict";
const fs = require("fs");
const path = require("path");
const ROOT = path.resolve(__dirname, "..");
let failures = 0;
const check = (l, c, x) => { if (c) console.log(`  ok   ${l}`); else { failures++; console.log(`  FAIL ${l}${x ? ` — ${x}` : ""}`); } };

const RS_LINK = /https?:\/\/([a-z0-9-]+\.)*realscout\.com/i;
const RS_WORD = /realscout/i;

console.log("1. The source");
const codeLines = (file, comment) => fs.readFileSync(path.join(ROOT, file), "utf8").split("\n")
  .filter((l) => !comment.test(l.trim()));
const py = codeLines("build/build.py", /^#/);
check("build/build.py: no realscout.com address", !py.some((l) => RS_LINK.test(l)));
check("build/build.py: no RealScout wording outside comments", !py.some((l) => RS_WORD.test(l)),
  py.filter((l) => RS_WORD.test(l)).slice(0, 2).join(" | "));
const js = codeLines("build/assets/js/explore-map.js", /^\/\//);
check("explore-map.js: no realscout.com address", !js.some((l) => RS_LINK.test(l)));
check("explore-map.js: no RealScout wording outside comments", !js.some((l) => RS_WORD.test(l)));

console.log("2. The built site");
const SITE = path.join(ROOT, "site");
if (!fs.existsSync(SITE)) check("site/ exists (tests/run-all.sh builds it first)", false);
else {
  const bad = [];
  const walk = (d) => {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const p = path.join(d, e.name);
      if (e.isDirectory()) walk(p);
      else if (e.name.endsWith(".html")) {
        const t = fs.readFileSync(p, "utf8");
        if (RS_LINK.test(t) || RS_WORD.test(t)) bad.push(path.relative(SITE, p));
      }
    }
  };
  walk(SITE);
  check("no built page links to realscout.com or names RealScout", bad.length === 0, bad.slice(0, 5).join(", "));
}

console.log(failures ? `\n${failures} check(s) FAILED` : "\nAll checks passed");
process.exit(failures ? 1 : 0);
