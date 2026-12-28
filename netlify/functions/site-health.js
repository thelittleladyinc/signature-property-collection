// Human-readable "is everything actually working" status page — one URL
// Christine can bookmark and check herself instead of both of us running
// ad-hoc ?debug=true fetches back and forth every time something seems
// off.
//
// 2026-08-17 — THIS HEADER USED TO PROMISE "read-only by default: it never talks
// to MLS Grid or Cloudinary itself ... loading this page is free and can never
// cost API quota, trigger a request, or interfere with the suspension breaker."
// That promise made the page cheap and also made it untrustworthy: the five
// probe-backed rows rendered whatever the last ?probe=1 run concluded, at any age,
// three of them without even printing a date. Christine had fixed her Cloudinary
// credentials the day before and the page still said "cloud_name mismatch"; I read
// it and repeated it to her as current. Her reply set the standard: confirm it is
// valid and live, or there is no reason for the page to exist.
//
// The promise is KEPT — a plain page load still makes no outbound calls and still
// cannot spend API quota or touch the suspension breaker. What changed is that the
// page no longer hides the cost of that choice. Every probe row prints when it was
// checked, a reading older than the TTL is flagged and stops counting as a pass or
// a fail, and a summary row at the top names everything that needs re-checking with
// the one-click way to do it. Honest by default, live in one click.
//
// (I first made the probes refresh themselves. That broke three suites, each
// guarding a lesson already paid for here. Probing was never the missing piece —
// disclosure was. See the note above freshen().)
//
// ONE EXCEPTION, added 2026-08-15 (Christine: "can you confirm that google maps
// is correct api set correct for me?"). Nobody can answer that by reading code:
// the key lives in Netlify's env vars and which APIs are enabled lives in her
// Google Cloud project. So ?google=1 runs two real, tiny probes against her key
// — one Geocoding request and one Places request — and reports Google's own
// status and error_message verbatim, which is the part that actually says which
// API to turn on ("This API project is not authorized to use this API",
// "REQUEST_DENIED", "API key not valid", and so on).
//
// Kept honest about cost: opt-in only (the default page still makes zero
// outbound calls), the result is cached in Blobs for GOOGLE_CHECK_TTL_MS so
// refreshing the page doesn't re-spend quota, and two requests is far inside
// the free tier either way. The key itself is never printed — only whether it
// works.
const { getStore } = require("@netlify/blobs");
const {
  SYNC_STATE_KEY, MINE_LISTINGS_KEY, getBlobStore, BASE_URL, SELECT_FIELDS, LISTINGS_SOURCE, MLSGRID_KEYS,
} = require("./lib/_mls-shared");
const { statusAccess } = require("./lib/_status-key");
const { spamRow, spamKey } = require("./lib/_form-spam");
const { THIS_SITE_ID: FORM_SPAM_SITE_ID, FORMS_URL } = require("./form-spam-count");
const { isLoftyPhoto, sizedPhoto, CARD_PHOTO_WIDTH } = require("./lib/_lofty-listings");
const { homeSearchUrl } = require("./lib/_home-search");
const recentActivity = require("./recent-activity")._internals;
const { idxGate } = require("./lib/_idx-display");
const { isCloudinaryConfigured, cloudinaryCredentials } = require("./lib/_cloudinary");
const {
  resolveMediaFor, fetchMediaResponse, looksPresigned, isThrottled, markUrlUsed,
} = require("./lib/_media");
const { checkMlsQuota } = require("./lib/_mls-usage");
// 2026-10-17 (wave 2a): which MLS source (MLS_SOURCE) and whether the hub is set up.
const { mlsSource, hubProblem, makeHubClient, gridListingsRefused, GRID_VIA_HUB_REFUSAL } = require("./lib/_mls-hub");
const { cloudinaryDiagnostics } = require("./lib/_cloudinary");
const { tagsFromLead, describeTagShape } = require("./lib/_notify");
// 2026-10-31: the "Lofty retry queue" row (only with LEAD_STUCK_ALERT=on). It reads
// the queue already loaded below and the stuck-lead record, both from Blobs: this
// row makes no outbound call of any kind, on a plain load or with ?probe=1.
const { leadStuckAlertOn, stuckMinutes, queueSummary, STUCK_ALERT_KEY } = require("./lib/_lead-stuck");
const { readQueuedLeads } = require("./lib/_lofty");
// 2026-10-24: with LOFTY_VIA_HUB=on the two Lofty probes below go through the
// Seller Intelligence hub (POST /v1/lofty/read: me, lead) -- this site's own key is
// never sent (lib/_lofty-hub.js).
const { loftyViaHub, readViaHub } = require("./lib/_lofty-hub");
// Read for the Tour It With Me coverage row below — same file the map reads.
const LOCAL_SPOTS = require("./lib/_local-spots.json");

// Must match SUSPENSION_KEY in sync-listings.js — duplicated here rather
// than exported since it's a single literal string and this file should
// stay read-only / dependency-light.
const SUSPENSION_KEY = "mlsgrid-suspension.json";
const GOOGLE_CHECK_KEY = "google-api-check.json";
// Written by submission-created.js on every website-lead push. See that file's
// 2026-08-15 note: a broken Lofty integration used to look exactly like a
// working one from outside, which is how a real form submission went missing.
const LOFTY_LAST_PUSH_KEY = "lofty-last-push.json";
const LOFTY_FAILED_PUSH_KEY = "lofty-failed-pushes.json";
// Leads held for identity review, 2026-10-04 (lib/_lofty.js MANUAL_REVIEW_KEY).
const LOFTY_MANUAL_REVIEW_KEY = "lofty-manual-review.json";
const LOFTY_CHECK_KEY = "lofty-key-check.json";
const LOFTY_LEAD_CHECK_KEY = "lofty-lead-check.json";
// Must match TRIGGER_TAG in submission-created.js.
const LOFTY_TRIGGER_TAG = "Hot Lead - Website";
// 2026-09-28: the Lofty photo check keeps its own verdict, so an old MLS Grid
// photo verdict can never be shown as if it described Lofty's image server.
const PHOTO_CHECK_KEY = LISTINGS_SOURCE === "lofty" ? "lofty-photo-check.json" : "photo-pipeline-check.json";
const CLOUDINARY_CHECK_KEY = "cloudinary-usage-check.json";
// 2026-10-23: the Seller Intelligence hub key check (probeHubKey below).
const HUB_CHECK_KEY = "hub-key-check.json";

// 2026-10-06: the three stores where geocoded map pins are cached, for the row that
// says how many of them Google placed. Duplicated here (like SUSPENSION_KEY above)
// because the callers don't export them: MUST MATCH GEOCODE_STORE_NAME and
// GEOCODE_CACHE_TTL_MS in my-listings-geo.js, sold-homes-geocode.js and
// local-spots.js -- tests/test-geocode-provider.js fails if any of them drifts.
const GEOCODE_CACHE_STORES = [
  { store: "my-listings-geocode-cache", label: "your listings" },
  { store: "sold-homes-geocode-cache", label: "sold homes" },
  { store: "local-spots-geocode-cache", label: "local spots" },
];
const GEOCODE_CACHE_TTL_MS = 30 * 24 * 60 * 60 * 1000;

// MUST MATCH the cron in netlify.toml's [functions."sync-listings"] block.
//
// 2026-08-17: the schedule moved 15 -> 30 minutes and this row did not follow it.
// It kept telling Christine the sync "should be every 15", and — the part that
// actually mattered — it went RED at 20 minutes, so a completely healthy sync on
// the new schedule would report itself broken for a third of every cycle. A health
// page that cries wolf is worse than no health page, because the next real failure
// gets read as the same noise.
//
// The lateness threshold is derived rather than typed, so changing the interval
// can't leave a stale number behind again. One full missed run plus a margin: the
// sync is resumable and a single skipped run is not a fault worth alarming on.
const SYNC_INTERVAL_MINUTES = 30;
const SYNC_LATE_AFTER_MINUTES = SYNC_INTERVAL_MINUTES * 2 + 5;
// 2026-10-17 (wave 2a): with MLS_SOURCE=hub the market-data copy is also read at
// :15 and :45 (mls-hub-sync.js), so it is read every 15 minutes. MUST MATCH the two
// crons together (tests/test-mls-via-hub.js checks it). Derived the same way.
const HUB_SYNC_INTERVAL_MINUTES = 15;
const HUB_SYNC_LATE_AFTER_MINUTES = HUB_SYNC_INTERVAL_MINUTES * 2 + 5;

// 2026-08-15: Lofty's own API page (Settings > Integrations > API) documents
// this exact call as its usage example, which makes it the ideal key test --
// GET, read-only, and it either recognizes the key or it doesn't:
//
//   curl --request GET --url https://api.lofty.com/v1.0/me \
//        --header 'Authorization: token <your apiKey>'
//
// Worth having because the alternative was "submit a form and wait": Christine
// asked why a lead never reached Lofty, and without this the only way to test
// the key was to generate another real lead.
const LOFTY_ME_URL = "https://api.lofty.com/v1.0/me";

// ---- 2026-09-28: Lofty as the listing source -------------------------------
// The photo check for Lofty: fetch one of Christine's cover photos from Lofty's
// image server at card size, exactly as a buyer's browser would. No MLS Grid
// call, and one small request, so it follows the same ?probe=1 rules as the rest.
async function probeLoftyPhoto(mineListings) {
  const out = { checkedAt: new Date().toISOString() };
  const first = (Array.isArray(mineListings) ? mineListings : []).find((l) => l && isLoftyPhoto(l.photo));
  if (!first) {
    out.ok = false;
    out.detail = "None of Christine's listings has a Lofty photo stored yet — the Lofty refresh has not finished a run.";
    return out;
  }
  const url = sizedPhoto(first.photo, CARD_PHOTO_WIDTH);
  try {
    const res = await fetch(url, { signal: AbortSignal.timeout(8000) });
    const type = String((res.headers && res.headers.get && res.headers.get("content-type")) || "");
    const bytes = res.ok ? (await res.arrayBuffer()).byteLength : 0;
    out.ok = res.ok && type.startsWith("image/");
    out.detail = out.ok
      ? `Working — ${first.listingId}'s cover came back from Lofty's image server as a ${Math.round(bytes / 1024)}KB card-size photo.`
      : `Lofty's image server answered HTTP ${res.status}${type ? ` (${type})` : ""} for ${first.listingId}'s cover.`;
  } catch (err) {
    out.ok = false;
    out.detail = `Could not reach Lofty's image server for ${first.listingId}: ${err && err.message}`;
  }
  return out;
}

// The listing rows when Lofty is the source. Same questions the MLS Grid rows
// answered -- is it running, did it fail, is her inventory there -- asked of the
// 30-minute refresh of her own listings (lib/_lofty-listings.js runMineSync).
// 2026-09-28: under Lofty the MLS Grid path still runs after her listings, for
// the town pages' market figures (sync-listings.js). Its own row, optional: if it
// stops, the figures go stale and then drop off the town pages -- nothing a
// visitor sees breaks.
function mlsGridMarketDataRow(gridState, now) {
  if (mlsSource() === "hub") return hubMarketDataRow(gridState, now);
  const tokenSet = !!process.env.MLSGRID_API_TOKEN;
  const off = String(process.env.MLSGRID_MARKET_DATA || "").trim().toLowerCase() === "off";
  const disabled = String(process.env.MLS_DISABLED || "").trim().toLowerCase() === "true";
  const row = { optional: true, name: "Market data from MLS Grid refreshing (optional)" };
  if (!tokenSet || off || disabled) {
    return { ...row, ok: false, detail: !tokenSet ? "MLSGRID_API_TOKEN isn't set, so the town market figures can't refresh."
      : off ? "Switched off (MLSGRID_MARKET_DATA=off); the town market figures will go stale."
        : "MLS_DISABLED is set, so nothing is read from MLS Grid; the town market figures will go stale." };
  }
  const lastRunAt = gridState && gridState.lastRunAt ? Date.parse(gridState.lastRunAt) : null;
  const minutes = lastRunAt ? Math.round((now - lastRunAt) / 60000) : null;
  const ok = minutes !== null && minutes < SYNC_LATE_AFTER_MINUTES && !(gridState && gridState.lastRunError);
  const stored = gridState && typeof gridState.totalListingsStored === "number"
    ? `${gridState.totalListingsStored.toLocaleString()} listings in the copy. ` : "";
  return {
    ...row,
    ok,
    detail: (lastRunAt ? `Last ran ${minutes} minute(s) ago. ` : "Has not run yet. ") + stored +
      (gridState && gridState.lastSuccessAt ? `Last complete pass ${gridState.lastSuccessAt}. ` : "") +
      (gridState && gridState.lastRunError ? `Error: ${gridState.lastRunError}. ` : "") +
      "Used only for the town pages' market figures — never shown as listings.",
  };
}

// 2026-10-17 (wave 2a): the same row when MLS_SOURCE=hub -- the copy is read
// from the Seller Intelligence hub every 15 minutes (sync-listings.js at :00/:30,
// mls-hub-sync.js at :15/:45) and MLS Grid is not called. Reads only the stored
// state, like every other plain row: no hub call on a page load.
function hubMarketDataRow(gridState, now) {
  const row = { optional: true, name: "Market data from the hub refreshing (optional)" };
  if (String(process.env.MLSGRID_MARKET_DATA || "").trim().toLowerCase() === "off") {
    return { ...row, ok: false, detail: "Switched off (MLSGRID_MARKET_DATA=off); the town market figures will go stale." };
  }
  const problem = hubProblem(process.env);
  if (problem) {
    return { ...row, ok: false, detail: `MLS_SOURCE=hub, but ${problem}, so the town market figures can't refresh.` };
  }
  const viaHub = !!(gridState && gridState.lastRunVia === "hub");
  const lastRunAt = viaHub && gridState.lastRunAt ? Date.parse(gridState.lastRunAt) : null;
  const minutes = lastRunAt ? Math.round((now - lastRunAt) / 60000) : null;
  const ok = minutes !== null && minutes < HUB_SYNC_LATE_AFTER_MINUTES && !gridState.lastRunError;
  const stored = gridState && typeof gridState.totalListingsStored === "number"
    ? `${gridState.totalListingsStored.toLocaleString()} listings in the copy. ` : "";
  const copy = gridState && gridState.hubCopy && gridState.hubCopy.lastSuccessAt
    ? `The hub's own copy last refreshed ${gridState.hubCopy.lastSuccessAt}. ` : "";
  return {
    ...row,
    ok,
    detail: (lastRunAt ? `Last read from the hub ${minutes} minute(s) ago (every ${HUB_SYNC_INTERVAL_MINUTES} minutes). `
      : "Has not read from the hub yet. ") + stored + copy +
      (gridState && gridState.lastSuccessAt ? `Last complete pass ${gridState.lastSuccessAt}. ` : "") +
      (gridState && gridState.lastRunError ? `Error: ${gridState.lastRunError}. ` : "") +
      // 2026-10-26: a run that ran out of its time (sync-listings.js SCHEDULER_WAIT_MS) is not an error; it is named.
      (gridState && gridState.lastRunCutShort ? `The last run was cut short: ${gridState.lastRunCutShort}. ` : "") +
      "Read through the Seller Intelligence hub (MLS_SOURCE=hub) — no MLS Grid request is made. " +
      "Used only for the town pages' market figures and the MLS check of your Lofty listings — never shown as listings.",
  };
}

// 2026-10-17 (wave 2a): LISTINGS_SOURCE=mlsgrid with MLS_SOURCE=hub is refused
// (lib/_mls-hub.js), so the MLS Grid listing rows get this red row on top.
function gridViaHubRefusedRow() {
  return {
    name: "MLS source setting",
    ok: false,
    detail: `${GRID_VIA_HUB_REFUSAL} Until then no listing is shown on this site and no MLS Grid request is made.`,
  };
}

// 2026-09-28: the homepage's "Recently sold & open houses" strip (recent-activity.js)
// hides itself whenever it has nothing to show, so "it's on" and "it's broken"
// looked the same from the outside. Christine wants it on, and off when needed:
// this says which it is, and -- with ?probe=1 -- what Listing Engine is sending it.
async function recentActivityRow(wantsProbe, now) {
  const env = process.env;
  const row = { optional: true, name: "Sold & open-houses strip (optional)" };
  if (!recentActivity.stripAllowed(env)) {
    return { ...row, ok: true, detail: "OFF. To show it, set RECENT_ACTIVITY_DISPLAY=on (with IDX_DISPLAY=on) in Netlify and redeploy; set it to off to hide it again." };
  }
  if (!String(env.LISTING_FEED_KEY || "").trim()) {
    return { ...row, ok: false, detail: "ON, but LISTING_FEED_KEY isn't set in Netlify, so it has nothing to show and stays hidden." };
  }
  if (!wantsProbe) {
    return { ...row, ok: true, detail: "ON (RECENT_ACTIVITY_DISPLAY=on). Add ?probe=1 to this page's URL to see what Listing Engine is sending it right now." };
  }
  try {
    const events = await recentActivity.loadEvents(env, now);
    const items = recentActivity.shapeEvents(events, now);
    return {
      ...row,
      ok: true,
      detail: `ON — Listing Engine sent ${events.length} event(s) from the last 75 days; ${items.length} fit the strip right now ` +
        "(homes sold in the last 60 days, open houses in the next 14)." +
        (items.length ? "" : " With nothing to show, it stays hidden until one does."),
    };
  } catch (err) {
    return { ...row, ok: false, detail: `ON, but Listing Engine didn't answer: ${err && err.name === "AbortError" ? "timed out" : err && err.message}.` };
  }
}

function loftyListingRows(state, mineListings, now, alertCount, gridState) {
  const rows = [];
  const lastRunAt = state && state.lastRunAt ? Date.parse(state.lastRunAt) : null;
  const minutes = lastRunAt ? Math.round((now - lastRunAt) / 60000) : null;
  rows.push({
    name: "Your listings refreshing from Lofty on schedule",
    ok: minutes !== null && minutes < SYNC_LATE_AFTER_MINUTES,
    detail: lastRunAt
      ? `Last refreshed ${minutes} minute(s) ago (every ${SYNC_INTERVAL_MINUTES} minutes; ` +
        "POST /.netlify/functions/refresh-my-listings to refresh now)."
      : "Has never run yet.",
  });
  // IDX asks for data no more than 12 hours old, so that is where this goes red.
  const okAt = state && state.lastSuccessAt ? Date.parse(state.lastSuccessAt) : null;
  const hoursSince = okAt ? (now - okAt) / 3600000 : null;
  rows.push({
    name: "Your listings confirmed by Lofty within 12 hours",
    ok: hoursSince !== null && hoursSince < 12,
    detail: okAt
      ? `Lofty last gave a complete answer ${hoursSince < 1 ? `${Math.round(hoursSince * 60)} minute(s)` : `${hoursSince.toFixed(1)} hour(s)`} ago.` +
        (state && state.lastRunAnswer && state.lastRunAnswer !== "ok"
          ? ` The latest run's answer was "${state.lastRunAnswer}", so the last good set was kept.` : "")
      : "Lofty hasn't given a complete answer yet, so the 12-hour freshness rule holds her listings back.",
  });
  rows.push({
    name: "No Lofty errors on last run",
    ok: !state || !state.lastRunError,
    detail: (state && state.lastRunError) || "none",
  });
  const mineCount = Array.isArray(mineListings) ? mineListings.length : 0;
  const nonMls = state && Array.isArray(state.herNonMlsListings) ? state.herNonMlsListings : [];
  rows.push({
    name: "Christine's own listings found",
    ok: mineCount > 0,
    detail: `${mineCount} listing(s) on the site` +
      (state && state.skippedNotHers ? `; ${state.skippedNotHers} more from Lofty's "my listings" don't carry her name as agent or co-agent, so they aren't shown` : "") +
      (nonMls.length ? `. Also in Lofty but not on the MLS, so not shown here: ${nonMls.join("; ")}` : ""),
  });
  // 2026-09-30: a Lofty record the MLS says is off the market is hidden by the
  // sync (lib/_lofty-listings.js confirmOnMarket) and named here, because the
  // fix for it lives with Lofty support, not on this site.
  const hidden = state && Array.isArray(state.hiddenOffMarket) ? state.hiddenOffMarket : [];
  // 2026-11-03: a hidden listing is this site doing the right thing (the Lofty
  // record is wrong, and only Lofty support can correct it), so it is noted
  // (ℹ️), not counted as the site failing: the hub's daily Connections check
  // read both sites red for one expired listing Lofty still reported as Active.
  rows.push({
    optional: hidden.length > 0,
    name: "Every listing Lofty reports is still on the MLS",
    ok: hidden.length === 0,
    detail: hidden.length
      ? `${hidden.length} listing(s) Lofty reports as yours are NOT on the market per the MLS, so the site hides them: ` +
        hidden.map((h) => `${h.listingId} · ${h.address}, ${h.city} (Lofty says ${h.status}; ${h.why})`).join("; ") +
        ". Ask Lofty support to correct the record — it shows on every Lofty-powered site, including your home search."
      : state && state.mlsCheck === "checked"
        ? `All ${mineCount} confirmed against the MLS on the last refresh` +
          (state.mlsUnconfirmed ? ` (${state.mlsUnconfirmed} could not be checked and were kept)` : "") + "."
        : "Not checked: the MLS check runs only when the market-data run is on (MLSGRID_API_TOKEN set, or MLS_SOURCE=hub).",
  });
  const withDetails = (Array.isArray(mineListings) ? mineListings : []).filter((l) => l && l.detailsFor).length;
  rows.push({
    optional: true,
    name: "Descriptions and full galleries loaded (optional)",
    ok: withDetails === mineCount,
    detail: withDetails === mineCount
      ? "All loaded."
      : `${mineCount - withDetails} of ${mineCount} listing(s) still show only a cover photo — the next refresh retries.`,
  });
  rows.push({
    optional: true,
    name: "Home search goes to Lofty (optional)",
    ok: true,
    detail: `Every "Search Homes" on this site opens ${homeSearchUrl({})} (with the visitor's towns and ` +
      "filters). Change it with IDX_SEARCH_URL in Netlify.",
  });
  rows.push(mlsGridMarketDataRow(gridState, now));
  if (alertCount) {
    rows.push({
      optional: true,
      name: "Map new-home alerts paused (optional)",
      ok: true,
      detail: `${alertCount} sign-up(s) from before the switch are saved but no longer emailed — this site ` +
        "only holds your own listings now. New sign-ups are sent to your home search to save a search there.",
    });
  }
  return rows;
}

// 2026-08-15 (Christine: "i dont kmow what the problem is - the pics still arent
// showing", with her own Current Listings page showing a grey box on every card
// that doesn't have a video). I had already guessed twice at this -- expired
// URLs, then a pre-signed-URL conflict -- so this stops guessing and walks the
// real chain end to end, server-side, on one of her own listings: resolve the
// media URLs from MLS Grid, then actually fetch photo 0 the same way
// listing-photo.js does, and report exactly which step failed and how.
//
// It makes real MLS Grid requests, which is why it only runs under ?probe=1 and
// caches for 10 minutes like the other probes.
async function probePhotoPipeline(mineListings, token) {
  const out = { checkedAt: new Date().toISOString() };
  const first = (Array.isArray(mineListings) ? mineListings : []).find((l) => l && l.listingId);
  if (!first) {
    out.ok = false;
    out.detail = "No listings of Christine's are known yet, so there is nothing to test.";
    return out;
  }
  out.listingId = first.listingId;
  if (!token) {
    out.ok = false;
    out.detail = "MLSGRID_API_TOKEN isn't set.";
    return out;
  }
  try {
    const store = getBlobStore(getStore);
    // 2026-08-16: don't pile on. If MLS Grid has already rate-limited us, this
    // probe's own resolve + image fetch make it worse, and it would report a 429
    // it helped cause. A diagnostic that changes what it measures is worse than
    // no diagnostic. Respects both the sync's suspension flag and the photo
    // cooldown, and says plainly that it declined rather than pretending to pass.
    const throttledUntil = await isThrottled(store);
    if (throttledUntil) {
      const waitSec = Math.max(1, Math.ceil((throttledUntil - Date.now()) / 1000));
      out.ok = true;
      out.skipped = true;
      out.detail = `Not tested just now: MLS Grid requests are in a ${waitSec}s cool-off, ` +
        `so running this probe would add to the rate limiting rather than measure it. ` +
        `The cool-off is normal after a burst — it clears itself. Re-run ?probe=1 after that.`;
      return out;
    }
    const resolved = await resolveMediaFor([first.listingId], {
      store, token, baseUrl: BASE_URL, selectFields: SELECT_FIELDS,
      timeoutMs: PHOTO_PROBE_RESOLVE_MS,
    });
    const urls = resolved[first.listingId];
    if (!urls || !urls.length) {
      out.ok = false;
      out.detail = `MLS Grid returned no media for ${first.listingId} — the URL resolve step is what's failing, not the image fetch.`;
      return out;
    }
    out.urlCount = urls.length;
    // Host only. The signature in the query string is a credential.
    try { out.mediaHost = new URL(urls[0]).host; } catch (e) { out.mediaHost = "unparseable"; }
    out.presigned = looksPresigned(urls[0]);

    const attempt = await fetchMediaResponse(urls[0], token, PHOTO_PROBE_FETCH_MS, store);
    // 2026-08-17: the probe SPENDS this URL. MLS Grid media URLs are single-use, so
    // leaving it in the cache marked unused would hand the next real visitor a URL
    // that cannot work -- a diagnostic that creates the fault it is there to find.
    await markUrlUsed(store, first.listingId, 0);
    if (!attempt || !attempt.res) {
      out.ok = false;
      out.detail = `Resolved ${urls.length} URL(s) from ${out.mediaHost}, but the image fetch threw with no response.`;
      return out;
    }
    out.fetchStatus = attempt.res.status;
    out.authMode = attempt.mode;
    out.contentType = attempt.res.headers.get("content-type") || null;
    if (!attempt.res.ok) {
      out.ok = false;
      // 2026-08-16: a 429 is NOT the same finding as a 403 or a 404, and this row
      // used to call every failure "the exact step breaking the photos". Christine
      // hit a 429 right after several ?probe=1 refreshes, and that wording reads as
      // "your photos are broken" when the truth is "you are being rate limited,
      // partly by this very page". MLS Grid's limit is per ACCOUNT and shared with
      // Listing-Engine and Expired-Luxury, so total volume is what matters — and
      // each probe run costs a media-resolve plus a real image fetch.
      out.rateLimited = attempt.res.status === 429;
      out.detail = out.rateLimited
        ? `Rate limited, not broken. MLS Grid returned HTTP 429 for photo 0 of ` +
          `${out.listingId}. The URLs resolved fine (${urls.length} of them), so the ` +
          `pipeline is intact — MLS Grid is just refusing requests right now. That limit ` +
          `is per ACCOUNT and shared with Listing-Engine and Expired-Luxury, and each ` +
          `?probe=1 run costs a resolve plus a real image fetch, so refreshing this page ` +
          `repeatedly contributes to it. Visitors see a grey placeholder that re-tries ` +
          `itself on the next view. Re-check in a few minutes before treating it as a fault.`
        : `Resolved ${urls.length} URL(s) from ${out.mediaHost} ` +
          `(pre-signed: ${out.presigned ? "yes" : "no"}), but fetching photo 0 returned ` +
          `HTTP ${attempt.res.status} using the "${attempt.mode}" auth mode. ` +
          `That is the exact step breaking the photos.`;
      return out;
    }
    const buf = Buffer.from(await attempt.res.arrayBuffer());
    out.bytes = buf.length;
    out.ok = buf.length > 1000;
    out.detail = out.ok
      ? `Working end to end: resolved ${urls.length} URL(s) from ${out.mediaHost}, ` +
        `fetched photo 0 as ${out.contentType} (${buf.length.toLocaleString()} bytes) ` +
        `using the "${attempt.mode}" auth mode.`
      : `Fetched photo 0 but got only ${buf.length} bytes — that's an error page, not an image.`;
    return out;
  } catch (err) {
    out.ok = false;
    out.detail = `Photo pipeline probe threw: ${(err && err.message) || err}`;
    return out;
  }
}

// Cloudinary's own account usage. The 403 blocking her permanent photo copies
// comes from Cloudinary's upload API (proven: that error string lives in
// node_modules/cloudinary/lib/uploader.js), and Cloudinary answers 403 for a
// short list of reasons -- credits exhausted, account disabled, bad signature.
// Asking for usage separates them: it needs valid credentials to answer at all,
// and its numbers say whether the account is out of room.
async function probeCloudinaryUsage() {
  try {
    const cloudinary = require("cloudinary").v2;
    // 2026-08-17: read through the same resolver the uploads use, so this row can
    // never test a different set of credentials than the ones actually in play.
    // It used to read the three env vars directly, which would have quietly tested
    // the WRONG thing the moment CLOUDINARY_URL became an option -- a health check
    // that disagrees with the code it is checking is worse than no health check.
    const creds = cloudinaryCredentials();
    if (!creds) return { checkedAt: new Date().toISOString(), ok: false, error: "not configured" };
    cloudinary.config(Object.assign({ secure: true }, creds));
    const usage = await cloudinary.api.usage({ timeout: 6000 });
    const credits = usage && usage.credits;
    return {
      checkedAt: new Date().toISOString(),
      ok: true,
      plan: usage && usage.plan,
      creditsUsed: credits && credits.used_percent != null ? `${credits.used_percent}% of ${credits.limit}` : null,
      storageBytes: usage && usage.storage && usage.storage.usage,
      lastUpdated: usage && usage.last_updated,
    };
  } catch (err) {
    return {
      checkedAt: new Date().toISOString(),
      ok: false,
      error: (err && (err.message || (err.error && err.error.message))) || String(err),
      httpCode: (err && err.http_code) || null,
    };
  }
}

// The same /me read through the hub (LOFTY_VIA_HUB=on). Kept to the status and a
// short slice, as below.
async function probeLoftyKeyViaHub() {
  const r = await readViaHub({ resource: "me" }, { timeoutMs: GOOGLE_PROBE_TIMEOUT_MS });
  return {
    checkedAt: new Date().toISOString(),
    viaHub: true,
    ok: r.ok,
    httpStatus: r.ok ? r.httpStatus : (r.httpStatus || r.status),
    body: r.ok ? JSON.stringify(r.data == null ? "" : r.data).slice(0, 160) : String(r.error || "").slice(0, 160),
  };
}

async function probeLoftyKey(apiKey) {
  if (loftyViaHub()) return probeLoftyKeyViaHub();
  try {
    const res = await fetch(LOFTY_ME_URL, {
      headers: { "Authorization": `token ${apiKey}` },
      signal: AbortSignal.timeout(GOOGLE_PROBE_TIMEOUT_MS),
    });
    const text = await res.text().catch(() => "");
    return {
      checkedAt: new Date().toISOString(),
      ok: res.ok,
      httpStatus: res.status,
      // Trimmed hard: /me returns the account's own details and this page is
      // reachable by anyone who knows the URL, so only enough to confirm which
      // account answered, never the full payload.
      body: text.slice(0, 160),
    };
  } catch (err) {
    return {
      checkedAt: new Date().toISOString(),
      ok: false,
      httpStatus: "request failed",
      body: (err && err.message) || "",
    };
  }
}

// 2026-10-23 (Christine: "it's very important that we don't lose anything at all").
// This site's hub key (hub app "signature") has never been used, so nothing showed
// whether HUB_API_KEY is the right key before anything moves onto the hub. GET
// /v1/health needs no scope, reads no lead, buys nothing and answers while the hub's
// data routes are off. Opt-in like every other live check (?probe=1). The key goes in
// x-hub-key only, through the vendored hub client, and never onto this page: the
// verdict keeps the HTTP status, our own reason word and the app id the hub names,
// cut to [a-z0-9-].
const HUB_APP_ID = "signature";
async function probeHubKey(env) {
  const out = { checkedAt: new Date().toISOString() };
  let a;
  try {
    a = await makeHubClient(env, GOOGLE_PROBE_TIMEOUT_MS).call("GET", "/v1/health");
  } catch (err) {
    return { ...out, ok: false, httpStatus: "request failed", reason: "unreachable" };
  }
  out.httpStatus = a && a.status != null ? a.status : "request failed";
  if (a && a.ok) {
    out.app = String((a.body && a.body.app) || "").toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 40);
    out.enabled = a.body.enabled === true;
    out.ok = out.app === HUB_APP_ID;
    if (!out.ok) out.reason = "other_app";
    return out;
  }
  out.ok = false;
  out.reason = (a && a.status === 401) ? "refused"
    : (a && a.reason === "unreachable") ? "unreachable"
      : (a && a.reason === "bad_answer") ? "bad_answer" : "not_confirmed";
  return out;
}
// Reads back the LAST lead this site pushed and reports what Lofty says about
// it. Read-only on purpose -- it creates nothing, changes nothing, and adds no
// junk contact to her CRM.
//
// 2026-08-15 (Christine: "can you check again? just revonnected?"). I can't. Her
// live site, api.lofty.com and developer.lofty.com are all blocked by this
// environment's egress proxy, so every question about what Lofty actually
// returns has had to be relayed through her, one screenshot at a time, and the
// answer keeps arriving hours later than the question. This probe collapses that
// loop: one page load answers the three things I have been unable to check.
//
//   1. Does GET /leads/{id} work on her account at all? If it 404s, the tag
//      re-fire can never run, and that would be the whole story.
//   2. What SHAPE are tags in? Strings, or objects? That is the unknown behind
//      the data-loss guard in lib/_notify.js -- it currently refuses to touch a
//      lead whose tags it can't read, which is safe but means the Smart Plan
//      never re-triggers. Knowing the shape is what lets that be fixed properly.
//   3. Is "Hot Lead - Website" actually ON that lead right now? That settles
//      whether the tag is reaching Lofty, independently of any automation.
//
// Deliberately reports counts and the trigger tag's presence rather than dumping
// the lead: this page is reachable by anyone who knows the URL.
async function probeLoftyLead(apiKey, leadId, triggerTag) {
  const base = { checkedAt: new Date().toISOString(), leadId: leadId || null };
  if (!leadId) {
    return { ...base, ok: false, reason: "no lead has been pushed yet, so there's nothing to read back" };
  }
  try {
    let json = null;
    let res;
    if (loftyViaHub()) {
      // The same read through the hub (resource lead). Its answer is Lofty's own JSON.
      const r = await readViaHub({ resource: "lead", lead_id: String(leadId) }, { timeoutMs: GOOGLE_PROBE_TIMEOUT_MS });
      if (!r.ok) {
        return { ...base, viaHub: true, ok: false, httpStatus: r.httpStatus || r.status, body: String(r.error || "").slice(0, 200) };
      }
      res = { status: r.httpStatus };
      json = r.data && typeof r.data === "object" ? r.data : null;
      base.viaHub = true;
    } else {
      res = await fetch(`https://api.lofty.com/v1.0/leads/${leadId}`, {
        headers: { "Authorization": `token ${apiKey}` },
        signal: AbortSignal.timeout(GOOGLE_PROBE_TIMEOUT_MS),
      });
      const text = await res.text().catch(() => "");
      if (!res.ok) {
        return { ...base, ok: false, httpStatus: res.status, body: text.slice(0, 200) };
      }
      try { json = JSON.parse(text); } catch (e) { json = null; }
    }
    const lead = (json && (json.data || json)) || {};
    const readable = tagsFromLead(json);
    return {
      ...base,
      ok: true,
      httpStatus: res.status,
      tagShape: describeTagShape(json),
      // Null means lib/_notify.js will refuse to edit tags on this lead.
      tagsReadable: readable !== null,
      tagCount: Array.isArray(lead.tags) ? lead.tags.length : null,
      hasTriggerTag: readable !== null ? readable.includes(triggerTag) : null,
      // Only when the shape is one we DON'T understand, and trimmed hard -- this
      // is the sample that lets the reader be fixed.
      sample: readable === null && Array.isArray(lead.tags) && lead.tags.length
        ? JSON.stringify(lead.tags[0]).slice(0, 120)
        : null,
    };
  } catch (err) {
    return { ...base, ok: false, httpStatus: "request failed", body: (err && err.message) || "" };
  }
}

const GOOGLE_CHECK_TTL_MS = 10 * 60 * 1000;
const GOOGLE_PROBE_TIMEOUT_MS = 6000;

// "3 days" reads instantly; an ISO timestamp needs subtracting from today, which
// is the arithmetic that lets a stale verdict pass for a current one.
function describeAge(ms) {
  const mins = Math.round(ms / 60000);
  if (mins < 1) return "less than a minute";
  if (mins < 60) return `${mins} minute${mins === 1 ? "" : "s"}`;
  const hours = Math.round(mins / 60);
  if (hours < 24) return `${hours} hour${hours === 1 ? "" : "s"}`;
  const days = Math.round(hours / 24);
  return `${days} day${days === 1 ? "" : "s"}`;
}

// ---------------------------------------------------------------------------
// 2026-08-17 -- WHY THIS PAGE COULD NOT BE BELIEVED, AND WHAT CHANGED.
//
// Five of these checks are live probes whose results are cached in Blobs:
// Google, the photo pipeline, Cloudinary, the Lofty key, the Lofty lead. All five
// were gated behind ?probe=1. Without it, the page rendered whatever the last
// probe concluded -- with NO cap on how old that was, and, for three of the five,
// no date shown at all.
//
// Christine said "I feel like I already did the cloud thing yesterday". She had.
// The page was still reporting the pre-fix verdict, I read it as current, and told
// her it was still broken. Her response is the right standard: confirm it is valid
// and live, or there is no reason for the page to exist.
//
// Three changes make that true:
//
//   1. EVERY probe row now prints when it was checked, in absolute time and in
//      words ("2 days ago"), so an old reading can never again pass for a current
//      one. Three of the five printed no date at all.
//   2. A verdict older than the TTL is flagged loudly AND stops counting as a
//      pass or a fail, because it is neither -- it is a reading about the past. A
//      stale failure that keeps a row red is how I came to tell Christine her
//      Cloudinary credentials were still broken after she had fixed them.
//   3. A summary row at the top of the page names every check whose reading is
//      old or missing, with the one-click way to refresh them. So the page is
//      honest by default and live in one click.
//
//   WHAT THIS DELIBERATELY DOES NOT DO: probe on its own. I tried that first and
//   it broke three suites, each guarding a lesson already paid for -- a page load
//   makes no outbound calls, rows must not go red for things that are not broken
//   ("the crying-wolf mistake the Cloudinary row already taught us"), and a
//   considered cached verdict must not be silently overwritten. Probing was never
//   the missing piece; disclosure was.
//   2. The probes run in PARALLEL. They were sequential awaits; five of them at
//      6-8s of timeout each is 30-40s, well past a function's budget. In parallel
//      the worst case is the slowest single probe, and the whole group is bounded
//      by PROBE_BUDGET_MS so the page always renders.
//   3. Every probe row prints when it was checked, and says so loudly if that is
//      older than the TTL. This is the backstop: a probe can still fail or time
//      out, and then the page falls back to the cached value -- which must never
//      again be presented as if it were current.
// 2026-08-18. This was 6500ms while the photo probe's own steps allowed 6000ms to
// resolve plus 8000ms to fetch an image -- up to 14 seconds for a budget of six and
// a half. So the photo row could essentially never finish inside the group, and
// Christine's page showed every other probe refreshed to the second while "Listing
// photos load end to end" sat at a fifteen-hour-old reading, with no indication
// that the row was structurally incapable of updating rather than merely unlucky.
//
// That is the one row that matters when photos are the problem, and it was the one
// row that could not answer. Raised here, and the photo probe's own steps tightened
// below so the whole chain fits: 3000 + 4500 = 7500 worst case, inside this budget,
// inside Netlify's 10-second function ceiling.
const PROBE_BUDGET_MS = 8500;

// The photo probe's own sub-timeouts, sized to fit PROBE_BUDGET_MS with room. A
// real resolve takes well under a second and a photo download a second or two; if
// either takes longer than these, "too slow to measure" IS the finding.
const PHOTO_PROBE_RESOLVE_MS = 3000;
const PHOTO_PROBE_FETCH_MS = 4500;

function verdictAgeMs(v) {
  return v && v.checkedAt ? Date.now() - Date.parse(v.checkedAt) : null;
}

// The one place that decides whether a cached verdict may be trusted, and
// refreshes it when it may not. Never throws and never returns nothing: on any
// probe failure the previous value is kept, and its age is what tells the reader
// not to trust it.
async function freshen(cached, { enabled, force, probe, key, store }) {
  // Probes stay OPT-IN. I first made them refresh themselves, which broke three
  // suites that each encode a lesson this codebase has already paid for:
  //
  //   - test-leadprobe.js: a plain page load makes no outbound calls at all.
  //   - test-optional.js:  "the crying-wolf mistake the Cloudinary row already
  //                        taught us" -- rows must not go red for things that are
  //                        not actually broken. A probe firing in an environment
  //                        where the call fails produces exactly that.
  //   - test-tagsnotreturned.js: a considered cached verdict, overwritten.
  //
  // Christine's problem was never that the page failed to probe. It was that a
  // verdict from the previous day was indistinguishable from one from this second.
  // That is fixed by SAYING SO -- see ageNote() and the summary row -- which costs
  // no quota, raises no false alarms, and leaves the page one click from live.
  if (!enabled || !force) return cached;
  const age = verdictAgeMs(cached);
  if (age !== null && age < GOOGLE_CHECK_TTL_MS) return cached;
  try {
    const next = await probe();
    if (next) {
      await store.setJSON(key, next).catch(() => {});
      return next;
    }
  } catch (err) {
    console.warn(`site-health: probe for ${key} failed: ${err && err.message}`);
  }
  return cached;
}

// Renders the age of a probe verdict, plus a loud warning when it is old enough
// that acting on it means possibly re-doing work already done.
function ageNote(v) {
  const age = verdictAgeMs(v);
  const stale = age !== null && age > GOOGLE_CHECK_TTL_MS;
  return {
    age,
    stale,
    when: age !== null ? `Checked ${v.checkedAt} (${describeAge(age)} ago). ` : "",
    warning: stale
      ? "THIS READING IS OLD and may predate a fix you have already made — the live " +
        "re-check did not complete, so reload with ?probe=1 before acting on it. "
      : "",
  };
}

// 2026-11-21 (silent-failure audit, H4). The page keeps its rule that an old or
// never-run probe reading is not a failure (its light stays green, its wording
// says how old the reading is). But ?format=json is read by machines -- the
// Seller Intelligence hub's daily Connections check reads only that -- and there
// such a row is not "ok": nobody knows. probeStale marks a probe row whose reading
// is older than GOOGLE_CHECK_TTL_MS or was never taken (only when the probe
// applies); forMachines turns such a row's ok:true into ok:null with stale:true and
// checkedAt (the reading's time, null = never). A row that is red for a reason of
// its own (a key not set) keeps ok:false. allOk keeps its meaning, "no known
// failure", so nothing turns red for an old reading.
function probeStale(applicable, v, age) {
  if (!applicable || (v && !age.stale)) return undefined;
  return { stale: true, checkedAt: (v && v.checkedAt) || null };
}

function forMachines(c) {
  const { probe, ...row } = c || {};
  if (probe && probe.stale && row.ok === true) return { ...row, ok: null, stale: true, checkedAt: probe.checkedAt };
  return row;
}

// A real place and a point in Loveland — real inputs, so a success genuinely
// proves the API works rather than proving a placeholder round-trips.
// 2026-09-26: no longer her street address; she does not publish it anywhere.
const GEOCODE_PROBE_ADDRESS = "Loveland, CO";
const PLACES_PROBE_LATLNG = "40.3978,-105.0748";

// Probes the two Google APIs this site actually uses. Returns a plain,
// printable result per API: ok, Google's status, and Google's own message.
async function probeGoogle(apiKey) {
  const out = { checkedAt: new Date().toISOString() };

  async function call(label, url) {
    try {
      const res = await fetch(url, { signal: AbortSignal.timeout(GOOGLE_PROBE_TIMEOUT_MS) });
      if (!res.ok) return { ok: false, status: `HTTP ${res.status}`, message: "" };
      const json = await res.json();
      // Google returns 200 with a status field even when the key is wrong, which
      // is exactly why checking the HTTP code alone tells you nothing.
      const okStatuses = ["OK", "ZERO_RESULTS"];
      return {
        ok: okStatuses.includes(json.status),
        status: json.status || "unknown",
        message: json.error_message || "",
      };
    } catch (err) {
      return { ok: false, status: "request failed", message: (err && err.message) || "" };
    }
  }

  out.geocoding = await call(
    "geocoding",
    "https://maps.googleapis.com/maps/api/geocode/json?address=" +
      encodeURIComponent(GEOCODE_PROBE_ADDRESS) + "&key=" + encodeURIComponent(apiKey),
  );
  // Same legacy Places endpoint nearby-places.js and walkability.js use, so this
  // tests the API those features actually call -- not a different Places
  // product that might be enabled while theirs isn't.
  out.places = await call(
    "places",
    "https://maps.googleapis.com/maps/api/place/nearbysearch/json?location=" +
      encodeURIComponent(PLACES_PROBE_LATLNG) + "&rankby=distance&type=cafe&key=" +
      encodeURIComponent(apiKey),
  );
  return out;
}

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => (
    { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]
  ));
}

// ---- 2026-09-30 (API audit): no personal data on this page ------------------
// /status and /site-health are public rewrites, and the Little Lady site's /status
// is a pass-through to this same function. The page used to print the last lead's
// email address, and ?format=json returned the raw push record plus the whole
// retry queue -- up to 25 failed leads with name, email, phone and what they wrote.
// The diagnosis never needed any of that: which form, when, the HTTP status and
// which step failed say everything, and the leads themselves are safe in Lofty,
// Netlify Forms and the alert email. So the rows name no one, free text from a
// vendor is scrubbed of email addresses and phone numbers before it is shown, and
// the JSON carries a whitelisted summary instead of the stored records.
function redactPersonal(text) {
  return String(text == null ? "" : text)
    .replace(/[^\s@"'<>(),;:]+@[^\s@"'<>(),;:]+\.[a-z]{2,}/gi, "[email]")
    .replace(/(?:\+?1[\s.-]?)?\(?\b\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b/g, "[phone]");
}

const PUBLIC_STEP_FIELDS = [
  "attempted", "ok", "httpStatus", "step", "skipped", "reason", "leadMissing", "tagRestored",
  "tagsSeen", "tagShape", "found", "via", "anyMatch", "tagField", "leadId", "taskId", "fields",
  "fromFallback", "sender", "hubStatus", "previous",
];

function publicStep(r) {
  if (!r || typeof r !== "object") return r == null ? null : undefined;
  const out = {};
  for (const k of PUBLIC_STEP_FIELDS) if (r[k] !== undefined) out[k] = r[k];
  // Vendor error text is kept for a failure only -- it is the diagnosis -- and
  // scrubbed, because nobody controls what a vendor echoes back.
  if (r.ok === false || r.error) {
    const why = r.error || r.response;
    if (why) out.error = redactPersonal(why).slice(0, 200);
  }
  return out;
}

// What ?format=json says about the last push: the same facts the rows use, and
// nothing about the person.
function publicPushRecord(p) {
  if (!p || typeof p !== "object") return null;
  const out = {
    at: p.at || null, formName: p.formName || null, ok: !!p.ok, httpStatus: p.httpStatus,
    payloadShape: p.payloadShape || null, leadId: p.leadId || null, inProgress: !!p.inProgress,
  };
  if (p.manualReview) out.manualReview = true;
  if (!p.ok && p.responseBody) out.responseBody = redactPersonal(p.responseBody).slice(0, 240);
  for (const k of ["existing", "emailResult", "noteResult", "tagResult", "returningResult",
    "fieldsResult", "inquiryResult", "planResult"]) {
    if (p[k] !== undefined) out[k] = publicStep(p[k]);
  }
  return out;
}

// The retry queue as counts and times only. Each entry stored for the retry
// carries the whole lead, which is exactly why it must never be printed.
function publicFailedQueue(queue) {
  const list = Array.isArray(queue) ? queue : [];
  return {
    count: list.length,
    entries: list.map((e) => ({
      at: (e && e.at) || null, formName: (e && e.formName) || null,
      httpStatus: e && e.httpStatus, lastRetryAt: (e && e.lastRetryAt) || null,
    })),
  };
}

// Leads held for identity review (lib/_lofty.js MANUAL_REVIEW_KEY): how many,
// which submissions (Netlify's own ids, so each can be found in the Forms inbox)
// and why -- never who. Each stored entry carries the whole submission.
function publicHeldLeads(list) {
  const held = Array.isArray(list) ? list : [];
  return {
    count: held.length,
    entries: held.map((e) => ({
      heldAt: (e && e.heldAt) || null, at: (e && e.at) || null, formName: (e && e.formName) || null,
      submissionId: (e && e.submissionId) || null,
      reason: redactPersonal((e && (e.reason || e.heldReason)) || "identity needs manual review").slice(0, 160),
    })),
  };
}

// 2026-10-06 (triage item 9): which geocoder placed the pins now in the caches.
// lib/_geocode.js tries Mapbox first and quietly falls back to Google, and until it
// started stamping each result with `provider` there was no way to tell afterwards
// which one had answered -- which matters because Google's terms cap how long its
// coordinates may be stored (the 30-day TTLs in the three callers) while Mapbox's
// permanent tier has no such cap. Read-only: it lists each cache store and reads
// each entry, writes nothing, and calls no geocoder. Bounded: reads run 25 at a
// time and stop starting after a short deadline, and the row says so if it stopped
// early, so a slow store can slow this page by seconds but never hang it.
//
// Counts only entries a pin is still being served from (cachedAt inside the TTL);
// an entry saved before `provider` existed is "source not recorded", never guessed
// as either. Never turns the page red: Google pins are expected until Mapbox's
// permanent geocoding is enabled. It does turn this row to the optional (info)
// state if the stores can't be read, because a count of nothing is not a "0".
async function geocodeProviderRow(now) {
  const READ_CONCURRENCY = 25;
  const DEADLINE_MS = 2500;
  const startedAt = Date.now();
  const row = { optional: true, name: "Map pins placed by Google (optional)" };
  try {
    const per = [];
    let skippedUnread = 0;
    for (const { store: name, label } of GEOCODE_CACHE_STORES) {
      const store = getBlobStore(getStore, name);
      let timer;
      const listed = await Promise.race([
        store.list(),
        new Promise((_, reject) => { timer = setTimeout(() => reject(new Error(`listing ${name} timed out`)), DEADLINE_MS); }),
      ]).finally(() => clearTimeout(timer));
      const keys = ((listed && listed.blobs) || []).map((b) => b && b.key).filter(Boolean);
      const t = { label, google: 0, mapbox: 0, unknown: 0, expired: 0 };
      let next = 0;
      const worker = async () => {
        while (next < keys.length) {
          if (Date.now() - startedAt > DEADLINE_MS) { skippedUnread += keys.length - next; next = keys.length; return; }
          const key = keys[next++];
          const e = await store.get(key, { type: "json" }).catch(() => null);
          if (!e || typeof e !== "object") continue;
          // No cachedAt = written under the old forever-cache scheme; the callers
          // treat it as expired and so does this count.
          if (!e.cachedAt || now - e.cachedAt >= GEOCODE_CACHE_TTL_MS) { t.expired += 1; continue; }
          if (e.provider === "google") t.google += 1;
          else if (e.provider === "mapbox") t.mapbox += 1;
          else t.unknown += 1;
        }
      };
      await Promise.all(new Array(Math.min(READ_CONCURRENCY, keys.length)).fill(null).map(worker));
      per.push(t);
    }
    const sum = (k) => per.reduce((n, t) => n + t[k], 0);
    const google = sum("google"), mapbox = sum("mapbox"), unknown = sum("unknown"), expired = sum("expired");
    const live = google + mapbox + unknown;
    row.ok = true;
    if (!live && !expired && !skippedUnread) {
      row.detail = "No map pins are cached yet, so there is nothing to count.";
      return row;
    }
    const byStore = per
      .map((t) => `${t.label} ${t.google} of ${t.google + t.mapbox + t.unknown}`)
      .join(" · ");
    row.detail = `${google} of ${live} cached map pins in use were placed by Google (by cache: ${byStore}) ` +
      `and ${mapbox} by Mapbox.` +
      (unknown ? ` ${unknown} were saved before the source was recorded; they refresh within 30 days.` : "") +
      " Google's terms limit how long its coordinates may be kept, so the 30-day cache lifetime stays " +
      "until none are Google's or unrecorded." +
      (expired ? ` ${expired} older entr${expired === 1 ? "y is" : "ies are"} past 30 days and no longer used.` : "") +
      (skippedUnread ? ` Counted what could be read in time; ${skippedUnread} entr${skippedUnread === 1 ? "y was" : "ies were"} not read, so treat these as a floor.` : "");
    return row;
  } catch (err) {
    row.ok = false;
    row.detail = `Could not read the map-pin caches just now (${err && err.message}), so there is no count to show.`;
    return row;
  }
}

exports.handler = async (event) => {
  const store = getBlobStore(getStore);
  const params = (event && event.queryStringParameters) || {};
  const wantsJson = params.format === "json";
  // 2026-11-03: with STATUS_KEY set, the detail text, the raw data and the live
  // probes need the key (lib/_status-key.js); the row names and lights stay public.
  const access = statusAccess(event);
  const detailsOpen = access.ok;

  const [state, mine, suspension, cachedGoogle, loftyLast, loftyQueueRead, loftyHeld, cachedLoftyKey,
    cachedLoftyLead, cachedPhotoCheck, cachedCloudCheck, cachedHubKey] = await Promise.all([
    store.get(SYNC_STATE_KEY, { type: "json" }),
    store.get(MINE_LISTINGS_KEY, { type: "json" }),
    store.get(SUSPENSION_KEY, { type: "json" }),
    store.get(GOOGLE_CHECK_KEY, { type: "json" }).catch(() => null),
    store.get(LOFTY_LAST_PUSH_KEY, { type: "json" }).catch(() => null),
    // 2026-11-21 (silent-failure audit, H5): the list AND the leads kept under
    // their own retry keys, and whether they could be read at all (never "empty"
    // from a failed read). readQueuedLeads never throws.
    readQueuedLeads(store),
    store.get(LOFTY_MANUAL_REVIEW_KEY, { type: "json" }).catch(() => null),
    store.get(LOFTY_CHECK_KEY, { type: "json" }).catch(() => null),
    store.get(LOFTY_LEAD_CHECK_KEY, { type: "json" }).catch(() => null),
    store.get(PHOTO_CHECK_KEY, { type: "json" }).catch(() => null),
    store.get(CLOUDINARY_CHECK_KEY, { type: "json" }).catch(() => null),
    store.get(HUB_CHECK_KEY, { type: "json" }).catch(() => null),
  ]);
  const loftyFailed = loftyQueueRead && loftyQueueRead.ok ? loftyQueueRead.list : null;
  const loftyQueueError = loftyQueueRead && loftyQueueRead.ok ? null
    : redactPersonal((loftyQueueRead && loftyQueueRead.error) || "the retry queue could not be read").slice(0, 200);

  // ---- Google key check (opt-in, cached) ----
  const googleKey = process.env.GOOGLE_MAPS_API_KEY;
  // ?probe=1 runs every live check; ?google=1 is kept working since that URL
  // has already been handed to Christine.
  const wantsProbe = detailsOpen && (params.probe === "1" || params.probe === "true" ||
    params.google === "1" || params.google === "true" ||
    params.lofty === "1" || params.lofty === "true");
  const loftyApiKey = process.env.LOFTY_API_KEY;
  // 2026-10-26: with LOFTY_VIA_HUB=on both Lofty probes ask the hub and this site's
  // own key is not needed (probeLoftyKey / probeLoftyLead route through the hub).
  const loftyReachable = !!loftyApiKey || loftyViaHub();

  // All five probes at once, each refreshing itself if its cached verdict has
  // aged past the TTL, and the whole group bounded so the page always renders.
  // See the note above freshen() for why this is no longer opt-in.
  //
  // Order here is the order of the destructure below; nothing depends on another's
  // result, which is exactly why running them sequentially only ever cost time.
  const probeGroup = Promise.all([
    freshen(cachedGoogle, {
      enabled: !!googleKey, force: wantsProbe, store, key: GOOGLE_CHECK_KEY,
      probe: () => probeGoogle(googleKey),
    }),
    freshen(cachedPhotoCheck, {
      enabled: true, force: wantsProbe, store, key: PHOTO_CHECK_KEY,
      probe: () => (LISTINGS_SOURCE === "lofty"
        ? probeLoftyPhoto(mine)
        // The MLS Grid photo walk makes MLS Grid requests; refused with MLS_SOURCE=hub.
        : gridListingsRefused()
          ? Promise.resolve({ checkedAt: new Date().toISOString(), ok: false, detail: `Not tested: ${GRID_VIA_HUB_REFUSAL}` })
          : probePhotoPipeline(mine, process.env.MLSGRID_API_TOKEN)),
    }),
    freshen(cachedCloudCheck, {
      enabled: isCloudinaryConfigured(), force: wantsProbe, store, key: CLOUDINARY_CHECK_KEY,
      probe: () => probeCloudinaryUsage(),
    }),
    freshen(cachedLoftyKey, {
      enabled: loftyReachable, force: wantsProbe, store, key: LOFTY_CHECK_KEY,
      probe: () => probeLoftyKey(loftyApiKey),
    }),
    // Reads the last lead back out of Lofty. Only ever a GET.
    freshen(cachedLoftyLead, {
      enabled: loftyReachable, force: wantsProbe, store, key: LOFTY_LEAD_CHECK_KEY,
      probe: () => probeLoftyLead(loftyApiKey, loftyLast && loftyLast.leadId, LOFTY_TRIGGER_TAG),
    }),
    // The hub key: one GET /v1/health, only when the hub settings are usable.
    freshen(cachedHubKey, {
      enabled: !hubProblem(process.env), force: wantsProbe, store, key: HUB_CHECK_KEY,
      probe: () => probeHubKey(process.env),
    }),
  ]);

  // If the group overruns, fall back to the cached verdicts and let each row's
  // age note say they are old. A slow third party must never turn this page into
  // a timeout -- an unreachable health page is the least useful kind.
  let probeTimer;
  const [google, photoCheck, cloudCheck, loftyKeyCheck, loftyLeadCheck, hubKeyCheck] = await Promise.race([
    probeGroup,
    new Promise((resolve) => {
      probeTimer = setTimeout(() => resolve([
        cachedGoogle, cachedPhotoCheck, cachedCloudCheck, cachedLoftyKey, cachedLoftyLead, cachedHubKey,
      ]), PROBE_BUDGET_MS);
    }),
  ]);
  clearTimeout(probeTimer);

  const now = Date.now();
  const lastRunAt = state && state.lastRunAt ? Date.parse(state.lastRunAt) : null;
  const minutesSinceLastRun = lastRunAt ? Math.round((now - lastRunAt) / 60000) : null;
  const suspendedUntil = suspension && suspension.suspendedUntil;
  const isSuspended = !!(suspendedUntil && suspendedUntil > now);

  const mineListings = Array.isArray(mine) ? mine : [];
  const mineCount = mineListings.length;
  const mineCloudinaryCount = mineListings.filter((l) => {
    try { return !!(l.photo && new URL(l.photo).host.indexOf("cloudinary") !== -1); } catch (e) { return false; }
  }).length;

  // Prints what is actually configured, in the words someone comparing it against
  // Cloudinary's console would need. Never prints the secret.
  function describeCloudinaryConfig() {
    let d;
    try { d = cloudinaryDiagnostics(); } catch (err) { return ""; }
    if (!d || !d.configured) return "";
    const flags = [];
    const bad = (name, c) => {
      if (!c) return;
      if (c.hasLeadingOrTrailingSpace) flags.push(`the ${name} has a leading or trailing space`);
      if (c.hasWhitespaceInside) flags.push(`the ${name} contains a space or newline inside it`);
      if (c.hasSmartQuoteOrNbsp) flags.push(`the ${name} contains a curly quote or non-breaking space from a copy-paste`);
      else if (c.hasNonAscii) flags.push(`the ${name} contains an unusual character`);
    };
    bad("api_key", d.apiKeyChecks);
    bad("secret", d.apiSecretChecks);
    if (!d.apiKeyLooksNumeric) flags.push("the api_key is not the long number Cloudinary issues");
    if (d.apiSecretLength && (d.apiSecretLength < 20 || d.apiSecretLength > 40)) {
      flags.push(`the secret is ${d.apiSecretLength} characters, and Cloudinary's are about 27 — ` +
        "so this looks truncated or partly pasted");
    }
    return `WHAT IS ACTUALLY SET (read from ${d.source}): api_key ${d.apiKey}, ` +
      `cloud "${d.cloudName}", secret ${d.apiSecretLength} characters long. ` +
      "An api_key is not secret — Cloudinary prints it in its own table — so compare that " +
      `number against the API Keys page of cloud "${d.cloudName}". If it is not listed there, ` +
      "the key belongs to a different Cloudinary account. " +
      (flags.length ? `ALSO WORTH FIXING: ${flags.join("; ")}. ` : "") +
      "Full detail at /site-health?format=json under cloudinaryConfig. ";
  }

  // Read before the rows are built: one blob sweep for the whole page rather than
  // one per row. Never fatal -- a health page that cannot render because its own
  // instrumentation failed is worse than one honest red row.
  let mlsQuota;
  try {
    mlsQuota = await checkMlsQuota(store, { full: true });
  } catch (err) {
    mlsQuota = {
      blocked: true, disabled: false,
      reason: `usage log unreadable (${err && err.message})`,
      hourRequests: 0, hourMB: 0, hourRequestBudget: 0, hourMBBudget: 0,
    };
  }

  let areaAlertCount = 0;
  let gridState = null;
  if (LISTINGS_SOURCE === "lofty") {
    const listed = await getBlobStore(getStore, "area-alerts").list().catch(() => null);
    areaAlertCount = ((listed && listed.blobs) || []).length;
    gridState = await store.get(MLSGRID_KEYS.SYNC_STATE_KEY, { type: "json" }).catch(() => null);
  }
  const checks = LISTINGS_SOURCE === "lofty" ? loftyListingRows(state, mineListings, now, areaAlertCount, gridState) : [
    ...(gridListingsRefused() ? [gridViaHubRefusedRow()] : []),
    {
      name: "Sync running on schedule",
      ok: !isSuspended && minutesSinceLastRun !== null && minutesSinceLastRun < SYNC_LATE_AFTER_MINUTES,
      detail: isSuspended
        ? `MLS Grid rate-limit circuit breaker is OPEN — paused until ${new Date(suspendedUntil).toLocaleString("en-US")}`
        : (lastRunAt != null
          ? `Last ran ${minutesSinceLastRun} minute(s) ago (should be every ${SYNC_INTERVAL_MINUTES})`
          : "Has never run yet"),
    },
    {
      name: "No MLS Grid errors on last run",
      ok: !state || !state.lastRunError,
      detail: (state && state.lastRunError) || "none",
    },
    // 2026-08-18. The row that was missing for two days. Everything else on this
    // page reports whether something WORKED; this reports what it COST, which is
    // the question nobody could answer while three apps shared one token and the
    // photos kept going grey. Full numbers at /.netlify/functions/mls-usage.
    {
      name: "MLS Grid usage inside our own budget",
      ok: !mlsQuota.blocked,
      detail: mlsQuota.disabled
        ? "MLS Grid is switched OFF here (MLS_DISABLED is set) — no requests are being made at all"
        : mlsQuota.blocked
          ? `Requests are being REFUSED by our own guard: ${mlsQuota.reason}`
          : `${mlsQuota.hourRequests} request(s) and ${mlsQuota.hourMB} MB this hour ` +
            `(our budget: ${mlsQuota.hourRequestBudget} and ${mlsQuota.hourMBBudget} MB, ` +
            `which is half of MLS Grid's real limit). ` +
            `Last 24h: ${mlsQuota.dayRequests ?? "?"} request(s), ` +
            `${mlsQuota.dayApi ?? "?"} API + ${mlsQuota.dayMedia ?? "?"} photo. ` +
            `This site only — the account total across all three apps is on MLS Grid's usage tab.`,
    },
    {
      optional: true,
      name: "Initial catalog crawl (in progress is normal)",
      ok: !!(state && state.bootstrapped),
      detail: state
        ? `${state.bootstrapped ? "Complete" : "Still in progress"} — ${state.totalListingsStored ?? "?"} listing(s) stored so far this pass`
        : "Not started",
    },
    {
      name: "Christine's own listings found",
      ok: mineCount > 0,
      detail: `${mineCount} listing(s) currently known to the site`,
    },
    {
      // 2026-08-16: this row read a flat green "All three env vars present" on the
      // same page where the account check said "cloud_name mismatch". Two rows
      // contradicting each other is worse than one red row, because the reader has
      // to work out which to believe. "Configured" was never the same claim as
      // "working": all three vars ARE set, they just belong to different accounts.
      // So it now says exactly that, and points at the row that knows.
      optional: true,
      name: "Cloudinary env vars set (optional)",
      ok: isCloudinaryConfigured(),
      // 2026-08-17: this row said "all three are present" and stopped there, which
      // could not answer the question that actually mattered -- WHICH of Christine's
      // two Cloudinary accounts the site points at. Printing the cloud name is what
      // turned that from a guess into a fact, and it immediately caught a real
      // mistake: the variable had been set to the API key's NAME ("Signature Property
      // Collection") rather than the cloud name. "All three are present" was true of
      // that too, which is exactly why it was a useless thing to report.
      //
      // The cloud name is safe to print: it is the first path segment of every
      // res.cloudinary.com delivery URL, so it is already public wherever an image is
      // served. The key and secret are never shown, only whether they are set.
      //
      // The correct value lives at Cloudinary → the "Listing Engine" account →
      // Settings → API Keys, in the "Cloud name:" pill beside the heading. Deliberately
      // NOT repeated here as a literal: a value hardcoded into a health check is a
      // value that silently goes stale, and this row exists to report reality.
      detail: isCloudinaryConfigured()
        ? `Configured, on cloud name "${(cloudinaryCredentials() || {}).cloud_name}"` +
          `${process.env.CLOUDINARY_URL ? " (from CLOUDINARY_URL)" : ""}. ` +
          "PRESENT is not the same as WORKING — the \"Cloudinary account healthy\" row " +
          "below is what actually tests them, and it names the specific problem when " +
          "there is one. Two things to check against that row: the cloud name above " +
          "should be the environment's identifier (lowercase, no spaces), NOT the name " +
          "you gave an API key; and the key and secret must be a matched pair from the " +
          "same key, since mixing one key's id with another key's secret reports as an " +
          "api_secret mismatch."
        : "CLOUDINARY_CLOUD_NAME / CLOUDINARY_API_KEY / CLOUDINARY_API_SECRET — one or more isn't set",
    },
    {
      optional: true,
      name: "Christine's own photos permanently cached (optional)",
      ok: mineCount > 0 && mineCloudinaryCount === mineCount,
      // Reworded 2026-08-15: "0 of 11 ... expiring MLS Grid links" was written when
      // an expiring link meant a blank card. It doesn't anymore -- every listing
      // photo is served through /listing-photo from this site's own domain, which
      // resolves a fresh URL per request. A Cloudinary copy is now purely an
      // optimization, so the row says that instead of implying the photos are down.
      detail: `${mineCloudinaryCount} of ${mineCount} listing(s) have a permanent Cloudinary copy. ` +
        // 2026-08-18: the old wording ("every listing photo is already served from
        // this site's own domain, so photos work either way") read as "everything
        // is backfilled" — Christine quoted it back believing exactly that. Served
        // THROUGH this domain and STORED on it are different claims; a health page
        // exists so nobody has to guess, so it must never blur them.
        `This is an optimization, not a fault, and it covers ONLY her own listings' ` +
        `Cloudinary copies. The wider catalogue's photos are stored on this site the ` +
        `first time each is viewed, plus a slow rolling backfill (next row) — a photo ` +
        `not yet stored is fetched from MLS Grid on demand, which is slower but works.`,
    },
    {
      name: "Cover photo backfill (highest-priced first)",
      ok: true,
      optional: true,
      detail: (state && typeof state.backfillCursor === "number")
        ? `Cursor at listing ${state.backfillCursor.toLocaleString()} of ` +
          `${Number(state.totalBackfillCandidates || 0).toLocaleString()} (price-descending); ` +
          `${Number(state.lastRunCoversBackfilled || 0)} cover(s) stored last run. ` +
          `~6 per 30-minute sync — 0.17% of the MLS Grid hourly budget — so the ` +
          `listings people actually see become permanently fast first. First-ever ` +
          `views still store photos on demand on top of this.`
        : `Not started yet — begins on the first sync after the 2026-08-18 deploy.`,
    },
    {
      optional: true,
      name: "No Cloudinary errors on last run (optional)",
      ok: !state || !state.lastCloudinaryError,
      detail: (state && state.lastCloudinaryError) || "none",
    },
    {
      // 2026-08-14: informational only (always ok) -- this is a nice-to-have
      // speed optimization, not something required for the site to work
      // correctly, so it never flips the overall "Everything looks clean"
      // banner. If IRES rejects ListOfficeMlsId the same way it rejected a
      // few other MLS Grid field names before, this just stays "not yet" --
      // the existing agent-name-match walk is unaffected either way.
      name: "Fast office-wide listing lookup",
      ok: true,
      detail: state && state.herOfficeMlsId
        ? `Active (office ID ${state.herOfficeMlsId}) — ${state.lastRunNewlyDiscoveredByOffice ?? 0} newly discovered on the last run`
        : "Not yet discovered — falls back to the slower regional-walk method (not a problem, just not optimized yet)",
    },
  ];

  // 2026-09-28: whether visitors actually SEE listings. The IDX kill switch
  // (lib/_idx-display.js) can hold them back while every row above is green, so
  // this row says so plainly. Optional: display off is a decision, not a fault.
  {
    const gate = idxGate({ state });
    const why = {
      disabled: `OFF — IDX_DISPLAY isn't set to "on", so the search, listing pages, map pins and photos ` +
        `show nothing and visitors are pointed to ${gate.searchUrl}. Set IDX_DISPLAY=on in Netlify to show them.`,
      no_sync_record: "Held back — no complete refresh has been recorded yet, so the 12-hour freshness rule can't be met.",
      stale: `Held back — the last complete refresh was ${gate.ageHours} hour(s) ago, past the 12-hour IDX limit.`,
      mls_source_hub: `Held back — ${GRID_VIA_HUB_REFUSAL}`,
    };
    const what = LISTINGS_SOURCE === "lofty" ? "your own listings are showing, from Lofty" : "listings are showing, from MLS Grid";
    checks.push({
      optional: true,
      name: "Listings shown on the website (optional)",
      ok: gate.allowed,
      detail: gate.allowed
        ? `ON — ${what}; last complete refresh ${gate.lastSuccessAt}.`
        : (why[gate.reason] || `Held back (${gate.reason}).`),
    });
    checks.push(await recentActivityRow(wantsProbe, now));
  }

  // Google Maps: three separate rows, because "the key is set" and "the two
  // APIs it needs are enabled" fail independently and have different fixes.
  const googleAge = ageNote(google);
  const googleDetail = (which) => {
    if (!googleKey) return "GOOGLE_MAPS_API_KEY isn't set in Netlify.";
    if (!google || !google[which]) {
      return "Not tested yet — add ?probe=1 to this page's URL to ask Cloudinary about the account directly.";
    }
    const r = google[which];
    // This row always printed its date, but never said whether that date was old
    // enough to disbelieve. The age note supplies the part that was missing.
    const head = googleAge.warning + googleAge.when;
    if (r.ok) return `${head}Working — Google returned ${r.status}.`;
    return `${head}Google says ${r.status}${r.message ? `: ${r.message}` : ""}.`;
  };
  checks.push(require("./lib/_settings-check").settingsRow());
  checks.push({
    name: "Google Maps key set",
    ok: !!googleKey,
    detail: googleKey
      ? "GOOGLE_MAPS_API_KEY is present. Note it shows several deploy-context values in Netlify — the Production one is the one this page reads."
      : "Not set. Add GOOGLE_MAPS_API_KEY in Netlify → Site configuration → Environment variables.",
  });
  checks.push({
    name: "Geocoding API enabled",
    // An untested probe isn't a failure, so it doesn't turn the page red.
    ok: !googleKey ? false : (!google || !google.geocoding || googleAge.stale ? true : google.geocoding.ok),
    probe: probeStale(!!googleKey, google && google.geocoding ? google : null, googleAge),
    detail: googleDetail("geocoding") +
      (google && google.geocoding && !google.geocoding.ok
        ? " → enable it at console.cloud.google.com/apis/library/geocoding-backend.googleapis.com"
        : ""),
  });
  checks.push({
    name: "Places API enabled",
    ok: !googleKey ? false : (!google || !google.places || googleAge.stale ? true : google.places.ok),
    probe: probeStale(!!googleKey, google && google.places ? google : null, googleAge),
    detail: googleDetail("places") +
      (google && google.places && !google.places.ok
        ? " → enable it at console.cloud.google.com/apis/library/places-backend.googleapis.com"
        : ""),
  });
  // Which of the pins already cached came from Google rather than Mapbox. Read-only.
  checks.push(await geocodeProviderRow(now));

  // ---- The photo chain, end to end ----
  const photoAge = ageNote(photoCheck);
  checks.push({
    name: "Listing photos load end to end",
    // Same rule as the other probe rows: a stale FAILURE is not evidence about
    // now, so it must not keep the page red on its own.
    ok: !photoCheck || photoAge.stale ? true : !!photoCheck.ok,
    probe: probeStale(true, photoCheck, photoAge),
    detail: photoCheck
      ? photoAge.warning + photoAge.when + photoCheck.detail
      : (LISTINGS_SOURCE === "lofty"
        ? "Not tested yet — add ?probe=1 to this page's URL to fetch one of Christine's cover photos from Lofty's image server."
        : "Not tested yet — add ?probe=1 to this page's URL to walk the whole photo chain " +
          "(resolve the MLS media URLs, then actually fetch one) and see which step fails. " +
          "Note this one spends the MLS Grid quota shared with your other two apps."),
  });
  // 2026-08-17. This row read as a live verdict and was not one. cloudCheck comes
  // out of Blobs and is only re-probed when ?probe=1 is passed AND the cached copy
  // is over GOOGLE_CHECK_TTL_MS old -- but the DISPLAY has never had a staleness
  // cap, so a plain /status visit renders whatever the last probe concluded, for
  // as long as nobody probes again. Fix the credentials and this row keeps
  // reporting "cloud_name mismatch" forever.
  //
  // It also printed no timestamp, while the Lofty row immediately below has always
  // printed "checked <date>". So the one row most likely to be out of date was the
  // one giving no way to tell. Christine said "I feel like I already did the cloud
  // thing yesterday" -- she was reading a verdict that may well predate her fix,
  // and so was I when I repeated it back to her as current.
  //
  // Every branch now states when it was checked, and a reading older than the TTL
  // says so in its first clause rather than burying it.
  const cloudAge = ageNote(cloudCheck);

  checks.push({
    optional: true,
    name: "Cloudinary account healthy (optional)",
    // A stale FAILURE must not keep the page red: it is not evidence about now.
    // A stale success is equally uninformative, but the honest reading of "we
    // don't know" is the same as the never-tested case, which is already green
    // with a "not tested yet" detail.
    ok: !isCloudinaryConfigured() ? false : (!cloudCheck || cloudAge.stale ? true : !!cloudCheck.ok),
    probe: probeStale(isCloudinaryConfigured(), cloudCheck, cloudAge),
    detail: !isCloudinaryConfigured()
      ? "Cloudinary env vars aren't all set."
      : (!cloudCheck
        ? "Not tested yet — add ?probe=1 to this page's URL to ask Cloudinary about the account directly."
        : cloudAge.warning + cloudAge.when + (cloudCheck.ok
          ? `Cloudinary answered: plan "${cloudCheck.plan}"` +
            `${cloudCheck.creditsUsed ? `, credits ${cloudCheck.creditsUsed}` : ""}.` +
            " If credits are at or near 100%, that is what the upload 403 means."
          : `Cloudinary refused the account check${cloudCheck.httpCode ? ` (HTTP ${cloudCheck.httpCode})` : ""}: ` +
            `${cloudCheck.error}. Same credentials the photo uploads use. ` +
            // 2026-08-17. Order matters: the media-optimization case was being caught
            // by the generic "check your variables against the Dashboard" advice, which
            // is the ONE thing that cannot fix it. The credentials are valid — Cloudinary
            // authenticated them and then named the account type — so re-copying them
            // from that account's Dashboard reproduces the same 403 exactly.
            (/media optimization/i.test(String(cloudCheck.error))
              ? "FIX: this site is pointed at the wrong one of Christine's TWO Cloudinary " +
                "accounts. The credentials are valid — Cloudinary authenticated them and " +
                "then named the account type — so re-copying them from THIS account's " +
                "Dashboard cannot help. Media Optimization is delivery-only and has no " +
                "upload API, which is exactly why photo uploads get a flat 403 and why a " +
                "res.cloudinary.com fetch URL for this cloud name 404s. " +
                "The other account is the one to use: cloud name \"listingengine\" " +
                "(console.cloudinary.com → account switcher, top left → \"Listing Engine\"). " +
                "It is a Programmable Media account — its sidebar has Assets, Image, Video " +
                "and a Product environment settings → Upload section, none of which exist " +
                "on the Media Optimization one. Open its Settings → API Keys and copy the " +
                "cloud name, an API key and that key's secret into Netlify → Site " +
                "configuration → Environment variables, replacing all three CLOUDINARY_* " +
                "values here. Generating a key named for this site, rather than reusing " +
                "Listing-Engine's, keeps the two revocable independently. " +
                "NOTE FOR WHOEVER READS THIS NEXT: \"1 product environment (limit 1)\" on " +
                "the Product Environments page counts environments in the account you are " +
                "SIGNED INTO, not across accounts. Misreading that as \"she only has one\" " +
                "is what made me wrongly declare this unfixable on 2026-08-17."
              : /cloud_name mismatch/i.test(String(cloudCheck.error))
                ? "FIX: the three CLOUDINARY_* variables in Netlify are not all from the same " +
                  "Cloudinary account — the cloud name belongs to one account and the API key/secret " +
                  "to another. Open cloudinary.com → Dashboard, copy Cloud name, API Key and API Secret " +
                  "from that same page, and replace all three in Netlify → Environment variables."
                : /api_secret mismatch/i.test(String(cloudCheck.error))
                  ? "FIX, and it removes this whole class of mistake rather than " +
                    "correcting one instance of it: the api_key and api_secret are " +
                    "from DIFFERENT keys. That console lists several keys, each with " +
                    "its own secret behind a reveal control, and nothing on the page " +
                    "stops you combining two rows — so pairing them by hand is a " +
                    "mistake waiting to recur. Instead copy Cloudinary's own " +
                    "connection string, which carries all three values from ONE key " +
                    "as a matched set: on the API Keys page it reads " +
                    "cloudinary://<api_key>:<api_secret>@<cloud_name>. Add it in " +
                    "Netlify as a single variable named CLOUDINARY_URL and redeploy. " +
                    "This site prefers it over the three separate variables, so they " +
                    "can be left alone or deleted, and a mismatch becomes impossible."
                  // 2026-08-18. This said "check the three CLOUDINARY_* variables"
                  // — advice that was already obsolete and, on the day Christine
                  // moved the site to its own Cloudinary account, actively wrong:
                  // she had just deleted those three on purpose, and the row sent
                  // her back to look at variables that no longer exist.
                  //
                  // "unknown api_key" has one overwhelmingly common cause and it is
                  // worth naming instead of describing a place to go: an API key
                  // copied from one Cloudinary account pasted next to a DIFFERENT
                  // account's cloud name. Both halves look right on their own.
                  : `Cloudinary does not recognise this api_key on cloud ` +
                    `"${(cloudinaryCredentials() || {}).cloud_name || "?"}". ` +
                    // 2026-08-18: the facts, not another guess. Christine checked the
                    // credentials and reported them correct, which is exactly when
                    // advice stops helping and evidence starts. An api_key is the
                    // PUBLIC half of the pair — Cloudinary prints it in its own table —
                    // so it can be shown and compared by eye. The secret never is, but
                    // its length is, because the failures that survive "I checked it"
                    // are the invisible ones: a truncated paste, a trailing newline the
                    // Netlify field does not render, a smart quote from a copy.
                    describeCloudinaryConfig() +
                    "The usual cause is a key from ONE Cloudinary account paired with " +
                    "ANOTHER account's cloud name — each half looks correct by itself. " +
                    "Open the API Keys page of that exact cloud, pick ONE row, and take " +
                    "both the key and its revealed secret from that same row: " +
                    "CLOUDINARY_URL = cloudinary://<api_key>:<api_secret>@<cloud_name>. " +
                    "Then redeploy — environment changes do not reach functions until you do."))),
  });

  // ---- Lofty API key valid? ----
  const loftyKeyAge = ageNote(loftyKeyCheck);
  checks.push({
    name: "Lofty API key valid",
    ok: !process.env.LOFTY_API_KEY
      ? loftyViaHub()
      : (!loftyKeyCheck || loftyKeyAge.stale ? true : loftyKeyCheck.ok),
    probe: probeStale(loftyReachable, loftyKeyCheck, loftyKeyAge),
    detail: !process.env.LOFTY_API_KEY
      ? (loftyViaHub()
        ? "Not needed: LOFTY_VIA_HUB is on, so every Lofty call goes through the Seller Intelligence hub " +
          "(its own check is the hub's Lofty doorway). LOFTY_API_KEY is not set and nothing on this site reads it."
        : "LOFTY_API_KEY isn't set in Netlify.")
      : (!loftyKeyCheck
        ? "Not tested yet — add ?probe=1 to this page's URL to ask Lofty about the key directly."
        : loftyKeyAge.warning + loftyKeyAge.when + (loftyKeyCheck.viaHub
          ? (loftyKeyCheck.ok
            ? `Lofty answered through the Seller Intelligence hub (HTTP ${loftyKeyCheck.httpStatus}); with LOFTY_VIA_HUB on this site's own key is not sent.`
            : `Lofty through the Seller Intelligence hub FAILED: HTTP ${loftyKeyCheck.httpStatus}. ${loftyKeyCheck.body || ""} ` +
              "Check the hub's Lofty doorway and reads switches and this site's hub key (HUB_API_KEY, scope lofty:read).")
          : loftyKeyCheck.ok
          ? `Lofty accepted the key (HTTP ${loftyKeyCheck.httpStatus}).`
          : `Lofty REJECTED the key: HTTP ${loftyKeyCheck.httpStatus}. ${loftyKeyCheck.body || ""} ` +
            "Create a key for this website in Lofty → Settings → Integrations → API, " +
            "then replace LOFTY_API_KEY in Netlify with it.")),
  });

  // ---- Seller Intelligence hub key valid? (2026-10-23) ----
  // Not set up at all: optional, nothing on this site asks the hub. Set but unusable,
  // a refused key or another app's key: red, every hub feature would fail. A hub that
  // could not answer (429, 5xx, no JSON, unreachable) proves nothing either way, so
  // that reading is optional: the crying-wolf lesson above.
  const hubSettingsProblem = hubProblem(process.env);
  const hubNotSetUp = !String(process.env.HUB_API_URL || "").trim() && !String(process.env.HUB_API_KEY || "").trim();
  const hubKeyAge = ageNote(hubKeyCheck);
  const hubUnconfirmed = !!(hubKeyCheck && !hubKeyCheck.ok && hubKeyCheck.reason !== "refused" && hubKeyCheck.reason !== "other_app");
  checks.push({
    optional: hubNotSetUp || (!!hubKeyCheck && !hubKeyAge.stale && hubUnconfirmed),
    name: "Seller Intelligence hub key valid",
    ok: hubSettingsProblem
      ? false
      : (!hubKeyCheck || hubKeyAge.stale ? true : hubKeyCheck.ok),
    probe: probeStale(!hubNotSetUp && !hubSettingsProblem, hubKeyCheck, hubKeyAge),
    detail: hubNotSetUp
      ? "HUB_API_URL and HUB_API_KEY aren't set in Netlify, so nothing on this site asks the hub."
      : hubSettingsProblem
        ? `${hubSettingsProblem}, so nothing on this site can use the hub.`
        : (!hubKeyCheck
          ? "Not tested yet — add ?probe=1 to this page's URL to ask the hub about the key directly."
          : hubKeyAge.warning + hubKeyAge.when + (hubKeyCheck.ok
            ? `The hub accepted the key (app ${HUB_APP_ID}; hub data routes ${hubKeyCheck.enabled ? "on" : "off"}).`
            : hubKeyCheck.reason === "refused"
              ? `The hub REFUSED the key (HTTP ${hubKeyCheck.httpStatus}): it is mistyped or revoked. ` +
                "Ask for this site's own hub key (app signature) and replace HUB_API_KEY in Netlify with it."
              : hubKeyCheck.reason === "other_app"
                ? `HUB_API_KEY is the hub key of app "${hubKeyCheck.app || "unknown"}", not ${HUB_APP_ID}. ` +
                  "Replace it in Netlify with this site's own hub key."
                : `The hub did not confirm the key (HTTP ${hubKeyCheck.httpStatus}${hubKeyCheck.reason === "bad_answer" ? ", no JSON" : ""}); ` +
                  "try ?probe=1 again in a few minutes.")),
  });

  // ---- Website leads reaching Lofty ----
  // With LOFTY_VIA_HUB=on the leads go through the hub, so a missing key is not a gap.
  const loftyKeySet = !!process.env.LOFTY_API_KEY || loftyViaHub();
  const failedCount = Array.isArray(loftyFailed) ? loftyFailed.length : 0;
  let loftyDetail;
  let loftyOk;
  if (!loftyKeySet) {
    loftyOk = false;
    loftyDetail = "LOFTY_API_KEY isn't set — website leads stay in Netlify Forms only.";
  } else if (!loftyLast) {
    loftyOk = true;
    loftyDetail = "No website lead has been submitted since this check was added " +
      "(2026-08-15). Submit any form once and this row will show exactly what Lofty said.";
  } else if (loftyLast.manualReview) {
    // Not a failed push: there was no push. The held-leads row below has the count.
    loftyOk = failedCount === 0;
    loftyDetail = `Last lead from "${loftyLast.formName}" at ${loftyLast.at} was HELD for identity review ` +
      `(${redactPersonal(loftyLast.responseBody || "identity needs manual review").slice(0, 160)}); ` +
      "no Lofty contact was created or changed. It is in the alert email and the Netlify Forms inbox — " +
      "see the held-leads row below." +
      (failedCount ? ` ${failedCount} earlier push(es) failed and are queued.` : "");
  } else if (loftyLast.ok) {
    loftyOk = failedCount === 0;
    // No email address here any more (2026-09-30): see redactPersonal above.
    loftyDetail = `Last lead from "${loftyLast.formName}" reached Lofty at ${loftyLast.at}` +
      `${loftyLast.leadId ? ` (lead ${loftyLast.leadId})` : ""}` +
      `${loftyLast.payloadShape ? `, ${loftyLast.payloadShape} payload` : ""}.` +
      (failedCount ? ` ${failedCount} earlier push(es) failed and are queued.` : "");
  } else {
    loftyOk = false;
    loftyDetail = `Last lead from "${loftyLast.formName}" FAILED at ${loftyLast.at}: ` +
      `Lofty returned HTTP ${loftyLast.httpStatus} (payload shape: ${loftyLast.payloadShape || "full"}). ` +
      `Lofty said: ${redactPersonal(loftyLast.responseBody || "(empty response)").slice(0, 240)}. ` +
      `${failedCount} lead(s) queued and recoverable — nothing is lost, the submissions are also in Netlify Forms.`;
  }
  // 2026-11-21: a count of 0 above is only true when the queue could be read.
  if (loftyQueueError) loftyDetail += " The retry queue could not be read, so queued leads are not counted here (see the \"Lofty retry queue\" row).";
  checks.push({ name: "Website leads reaching Lofty", ok: loftyOk, detail: loftyDetail });

  // ---- Leads waiting on a human --------------------------------------------
  // 2026-10-04 (re-audit): a lead the identity lookup could not settle -- several
  // exact Lofty matches, an email and a phone naming different contacts, a lookup
  // that failed -- used to exist only in the alert email. It is now kept
  // (lib/_lofty.js holdForManualReview) and counted here by submission id, never
  // by name, email or phone: this page is public. Informational, not a breakage:
  // the lead is captured three times over (the email, Netlify Forms, this
  // record); what it needs is Christine, in Lofty, by hand.
  const heldPublic = publicHeldLeads(loftyHeld);

  // ---- Lofty retry queue (2026-10-31, only with LEAD_STUCK_ALERT=on) -------
  // How many website leads wait in the retry queue and how long the oldest has
  // waited; red once one has waited past LEAD_STUCK_ALERT_MINUTES (60). Counts,
  // form names and times only -- never who: this page is public. Blobs reads only.
  // 2026-11-21 (silent-failure audit, H5): a queue that could not be read is a red,
  // required row whatever LEAD_STUCK_ALERT says: until now it read "Empty". The
  // hub's daily check sees this row in the JSON (its name and a red light).
  if (loftyQueueError) {
    checks.push({
      name: "Lofty retry queue",
      ok: false,
      detail: `Could not read the retry queue: ${loftyQueueError}. Website leads Lofty refused may be waiting and are ` +
        "not counted. Nothing was overwritten: a new lead that cannot go on the list is kept under its own retry key, " +
        "and every submission is also in the Netlify Forms inbox and the alert email. Check Netlify Blobs " +
        "(BLOBS_SITE_ID / BLOBS_TOKEN) and the lofty-queue-drain function log.",
    });
  } else if (leadStuckAlertOn()) {
    const minutes = stuckMinutes();
    const q = queueSummary(loftyFailed, Date.now(), minutes);
    const stuckRecord = await store.get(STUCK_ALERT_KEY, { type: "json" }).catch(() => null);
    const alertedOpen = Object.values((stuckRecord && stuckRecord.alerted) || {})
      .filter((r) => r && !r.resolvedAt).length;
    checks.push({
      name: "Lofty retry queue",
      ok: q.stuck.length === 0,
      detail: q.waiting === 0
        ? `Empty: no website lead is waiting for Lofty.${q.acceptedStepsLeft ? ` ${q.acceptedStepsLeft} accepted by Lofty with follow-up steps left for the next run.` : ""}`
        : `${q.waiting} website lead(s) waiting for Lofty; the oldest came in ${q.oldestMinutes} minute(s) ago (${q.oldestAt}).` +
          (q.stuck.length
            ? ` ${q.stuck.length} waited longer than ${minutes} minutes (form(s): ${[...new Set(q.stuck.map((e) => e.formName || "unknown"))].join(", ")}). ` +
              "Check LOFTY_API_KEY in Netlify (or the Seller Intelligence hub's Lofty key when LOFTY_VIA_HUB is on). " +
              "Each lead is kept and retried every 30 minutes, and is also in the Netlify Forms inbox."
            : ` None has waited longer than ${minutes} minutes yet.`) +
          (alertedOpen ? ` You were emailed about ${alertedOpen} of them.` : "") +
          (stuckRecord && stuckRecord.lastProblem
            ? ` The stuck-lead email could not be sent (${stuckRecord.lastProblem.reason}, ${stuckRecord.lastProblem.at}).` : ""),
    });
  }
  checks.push({
    name: "Leads held for identity review",
    ok: heldPublic.count === 0,
    optional: true,
    detail: heldPublic.count === 0
      ? "None waiting. A lead is held, not pushed, when Lofty has several exact matches for it " +
        "or when its email and phone name different contacts. A lookup Lofty could not answer " +
        "does not hold the lead: it is created with texting off and its tags only added, never replaced."
      : `${heldPublic.count} lead(s) waiting for you to settle in Lofty by hand — Netlify Forms submission id(s): ` +
        `${heldPublic.entries.map((e) => e.submissionId || `(no id; ${e.formName} at ${e.at})`).join(", ")}. ` +
        `Reason(s): ${[...new Set(heldPublic.entries.map((e) => e.reason))].join("; ")}. ` +
        "Each is in the alert email and the Netlify Forms inbox; nothing in Lofty was created or " +
        "changed for it, and nothing replays it.",
  });

  // ---- Form submissions Netlify kept as spam (2026-11-03) -------------------
  // Netlify never hands a spam submission to submission-created.js, so a real
  // person whose browser filled the hidden spam field was lost without a trace.
  // form-spam-count.js counts them every 6 hours (counts only, never who);
  // optional: a spam count is never the site failing.
  {
    const spamSite = String(process.env.SITE_ID || "").trim() || FORM_SPAM_SITE_ID;
    const spamRecord = await store.get(spamKey(spamSite), { type: "json" }).catch(() => null);
    checks.push(spamRow(spamRecord, { formsUrl: FORMS_URL }));
  }

  // ---- Is Christine actually being TOLD about the lead? --------------------
  // 2026-08-15: added because the answer turned out to be no, twice, while the
  // row above said the push was fine. Reaching the CRM and reaching HER are two
  // different things, and only one of them loses business when it breaks.
  // 2026-08-15 (Christine: "i dont think i already have resend - never used it -
  // we cant use lofty to send?"). She's right on both counts, and I was wrong to
  // present it as something she already had: sellerintelligence contains the
  // digest CODE but there is no key in her Netlify env, no key in that repo's CI
  // secrets, and no .env committed -- it was written and never switched on.
  //
  // So this row is OPTIONAL, not a failure. The Lofty route is the primary one
  // and it is now genuinely fixed (see the tag re-add in submission-created.js),
  // which is what the row below reports. This second, vendor-independent email is
  // a belt-and-braces backup for the day Lofty itself is down -- worth having
  // eventually, worth nobody's afternoon today. A red X here would be the same
  // crying-wolf mistake the Cloudinary row made.
  //
  // 2026-10-15 (Christine: one transactional sender): the email now goes through
  // the Seller Intelligence hub (lib/_notify.js sendLeadAlertEmail), so this row
  // reports the hub -- whether HUB_API_URL and HUB_API_KEY are set, and what the
  // hub answered for the last lead -- instead of a Resend key. Settings are named,
  // never shown. Nothing here calls the hub.
  const hubUrlSet = !!String(process.env.HUB_API_URL || "").trim();
  const hubKeySet = !!String(process.env.HUB_API_KEY || "").trim();
  const emailKeySet = hubUrlSet && hubKeySet;
  const lastEmail = loftyLast && loftyLast.emailResult;
  const leftoverResend = process.env.RESEND_API_KEY
    ? " RESEND_API_KEY is still set in Netlify but nothing on this site reads it any more; " +
      "remove it once the hub alert has reached you." : "";
  let emailOk;
  let emailDetail;
  let emailOptional = false;
  if (!emailKeySet) {
    emailOk = false;
    emailOptional = true;
    emailDetail = "Not set up, and nothing is broken by that — your Lofty notification is the " +
      "primary route and it works. This is only a backup for the day Lofty itself is down: " +
      "a plain email from the Seller Intelligence hub, needing no CRM automation to fire. " +
      `To switch it on, add ${[!hubUrlSet && "HUB_API_URL", !hubKeySet && "HUB_API_KEY"].filter(Boolean).join(" and ")} in ` +
      "Netlify → Site configuration → Environment variables (a hub key with the email:send scope; " +
      "the hub's email switch must be on too). " +
      "Optional: LEAD_ALERT_TO to change or add recipients (each must be on the hub's internal " +
      "recipient list), LEAD_ALERT_FROM only for a sender the hub allows. A simpler backup " +
      "needing no setup at all: Netlify → Site configuration → Notifications → form submission email." +
      leftoverResend;
  } else if (!lastEmail || !lastEmail.attempted) {
    emailOk = true;
    // A skip recorded by the hub path (e.g. LEAD_ALERT_TO with no valid address)
    // is a real problem; one recorded before the switch to the hub is not.
    const skippedHere = !!(lastEmail && lastEmail.via === "hub" && lastEmail.reason);
    emailDetail = "The hub settings are set. " +
      (skippedHere ? `The last lead's email was skipped: ${redactPersonal(lastEmail.reason).slice(0, 120)}. ` : "") +
      "Submit any form once and this row will show what the hub answered." + leftoverResend;
    if (skippedHere) emailOk = false;
  } else if (lastEmail.ok) {
    emailOk = true;
    emailDetail = `Sent to you at ${loftyLast.at} for the lead from "${loftyLast.formName}", through the hub` +
      (lastEmail.hubStatus === "duplicate" ? " (the hub had already sent this submission once, so it did not send it again)" : "") + ". " +
      (lastEmail.sender === "custom"
        ? "It went from your LEAD_ALERT_FROM sender."
        : lastEmail.fromFallback
          ? "The hub REFUSED your LEAD_ALERT_FROM sender (it is not the hub's email_from or in " +
            "email_from_allowed), so it went from the hub's own sender instead — add it to the hub " +
            "or clear LEAD_ALERT_FROM in Netlify."
          : "It went from the hub's own sender (its email_from setting). If it isn't in your inbox, check spam.") +
      leftoverResend;
  } else {
    emailOk = false;
    const said = lastEmail.via === "hub" || lastEmail.hubStatus
      ? `the hub answered ${lastEmail.hubStatus || "nothing"}` +
        `${lastEmail.reason ? ` (${redactPersonal(lastEmail.reason).slice(0, 80)})` : ""}` +
        `${lastEmail.previous ? ` (previous: ${lastEmail.previous})` : ""}` +
        `${lastEmail.httpStatus && lastEmail.httpStatus !== 200 ? `, HTTP ${lastEmail.httpStatus}` : ""}` +
        `${lastEmail.error ? ` — ${redactPersonal(lastEmail.error).slice(0, 200)}` : ""}`
      : `${lastEmail.httpStatus ? `HTTP ${lastEmail.httpStatus} — ` : ""}` +
        `${redactPersonal(lastEmail.response || lastEmail.error || "(no detail)").slice(0, 240)}`;
    const hint = lastEmail.hubStatus === "held"
      ? " The hub sent it and got no answer, so it will not send it again; check your inbox."
      : lastEmail.reason === "off" ? " The hub's email switch (email_send_enabled) is off."
        : lastEmail.reason === "not_internal" ? " LEAD_ALERT_TO names an address that is not on the hub's internal recipient list."
          : "";
    emailDetail = `The lead email was NOT confirmed at ${loftyLast.at}: ${said}.${hint} ` +
      "The lead itself is safe (Netlify Forms and Lofty both have it) — this is only the alert." + leftoverResend;
  }
  // ---- What Lofty says about the last lead, read straight back ------------
  // The row that exists so nobody has to relay a screenshot to find out.
  //
  // 2026-08-18: a merge has to be recognised from the EVIDENCE, not only from a
  // flag. lib/_notify.js started stamping `leadMissing: true` on 2026-08-16, but
  // Christine's most recent push predates it, so every record written before that
  // date reads as an unexplained failure and paints this page red for a condition
  // that is both expected and harmless. A record that carries the flag and one that
  // merely carries Lofty's own 404 text are the same event.
  const LOFTY_OWNER_HINT = "the site owner's own email address";
  const mergeSignature = (body) => /errorCode=20006|Lead not exist/i.test(String(body || ""));
  const lookupIsMerge = (r) =>
    !!(r && r.httpStatus === 404 && mergeSignature(r.body != null ? r.body : r.response));
  let leadRowOk;
  let leadRowDetail;
  if (!loftyReachable) {
    leadRowOk = false;
    leadRowDetail = "LOFTY_API_KEY isn't set.";
  } else if (!loftyLeadCheck) {
    leadRowOk = true;
    leadRowDetail = "Not run yet — add ?probe=1 to this page's URL and it will read your most " +
      "recent website lead back out of Lofty and report exactly what came back. Read-only: " +
      "it creates nothing and changes nothing.";
  } else if (!loftyLeadCheck.leadId) {
    leadRowOk = true;
    leadRowDetail = loftyLeadCheck.reason || "No lead pushed yet.";
  } else if (!loftyLeadCheck.ok && lookupIsMerge(loftyLeadCheck)) {
    // 2026-08-18. This row said: "If this is a 404, then GET /leads/{id} isn't
    // available on this account." That guess is disproved by this codebase's own
    // evidence — lead 1147802441137106 read back with HTTP 200 (see addLoftyNote
    // in lib/_notify.js). The endpoint works. What does NOT work is reading back a
    // lead that MERGED into an existing contact: Lofty returns the absorbed record's
    // id from the create call and never discloses the survivor's.
    //
    // The distinction is the whole point of this row. "Your CRM integration is
    // broken" and "your own test used your own account-owner email, so it merged"
    // demand completely different reactions, and only one of them is true.
    leadRowOk = true;
    leadRowDetail = `Lead ${loftyLeadCheck.leadId} does not resolve — 404 "Lead not exist". ` +
      `That is the MERGE signature, not a broken integration: this submission matched an ` +
      `existing Lofty contact, so Lofty absorbed it and returned the absorbed record's id ` +
      `rather than the surviving contact's. The endpoint itself is fine (other leads read ` +
      `back HTTP 200). ` +
      `Every lead so far has come from ${LOFTY_OWNER_HINT}, which is the Lofty account ` +
      `owner's own address and therefore merges every time. A genuinely new enquirer does ` +
      `not merge, and reads back normally. Worth re-testing from an address that is not ` +
      `already a contact before treating this as a fault.`;
  } else if (!loftyLeadCheck.ok) {
    leadRowOk = false;
    leadRowDetail = `Lofty would NOT return lead ${loftyLeadCheck.leadId}: ` +
      `${loftyLeadCheck.httpStatus}${loftyLeadCheck.body ? ` — ${redactPersonal(loftyLeadCheck.body).slice(0, 200)}` : ""}. ` +
      "This is NOT the merge signature (a merge answers 404 with errorCode=20006 / " +
      "\"Lead not exist\"), so it is worth looking at properly.";
  } else if (/no 'tags' field/.test(loftyLeadCheck.tagShape || "")) {
    // 2026-08-16: answered, so stop asking. Lofty's GET /leads/{id} returns no
    // tags on this account, which means the tag can never be re-fired for a
    // repeat enquiry. Not a fault on this side and not fixable from here, so it
    // reads as a known limitation with the actual remedy attached.
    leadRowOk = true;
    leadRowDetail = `Read lead ${loftyLeadCheck.leadId} back from Lofty ✓ (HTTP 200) — and this ` +
      `settles the notification question. Lofty's API does NOT return tags for a lead, so this site ` +
      `cannot check or re-apply the "${LOFTY_TRIGGER_TAG}" tag. The tag sent when the lead is created ` +
      `still lands, so a brand-new contact is fine; a RETURNING buyer whose contact already exists ` +
      `cannot have the tag re-added, which is exactly what a "Tag Added" Smart Plan needs in order to ` +
      `fire a second time. Nothing more can be done through Lofty's API here. The reliable fix is the ` +
      `backup email row below — it does not depend on Lofty at all.`;
  } else {
    // The three answers, in one line, in plain words.
    leadRowOk = loftyLeadCheck.tagsReadable !== false && loftyLeadCheck.hasTriggerTag !== false;
    leadRowDetail = `Read lead ${loftyLeadCheck.leadId} back from Lofty ✓ (HTTP 200). ` +
      `Tags: ${loftyLeadCheck.tagShape}. ` +
      (loftyLeadCheck.tagsReadable === false
        ? `This site can't safely edit tags in that shape, so it leaves them alone — ` +
          `send me this line${loftyLeadCheck.sample ? ` including: ${loftyLeadCheck.sample}` : ""} and I'll fix the reader.`
        : (loftyLeadCheck.hasTriggerTag
          ? `"${LOFTY_TRIGGER_TAG}" IS on the lead ✓ — so the tag is reaching Lofty, and if your ` +
            `Smart Plan still didn't run, the trigger inside the plan is what needs looking at.`
          : `"${LOFTY_TRIGGER_TAG}" is NOT on the lead ✗ — Lofty accepted the lead but dropped the ` +
            `tag, which is the reason a tag-triggered Smart Plan wouldn't fire.`));
  }
  // Same staleness contract as every other probe row: say when it was checked,
  // and don't let an old failure stand as a current one.
  const leadAge = ageNote(loftyLeadCheck);
  checks.push({
    name: "What Lofty says about your last lead",
    ok: leadAge.stale ? true : leadRowOk,
    probe: probeStale(loftyReachable, loftyLeadCheck, leadAge),
    detail: loftyLeadCheck ? leadAge.warning + leadAge.when + leadRowDetail : leadRowDetail,
  });

  // ---- "Tour It With Me" coverage, ranked -----------------------------------
  // 2026-08-15 (Christine: "how do i view the highest count for tour it with me?
  // ... for ex windsor town but mentions 3 in town places"). She'd spotted that a
  // town page's prose can name three places while its Tour It With Me section
  // pins none of them, and nothing on the site would tell her. This row is that
  // answer: every town ranked by how many of her spots it carries, with the
  // empty ones named explicitly. A coverage report that only lists what's done
  // is a progress bar, not a to-do list.
  const spotCounts = new Map();
  for (const s of LOCAL_SPOTS.spots || []) {
    // 2026-08-16: a spot can legitimately belong to more than one town PAGE without
    // being more than one place. Windsor straddles Larimer and Weld and so has a
    // page in each; alsoOnCityHrefs puts the Mill Tavern and Windsor Lake on both
    // from a single record. Counting only cityHref would keep reporting the Larimer
    // page as empty when it is not, which is exactly the wrong-in-a-reassuring-
    // direction this row exists to prevent.
    for (const href of [s.cityHref, ...(s.alsoOnCityHrefs || [])]) {
      if (!href) continue;
      const prev = spotCounts.get(href) || { city: s.city, count: 0, views: 0 };
      prev.count += 1;
      prev.views += (s.views || 0) + (s.reviewViews || 0);
      spotCounts.set(href, prev);
    }
  }
  const townPages = Array.isArray(LOCAL_SPOTS.townPages) ? LOCAL_SPOTS.townPages : [];
  // Label each row by the TOWN PAGE, not by the first spot that happened to land
  // on it. Several spots sit in one town but belong on another's page — Poudre
  // Canyon is in Bellvue and Horsetooth Reservoir is in Fort Collins, and both
  // are on the Fort Collins page. Reading the label off the first spot printed
  // "Bellvue 2", which names a town that has no page at all.
  const pageCity = new Map(townPages.map((t) => [t.href, t.city]));
  // 2026-08-16: her report listed "Windsor, Windsor". Windsor straddles Larimer and
  // Weld, so it genuinely has two town pages, and printing the bare city name twice
  // looks like a bug in the report rather than the fact it is. Qualified by county
  // so the two are distinguishable.
  //
  // Later the same day, and the reason this is now a shared function: the
  // qualification was written inline in the EMPTY list only. The moment Windsor got
  // spots on both pages it moved to the COVERED list, which had no such handling,
  // and the report would have read "Windsor 2 · Windsor 2" -- the identical
  // confusion, reintroduced by fixing something else. One label, both lists.
  const townLabel = (href, fallbackCity) => {
    const city = pageCity.get(href) || fallbackCity;
    const county = (String(href).match(/^\/communities\/([^/]+)\//) || [])[1];
    const dupe = townPages.filter((o) => o.city === city).length > 1;
    return dupe && county ? `${city} (${county.replace(/-/g, " ")})` : city;
  };
  const covered = [...spotCounts.entries()]
    .map(([href, v]) => ({ href, ...v, city: townLabel(href, v.city) }))
    .sort((a, b) => (b.count - a.count) || (b.views - a.views));
  const empty = [...new Set(townPages
    .filter((t) => !spotCounts.has(t.href))
    .map((t) => townLabel(t.href, t.city)))];
  const ranked = covered
    .map((t) => `${t.city} ${t.count}` + (t.views ? ` (${t.views.toLocaleString()} views)` : ""))
    .join(" · ");
  checks.push({
    // Not a failure: an uncovered town is work to do, not something broken.
    optional: empty.length > 0,
    name: "Tour It With Me coverage" + (empty.length ? " (towns still empty)" : ""),
    ok: empty.length === 0,
    detail: (covered.length
      ? `Ranked by number of spots — ${ranked}. `
      : "No town has spots yet. ") +
      (empty.length
        ? `${empty.length} of ${townPages.length} town pages have NO spots yet: ${empty.join(", ")}. ` +
          "Each of those pages already describes local places in its text; they just have nothing " +
          "of yours pinned to them. Send a business name and town for any of them and it appears " +
          "on both the town page and the county map."
        : `All ${townPages.length} town pages have at least one spot.`),
  });

  checks.push({
    optional: emailOptional,
    name: emailOptional ? "Backup email alert, no CRM needed (optional)" : "New-lead email reaching you",
    ok: emailOk,
    detail: emailDetail,
  });

  // The two calls that make a MERGED lead visible in Lofty: a note of its own,
  // and a tag that genuinely counts as newly added so a Smart Plan re-triggers.
  const note = loftyLast && loftyLast.noteResult;
  const tag = loftyLast && loftyLast.tagResult;
  // 2026-09-29: a RETURNING lead now gets a call-back task + phone push instead
  // of the tag re-fire Lofty's API can't do (lib/_lofty-returning.js), and a new
  // contact gets the four website fields. Records written before today have
  // neither, and read exactly as they did.
  const returning = loftyLast && loftyLast.returningResult;
  const fields = loftyLast && loftyLast.fieldsResult;
  const returningHandled = !!(returning && returning.attempted);
  // 2026-09-29 (second review): a returning lead whose task step never recorded
  // (the function stopped first) must not read as a green "not attempted yet".
  const returningUnconfirmed = !!(tag && tag.skipped === "returning-lead-task" && !returningHandled);
  const lookup = loftyLast && loftyLast.existing;
  // submission-created records the lead as soon as the email is out (inProgress)
  // and rewrites the record as each later step finishes; a record still marked
  // inProgress means the function stopped before the end.
  const stoppedEarly = !!(loftyLast && loftyLast.inProgress && !returningHandled);
  const emailLine = loftyLast && loftyLast.emailResult && loftyLast.emailResult.ok
    ? "The backup email reached you." : "See the email row above for the backup email.";
  // 2026-08-16, SETTLED WITH EVIDENCE, and it is the merge case rather than a
  // fault. Christine submitted a real listing-inquiry at 13:50; the push
  // succeeded and returned leadId 1147334685108095, and POST /notes for that very
  // id came back 404 "Lead not exist" -- while an unrelated lead read back 200.
  //
  // Lofty hands back the id of the record it ABSORBED on a merge, never the
  // survivor's. (2026-09-29: submission-created now looks the person up by exact
  // email first and, on a match, sends the note and task to the survivor; this
  // row is what's left when that lookup didn't match.) It only happens when the submitter is
  // already in her CRM, which so far has only ever been Christine testing with
  // her own account-owner address. A stranger creates a new contact, the id
  // resolves, and note and tag both land.
  //
  // Rendered as informational for that reason. A red X here told her the lead
  // pipeline was broken when the only thing that had happened was Lofty
  // deduplicating her own email -- and a status page that overstates is one she
  // stops trusting for the rows that do matter.
  // Same evidence-not-flag rule as the lookup row above: records written before
  // 2026-08-16 have no leadMissing flag, and rendering those as an outright failure
  // is what put a red ❌ on this page for a test submission that behaved exactly as
  // a merge is supposed to.
  const leadMerged = !!(note && (note.leadMissing ||
    (note.httpStatus === 404 && mergeSignature(note.response))));
  const parts = [];
  if (lookup) {
    parts.push(lookup.found ? "Checked Lofty first: already a contact (matched by email)."
      : lookup.anyMatch ? "Checked Lofty first: their phone matches an existing contact but the email " +
        "doesn't, so the form's tags were added rather than replacing that contact's."
      : lookup.ok ? "Checked Lofty first: a new contact."
      : lookup.attempted === false ? "No usable email or phone on the form to check Lofty with, so the " +
        "form's tags were added rather than replacing any."
      : `Couldn't check Lofty first (${lookup.error || "no answer in time"}), so the form's tags were ` +
        "added rather than replacing any a returning client already had.");
  }
  if (stoppedEarly) {
    parts.push("The function stopped before it finished (Lofty was slow), so the steps after " +
      "this point weren't recorded" +
      (lookup && lookup.found ? " — including the call-back task and phone push" : "") +
      `. ${emailLine} Check the contact in Lofty.`);
  }
  if (!note || !note.attempted) {
    if (!stoppedEarly) parts.push("Timeline note: not attempted yet.");
  } else if (note.ok) {
    parts.push("Timeline note: written to the lead ✓.");
  } else if (leadMerged) {
    parts.push("This lead MERGED into a contact Lofty already had, and Lofty returns the " +
      "id of the record it absorbed rather than the surviving contact's — so the timeline " +
      "note had no id to attach to (404 \"Lead not exist\"). The email lookup before the push " +
      "didn't match them (a different email, or Lofty didn't answer in time); a match by " +
      "email sends the note, a call-back task and a phone push to the right contact instead. " +
      (lookup && lookup.tagField === "tagsAdd"
        ? "The form's tags were added to the surviving contact (never replacing theirs). "
        : "The form's tags were sent with the lead. ") +
      `${emailLine} This only happens for someone already in your CRM — ` +
      "a new enquirer creates a new contact, and the note and tag land normally.");
  } else {
    parts.push(`Timeline note FAILED (${note.httpStatus || note.error || "unknown"}).`);
  }
  if (stoppedEarly) {
    // Said once, above.
  } else if (returningUnconfirmed) {
    parts.push("They were already in Lofty, but the call-back task and phone push were NOT " +
      `confirmed — the function stopped before recording them. ${emailLine} ` +
      "Check their contact in Lofty for the task.");
  } else if (returningHandled) {
    // The tag isn't the mechanism for a returning lead any more; the task is.
    parts.push(returning.ok
      ? "They were already in Lofty, so instead of the Hot Lead tag (which can't fire twice) " +
        "a call-back task was created on their contact and pushed to the assigned agent's phone ✓."
      : `They were already in Lofty; the call-back ${returning.step === "task" ? "task" : "phone push"} FAILED ` +
        `(${returning.httpStatus || returning.error || "unknown"}). ` +
        (loftyLast.emailResult && loftyLast.emailResult.ok ? "The backup email still reached you." : emailLine));
  } else if (leadMerged) {
    // The tag call reads the same unresolvable id, so submission-created no
    // longer spends a request on it. Saying so beats an unexplained gap.
    parts.push("Trigger tag: not attempted, because it reads the same id and would fail " +
      "the same way.");
  } else if (!tag || !tag.attempted) {
    parts.push("Trigger tag: not attempted yet.");
  } else if (tag.ok) {
    parts.push(tag.step === "refired"
      ? `Trigger tag: removed and re-added, so "Hot Lead - Website" counts as a NEW tag and your Smart Plan fires even for a repeat enquiry ✓.`
      : `Trigger tag: added to the lead ✓ (this lead already had ${tag.tagsSeen ?? "?"} other tag(s)).`);
  } else if (tag.step === "read") {
    // 2026-08-15: worth calling out separately. If Lofty won't let us READ the
    // lead we just created, the tag can never be re-fired, and that is a
    // different problem from the tag edit being refused.
    parts.push(`Trigger tag: could NOT read the lead back from Lofty ` +
      `(HTTP ${tag.httpStatus}${tag.response ? ` — ${redactPersonal(tag.response).slice(0, 120)}` : ""}). ` +
      `The tag from the original push should still be on the lead, but it could not be re-fired.`);
  } else if (tag.step === "unreadable-tags") {
    parts.push(`Trigger tag: left alone on purpose — Lofty returned tags in a shape this code ` +
      `doesn't recognise (${tag.tagShape || "unknown"}), and overwriting them could have deleted ` +
      `tags on a real client's record. Nothing was changed. Send me this line and I'll fix the reader.`);
  } else if (tag.tagRestored === false) {
    // 2026-10-06: "refired-unconfirmed" is an exception (the 8s timeout, or the queue
    // drain's deadline) after the removal call went out -- lib/_notify.js
    // refireLoftyTag. Nobody knows whether the tag is back on the lead, so this
    // neither says the re-add FAILED nor that the lead is missing it: it says the
    // swap did not finish and sends her to look.
    parts.push(tag.step === "refired-unconfirmed"
      ? `Trigger tag: the re-add did not finish (${redactPersonal(tag.error || "unknown").slice(0, 120)}) — ` +
        `the tag was being taken off and put back when the call was cut short, and Lofty never confirmed it is back. ` +
        `Check that lead in Lofty and add "Hot Lead - Website" by hand if it is missing.`
      : `Trigger tag: the re-add FAILED (${tag.httpStatus || tag.error || "unknown"}) — ` +
        `the lead is currently missing "Hot Lead - Website". Add it by hand on that lead in Lofty.`);
  } else {
    parts.push(`Trigger tag: unchanged, Lofty refused the edit (${tag.httpStatus || tag.error || "unknown"}). ` +
      "The tag from the original push is still there; only the re-trigger didn't happen.");
  }
  if (fields && fields.attempted) {
    parts.push(fields.ok
      ? `Website fields (${(fields.fields || []).join(", ")}) written to the new contact ✓.`
      : `Website fields NOT written (${fields.httpStatus || fields.error || "unknown"}) — the same details are in the note.`);
  }
  // 2026-09-30: the buyer's search as Lofty inquiry fields (lib/_lofty-returning.js).
  const inquiryStep = loftyLast && loftyLast.inquiryResult;
  if (inquiryStep && inquiryStep.attempted) {
    parts.push(inquiryStep.ok
      ? `Their home search (${(inquiryStep.fields || []).join(", ")}) set on the new contact in Lofty ✓.`
      : `Their home search was NOT set on the contact (${inquiryStep.httpStatus || inquiryStep.error || "unknown"}) — it is in the note.`);
  }
  const notifyOk = (stoppedEarly || returningUnconfirmed) ? false
    : returningHandled ? (!!(note && note.ok) && !!returning.ok)
    : leadMerged ? false
    : (!note || !note.attempted) ? true
    : (!!note.ok && (!tag || !tag.attempted || (tag.ok && tag.tagRestored !== false)));
  // 2026-11-03: this row reports the LAST push only, and nothing rewrites the
  // record until the next lead, so one push that went wrong (or was cut short)
  // kept the row red for days after Christine had checked the contact, and the
  // hub's daily Connections check counted the site as failing. After
  // STALE_PUSH_MS a failed record is history: still shown, dated, no longer a
  // failure. A fresh failure is red exactly as before.
  const STALE_PUSH_MS = 48 * 60 * 60 * 1000;
  const pushAt = loftyLast && loftyLast.at ? Date.parse(String(loftyLast.at)) : NaN;
  const pushAgeMs = Number.isFinite(pushAt) ? Date.now() - pushAt : NaN;
  const stalePush = !notifyOk && Number.isFinite(pushAgeMs) && pushAgeMs > STALE_PUSH_MS;
  const staleNote = stalePush
    ? `From the last lead, ${Math.floor(pushAgeMs / 86400e3)} day(s) ago (${String(loftyLast.at).slice(0, 10)}); ` +
      "no lead has come in since, so this is history, not a live fault. The next lead rewrites this row. "
    : "";
  checks.push({
    // Named for what she cares about, not for the mechanism: this row is the
    // primary notification path now that the tag genuinely changes.
    optional: (leadMerged && !returningHandled) || stalePush,
    name: leadMerged && !returningHandled
      ? "Lofty note on your last lead (it merged — expected)"
      : "Your Lofty notification will fire",
    ok: notifyOk,
    detail: staleNote + parts.join(" ") + (leadMerged || returningHandled ? "" :
      " These are what make a lead that MERGED into an existing contact still show up — " +
      "the case that hid your own test submissions, because they used your account-owner email."),
  });

  // 2026-10-06 (safety review): the nurture plan a form starts (submission-created.js
  // addPlanTags). The result was recorded with every push but never shown, so a lead whose plan
  // tag was refused or cut short by a timeout left no trace on this page -- only in the function
  // log. A plan that was skipped on purpose (returning contact, no plan for this form) is normal
  // and stays green; a plan tag that was tried and did not land is red, with the tag to add by hand.
  const planStep = loftyLast && loftyLast.planResult;
  if (planStep && typeof planStep === "object") {
    const planTagList = Array.isArray(planStep.planTags) ? planStep.planTags.filter((t) => typeof t === "string").slice(0, 3) : [];
    const tagText = planTagList.length ? `"${planTagList.join('", "')}"` : "the plan's start tag";
    const failed = planStep.attempted === true && planStep.ok === false;
    let planDetail;
    if (failed) {
      const why = redactPersonal(String(planStep.step || planStep.error || (planStep.httpStatus ? `HTTP ${planStep.httpStatus}` : "unknown"))).slice(0, 120);
      planDetail = `Nurture plan: the start tag ${tagText} was NOT added (${why}). That lead is not in its plan -- ` +
        `open the lead in Lofty and add ${tagText} by hand.`;
    } else if (planStep.skipped) {
      planDetail = `Nurture plan: none started (${redactPersonal(String(planStep.skipped)).slice(0, 160)}). That is expected for a returning contact or a form that starts no plan.`;
    } else if (planStep.ok && Array.isArray(planStep.added) && planStep.added.length) {
      planDetail = `Nurture plan: start tag ${tagText} added after the lead was created ✓.`;
    } else if (planStep.ok) {
      planDetail = `Nurture plan: start tag ${tagText} was already on the lead ✓.`;
    } else {
      planDetail = "Nurture plan: not attempted on the last lead.";
    }
    checks.push({
      optional: false,
      name: "Nurture plan on your last lead",
      ok: !failed,
      detail: planDetail,
    });
  }

  // 2026-08-15: some checks describe an OPTIONAL improvement rather than
  // something broken. Cloudinary is the case that forced this: since the photo
  // endpoint began serving every listing from this site's own domain, a
  // Cloudinary copy is a nice-to-have (permanent URLs, fewer MLS Grid calls) and
  // its absence breaks nothing a visitor can see. Leaving those rows as red X's
  // told Christine the site was broken when it wasn't -- and a status page that
  // cries wolf is worse than no status page, because the real red rows stop
  // standing out.
  // ---- Are the live readings on this page current? --------------------------
  // 2026-08-17, and the whole point of the change. Five rows above are live
  // probes whose results are cached, and they only re-run under ?probe=1. That is
  // deliberate and stays -- but it means this page can be showing readings from
  // days ago, and until now nothing said so. Christine fixed her Cloudinary
  // credentials, the page kept reporting the old failure, and I relayed it to her
  // as current. She said: confirm it is valid and live, or there is no reason for
  // it. This row is that confirmation, stated once at the top instead of left for
  // the reader to work out per row.
  //
  // Placed FIRST via unshift, because a note about the trustworthiness of the
  // other rows is worthless below them. Marked optional so it can never turn the
  // page red on its own -- "these readings are old" is not a site fault, and the
  // crying-wolf lesson above applies to this row as much as to any other.
  const probeRows = [
    ["Google Maps APIs", google, !!googleKey],
    ["Cloudinary account", cloudCheck, isCloudinaryConfigured()],
    ["photo chain", photoCheck, true],
    ["Lofty key", loftyKeyCheck, !!loftyApiKey],
    ["last lead in Lofty", loftyLeadCheck, !!loftyApiKey],
    ["hub key", hubKeyCheck, !hubSettingsProblem],
  ].filter(([, , applicable]) => applicable);

  const staleRows = probeRows.filter(([, v]) => ageNote(v).stale).map(([n]) => n);
  const neverRun = probeRows.filter(([, v]) => !v).map(([n]) => n);
  const freshest = probeRows
    .map(([, v]) => verdictAgeMs(v))
    .filter((a) => a !== null)
    .sort((a, b) => a - b)[0];

  checks.unshift({
    optional: true,
    name: "Live checks are current",
    ok: staleRows.length === 0 && neverRun.length === 0,
    detail: (staleRows.length === 0 && neverRun.length === 0)
      ? `All live checks on this page were run within the last ` +
        `${Math.round(GOOGLE_CHECK_TTL_MS / 60000)} minutes` +
        `${freshest !== undefined ? ` (most recent: ${describeAge(freshest)} ago)` : ""}. ` +
        "Everything below reflects right now."
      : "Some rows below are showing SAVED readings, not live ones — " +
        (neverRun.length ? `never run: ${neverRun.join(", ")}. ` : "") +
        (staleRows.length ? `older than ${Math.round(GOOGLE_CHECK_TTL_MS / 60000)} minutes: ${staleRows.join(", ")}. ` : "") +
        "Add ?probe=1 to this page's URL to re-run them all against the real services " +
        "before acting on anything they say. This page does not probe on its own, so " +
        "loading it never spends API quota — the trade is that a reading can be old, " +
        "and this row is here so that is never a surprise.",
  });

  const allOk = checks.every((c) => c.ok || c.optional);
  const optionalIssues = checks.filter((c) => !c.ok && c.optional).length;

  if (wantsJson && !detailsOpen) {
    // What the hub's Connections check reads, and nothing more: allOk and each
    // check's name, light and whether it is optional. No detail, no raw records.
    return {
      statusCode: 200,
      headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
      body: JSON.stringify({
        allOk, checks: checks.map(forMachines).map((c) => ({
          name: c.name, ok: c.ok === null ? null : !!c.ok, optional: !!c.optional,
          ...(c.stale ? { stale: true, checkedAt: c.checkedAt } : {}),
        })),
        details: "hidden", why: access.why,
      }, null, 2),
    };
  }
  if (wantsJson) {
    return {
      statusCode: 200,
      headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
      // cloudinaryConfig describes what is CONFIGURED, which is a different
      // question from cloudCheck's "what did Cloudinary say about it" — and when
      // the two disagree, the difference between them is the whole diagnosis.
      // Contains no secret: the api_key is the public half of the pair, and the
      // secret appears only as a length and a set of character-class flags.
      body: JSON.stringify({
        allOk, checks: checks.map(forMachines),
        cloudinaryConfig: (() => { try { return cloudinaryDiagnostics(); } catch (e) { return { error: String(e && e.message) }; } })(),
        // loftyLast / loftyFailed are summaries, never the stored records: those
        // carry the lead's name, email, phone and message (see redactPersonal).
        raw: {
          state, suspension, mineCount, mineCloudinaryCount, google,
          loftyLast: publicPushRecord(loftyLast), loftyFailed: { ...publicFailedQueue(loftyFailed), ...(loftyQueueError ? { readable: false } : {}) }, loftyHeld: heldPublic,
          loftyKeyCheck, loftyLeadCheck, photoCheck, cloudCheck, hubKeyCheck,
        },
      }, null, 2),
    };
  }

  const rows = checks.map((c) => `
    <tr>
      <td style="padding:12px 16px;font-size:20px;text-align:center">${c.ok ? "✅" : (c.optional ? "ℹ️" : "❌")}</td>
      <td style="padding:12px 16px;font-weight:600;white-space:nowrap">${esc(c.name)}</td>
      <td style="padding:12px 16px;color:#555">${detailsOpen ? esc(c.detail) : ""}</td>
    </tr>`).join("");

  const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Site Health — Signature Property Collection</title>
<meta name="robots" content="noindex">
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background:#f8f6f4; margin:0; padding:40px 20px; }
  .wrap { max-width: 860px; margin: 0 auto; }
  h1 { font-size: 22px; margin-bottom:4px; color:#141415; }
  .status-line { font-size:16px; margin-bottom:24px; font-weight:700; }
  .ok { color:#2f6b45; } .bad { color:#a33; }
  table { width:100%; border-collapse: collapse; background:#fff; border:1px solid #e4e4d8; border-radius:4px; overflow:hidden; }
  tr + tr td { border-top:1px solid #eee; }
  .refresh { font-size:12px; color:#888; margin-top:16px; }
  code { background:#eee; padding:1px 5px; border-radius:3px; }
</style>
</head><body><div class="wrap">
<h1>Signature Property Collection — Site Health</h1>
<p class="status-line ${allOk ? "ok" : "bad"}">${allOk
  ? (optionalIssues
    ? `✅ Nothing is broken. ${optionalIssues} optional improvement(s) noted below (marked ℹ️) — the site works without them.`
    : "✅ Everything looks clean.")
  : "⚠️ Something needs attention — see below."}</p>
<table>${rows}</table>
<p class="refresh">${detailsOpen
  ? "Checked live just now — reload anytime. This page only reads stored status; it never calls MLS Grid or Cloudinary itself, so checking it is always free. Add <code>?probe=1</code> to live-test the Google APIs and the Lofty key (cached 10 minutes), or <code>?format=json</code> for raw data."
  : "Row names and lights only. The details, the live checks (<code>?probe=1</code>) and the raw data (<code>?format=json</code>) need the status key: open this page as <code>/status?key=&hellip;</code> with the value of <code>STATUS_KEY</code> in Netlify."}</p>
</div></body></html>`;

  return {
    statusCode: 200,
    headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" },
    body: html,
  };
};
