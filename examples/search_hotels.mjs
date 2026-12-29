#!/usr/bin/env node
/**
 * Zero-dependency Node 18+ hotel & Airbnb search example using the RouteAnyDay REST API.
 *
 * Usage:
 *   node examples/search_hotels.mjs "Barcelona" 2027-03-10 2027-03-14 [hotel|airbnb|vacation_rental]
 */

const [, , location, checkIn, checkOut, propertyType = "hotel"] = process.argv;
if (!location || !checkIn || !checkOut) {
  console.error('Usage: node examples/search_hotels.mjs "CITY" CHECK_IN CHECK_OUT [hotel|airbnb|vacation_rental]');
  process.exit(1);
}

const payload = {
  location,
  check_in: checkIn,
  check_out: checkOut,
  property_type: propertyType,
  guests: { adults: 2 },
  currency: process.env.CURRENCY || "USD",
  limit: 5,
};

const headers = {
  "Content-Type": "application/json",
  Accept: "application/json",
  "User-Agent": "routeanyday-hotels-mcp-example/1.0",
};
if (process.env.ROUTEANYDAY_API_KEY) {
  headers.Authorization = `Bearer ${process.env.ROUTEANYDAY_API_KEY.trim()}`;
}

const res = await fetch("https://routeanyday.com/v1/hotels/search", {
  method: "POST",
  headers,
  body: JSON.stringify(payload),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}

const data = await res.json();
for (const [idx, stay] of (data.results || []).entries()) {
  const nightly = stay.price_per_night?.amount
    ? `${stay.price_per_night.currency} ${stay.price_per_night.amount}/night`
    : `${stay.price.currency} ${stay.price.amount}`;
  const rating = stay.rating ? ` · ${stay.rating}/5` : "";
  console.log(`${idx + 1}. ${stay.name} — ${nightly}${rating}`);
  if (stay.booking_url) {
    console.log(`   View deal: ${stay.booking_url}`);
  }
}
