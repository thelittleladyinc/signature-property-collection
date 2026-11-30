// my-listings-geo: each pin carries a cover photo an email can still fetch later (Nov 30, 2026).
"use strict";
const assert = require("assert");
const { _pinPhoto: pinPhoto, _toPin: toPin } = require("../netlify/functions/my-listings-geo.js");

const cloud = "https://res.cloudinary.com/demo/image/upload/v1/cover.jpg";
const lofty = "https://img.chime.me/image/fs/listing/original_abc.jpg";
const mls = "https://media.mlsgrid.com/token=abc/photo.jpg";

assert.strictEqual(pinPhoto({ cloudinaryPhoto: cloud, photo: lofty }), cloud, "Cloudinary copy first");
assert.strictEqual(pinPhoto({ cloudinaryPhotos: [cloud], photo: lofty }), cloud, "first re-hosted photo");
assert.strictEqual(pinPhoto({ photo: lofty }), "https://img.chime.me/image/fs/listing/w600_original_abc.jpg", "Lofty photo, card size");
assert.strictEqual(pinPhoto({ photo: mls }), null, "never an expiring MLS Grid URL");
assert.strictEqual(pinPhoto({ cloudinaryPhoto: "https://example.com/x.jpg" }), null, "only real Cloudinary copies");
assert.strictEqual(pinPhoto({}), null);
assert.strictEqual(pinPhoto(null), null);

const pin = toPin({ listingId: "IRE1", address: "1 Main St", city: "Greeley", price: 5, status: "Active", photo: lofty }, { lat: 40, lng: -104 });
assert.strictEqual(pin.photo, "https://img.chime.me/image/fs/listing/w600_original_abc.jpg");
assert.strictEqual(pin.url, "/listing/IRE1");
assert.deepStrictEqual(Object.keys(pin), ["listingId", "address", "city", "price", "beds", "baths", "sqft", "status", "propertyType", "url", "photo", "lat", "lng"]);
console.log("All checks passed.");
