// Current personal branding across the regenerated site and both listing shells.
// June 2026 report preserves its original historical signature.
const fs = require("fs");
const path = require("path");
const ROOT = path.resolve(__dirname, "..");
const NAME = "LPT Network Realty, LLC";
const OLD = /LPT Realty/;
const HISTORICAL = '<h2 class="article-subhead" style="margin-top:28px">LPT Realty · CO License #100090441 ·</h2>';
function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory() && e.name !== "assets") walk(p, out);
    else if (e.name.endsWith(".html")) out.push(p);
  }
  return out;
}
const files = walk(path.join(ROOT, "site")).concat(
  ["_listing-page-shell.html", "_listing-page-shell-tllsh.html"].map(f => path.join(ROOT, "netlify", "functions", "lib", f)));
const errors = [];
for (const f of files) {
  const html = fs.readFileSync(f, "utf8");
  const copy = html.replace(HISTORICAL, "");
  const rel = path.relative(ROOT, f);
  if (/<header class="site-header">/.test(html) && !/<span class="brokerage"[^>]*>LPT Network Realty, LLC<\/span>/.test(html)) errors.push(rel + " missing legal header");
  if (/src="[^"]*lpt-logo\.png"/i.test(html)) errors.push(rel + " old logo");
  if (OLD.test(copy)) errors.push(rel + " old firm name outside dated signature");
  if (html.includes('"@type": "RealEstateAgent"') && !html.includes('"worksFor": {"@type": "Organization", "name": "' + NAME + '"}')) errors.push(rel + " incorrect agent schema");
}
if (errors.length) { console.log("FAIL " + errors.join("\nFAIL ")); process.exit(1); }
console.log("All checks passed: " + files.length + " generated pages and listing shells.");
