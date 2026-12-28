// "Every setting is in place" on /status (Christine, Dec 27, 2026): a setting missing in Netlify is caught by the
// daily Connections check. The light is public; the missing name is only in the detail, which needs the status key.
"use strict";
process.exitCode = 1;
const fs = require("fs");
const path = require("path");
const FN = path.resolve(__dirname, "..", "netlify", "functions");
const { settingsRow, MUST_BE_SET, SETTINGS_ROW } = require(`${FN}/lib/_settings-check.js`);
let failures = 0;
const check = (l, c, x) => { if (c) console.log(`  ok   ${l}`); else { failures++; console.log(`  FAIL ${l}${x ? ` — ${x}` : ""}`); } };

const all = Object.fromEntries(MUST_BE_SET.map((n) => [n, "made-up-value"]));
const good = settingsRow(all);
check("all set = ok, optional row, the name Seller Intelligence looks for", good.ok === true && good.optional === true && good.name === "Every setting is in place" && SETTINGS_ROW === good.name);
const bad = settingsRow({ ...all, HUB_API_URL: "  " });
check("an empty one counts as missing", bad.ok === false && bad.detail.includes("HUB_API_URL"), bad.detail);
check("the public part (name) never names it", !bad.name.includes("HUB_API_URL"));
check("no value is ever in the row", !JSON.stringify([good, bad]).includes("made-up-value"));

const sources = [];
const walk = (dir) => { for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
  if (e.name === "node_modules" || e.name === "_settings-check.js") continue;
  const p = path.join(dir, e.name);
  if (e.isDirectory()) walk(p); else if (/\.(m?js|ts)$/.test(e.name)) sources.push(fs.readFileSync(p, "utf8"));
} };
walk(FN);
const code = sources.join("\n");
const unread = MUST_BE_SET.filter((n) => !new RegExp(`\\b${n}\\b`).test(code));
check("every name on the list is one the functions read", unread.length === 0, unread.join(", "));
check("/status has the row", fs.readFileSync(`${FN}/site-health.js`, "utf8").includes('require("./lib/_settings-check").settingsRow()'));

console.log(failures ? `\n${failures} failed` : "\nAll checks passed.");
process.exitCode = failures ? 1 : 0;
