"use strict";
// The settings this site must have in Netlify, as one row of /status (Christine, Dec 27, 2026: every app's missing
// settings should be caught by themselves). Seller Intelligence's daily Connections check reads the row's public light
// and warns when one is gone; WHICH one is in the row's detail, which needs the status key like every other detail.
// The row is optional, so it never turns the rest of /status red. A setting this site must keep goes on the list.
const MUST_BE_SET = [
  "ALERT_MAILING_ADDRESS", "BLOBS_SITE_ID", "BLOBS_TOKEN", "CLOUDINARY_URL", "GOOGLE_MAPS_API_KEY", "HUB_API_KEY",
  "HUB_API_URL", "HUB_INTAKE_KEY", "LEAD_STUCK_ALERT", "LEAD_STUCK_TO_HUB", "LISTING_ENGINE_URL", "LISTING_FEED_KEY",
  "LOFTY_VIA_HUB", "MAPBOX_PUBLIC_TOKEN", "MLSGRID_API_TOKEN", "OPERATING_COUNTIES", "RECENT_ACTIVITY_DISPLAY",
  "STATUS_KEY", "VALUE_REVIEW_PLAN", "VALUE_REVIEW_UPDATES_FORM", "WEBSITE_TO_HUB_INTAKE",
  "WEBSITE_TO_HUB_INTAKE_ALL_FORMS",
];

// The exact name Seller Intelligence looks for (sellerintelligence src/lib/app-health.ts SETTINGS_ROW).
const SETTINGS_ROW = "Every setting is in place";

function settingsRow(env = process.env) {
  const missing = MUST_BE_SET.filter((name) => !String(env[name] || "").trim());
  return {
    optional: true,
    name: SETTINGS_ROW,
    ok: missing.length === 0,
    detail: missing.length === 0
      ? `All ${MUST_BE_SET.length} settings this site needs are set in Netlify.`
      : `Not set: ${missing.join(", ")}. Add in Netlify → Site configuration → Environment variables, then redeploy.`,
  };
}

module.exports = { settingsRow, MUST_BE_SET, SETTINGS_ROW };
