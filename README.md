# Hotels MCP — Free Hotel, Vacation Rental & Airbnb Search MCP Server & REST API

**Free real-time hotel, vacation rental, and Airbnb search MCP server & REST API for AI agents and developers.** Search live worldwide stays with star ratings, guest reviews, area filters (`"near beach"`, `"city center"`), amenity preferences (`["pool", "sea view", "breakfast included"]`), free-cancellation filters, full-stay pricing, and verified booking links — **no API key or credit card required**.

- **Hosted Remote MCP (Streamable HTTP):** `https://routeanyday.com/mcp`
- **REST API (OpenAPI 3.1):** `https://routeanyday.com/v1/openapi.json`
- **Agent Setup (`llms.txt`):** `https://routeanyday.com/llms.txt`
- **Live Web Search & Docs:** [routeanyday.com](https://routeanyday.com) · [Hotel MCP Guide](https://routeanyday.com/guides/hotel-mcp-server) · [Free Hotel API Guide](https://routeanyday.com/guides/free-hotel-search-api) · [Flight Search MCP](https://github.com/routeanyday/flights-mcp)
- **Full Travel Suite (Flights + Hotels + Airbnb + Tours + Restaurants + eSIM):** [routeanyday/travel](https://github.com/routeanyday/travel)

---

## Why Hotels MCP (RouteAnyDay)?

- **Zero setup, hosted remote MCP:** Connect directly to `https://routeanyday.com/mcp` — no local Docker, Node, or Python server to run.
- **Hotels + Vacation Rentals + Airbnb:** Switch cleanly between `"hotel"` (default), `"vacation_rental"` (apartments/villas/Vrbo), and `"airbnb"` live listings in one unified JSON schema.
- **Rich filtering & guest reviews:** Filter by neighborhood/area (`"near beach"`, `"city center"`, `"by the river"`), amenities (`["pool", "spa", "sea view"]`), star ratings, full-stay budget, and pull structured guest reviews + OTA quotes on demand.
- **Generous free tier:** **30 live searches/day** with no signup, or **120/day (1,500/month)** with a free Google or GitHub API key at [routeanyday.com/account](https://routeanyday.com/account) (or 1-click bot Device Flow via `POST /v1/auth/device`). Commercial prepaid packs start at $12 one-time for 10,000 non-expiring credits ($1.20/1k, excluding applicable tax).

---

## Quick Connect (MCP)

### Claude Code

```bash
claude mcp add --transport http routeanyday-hotels https://routeanyday.com/mcp
```

### Cursor (1-Click Install)

[![Add to Cursor](https://img.shields.io/badge/Cursor-Add%20Hotels%20MCP-09090b?style=for-the-badge)](cursor://anysphere.cursor-deeplink/mcp/install?name=routeanyday-hotels&config=eyJ1cmwiOiJodHRwczovL3JvdXRlYW55ZGF5LmNvbS9tY3AifQ==)

Or add to `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "routeanyday-hotels": {
      "url": "https://routeanyday.com/mcp"
    }
  }
}
```

### VS Code / GitHub Copilot (1-Click Install)

[![Install in VS Code](https://img.shields.io/badge/VS%20Code-Install%20Hotels%20MCP-007ACC?style=for-the-badge)](vscode:mcp/install?%7B%22name%22%3A%22routeanyday-hotels%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Frouteanyday.com%2Fmcp%22%7D)

### Claude Desktop / Claude.ai / Windsurf / Cline / Goose / Codex

Add a remote **Streamable HTTP** MCP server pointing to:

```text
https://routeanyday.com/mcp
```

### Universal Agent Skill (`skills.sh`)

```bash
npx skills add routeanyday/travel
```

### ChatGPT / Custom GPT Actions

Import the OpenAPI 3.1 spec directly:

```text
https://routeanyday.com/v1/openapi.json
```

---

## Hotel Search Tools & Parameters

| Tool | What it does |
|---|---|
| `search_places` | Resolve city names, neighborhoods, landmarks, and coordinates |
| `search_hotels` | Search live hotels, vacation rentals, or Airbnb stays by city, specific `hotel_name`, or `lat`/`lng` with nightly + total pricing, ratings, free cancellation, and booking URLs |
| `get_offer_details` | Inspect full property metadata, amenities, room options, and structured guest reviews for a shortlisted `offer_id` |
| `get_booking_link` | Compare live seller quotes (Booking.com, Agoda, Expedia, hotel direct) and retrieve verified checkout links |

### Key `search_hotels` Parameters

| Parameter | Type | Description |
|---|---|---|
| `location` | `string` | Destination city or region (e.g. `Tokyo`, `Barcelona`, `Phuket`) |
| `hotel_name` | `string` | Optional exact property lookup (e.g. `"Park Hyatt Tokyo"`) |
| `property_type` | `string` | `hotel` (default), `vacation_rental`, or `airbnb` |
| `check_in` / `check_out` | `string` | Stay dates in `YYYY-MM-DD` format |
| `guests` | `object` | `{"adults": 2, "children": 0, "child_ages": []}` |
| `area` | `string` | Optional neighborhood hint (`"city center"`, `"near beach"`, `"near airport"`) |
| `preferences` | `string[]` | Amenity tags (`["pool", "sea view", "breakfast included", "free cancellation"]`) |
| `stars` | `integer[]` | Star classes to include (e.g. `[4, 5]`) |
| `min_rating` | `number` | Minimum guest rating on a 1–5 scale (e.g. `4.3`) |
| `min_price` / `max_price` | `number` | Full-stay budget bounds in `currency` |
| `currency` | `string` | 3-letter ISO-4217 currency (`USD`, `EUR`, `GBP`, `JPY`, etc.) |
| `sort` | `string` | `relevance`, `price`, or `rating` |

---

## REST API Quickstart (Zero Dependencies)

### cURL

```bash
curl -sS -X POST https://routeanyday.com/v1/hotels/search \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Barcelona",
    "check_in": "2027-03-10",
    "check_out": "2027-03-14",
    "guests": {"adults": 2},
    "stars": [4, 5],
    "min_rating": 4.2,
    "currency": "EUR",
    "limit": 5
  }'
```

### Python (stdlib only — see [`examples/search_hotels.py`](examples/search_hotels.py))

```bash
python3 examples/search_hotels.py "Barcelona" 2027-03-10 2027-03-14
```

### Node.js / TypeScript (Node 18+ — see [`examples/search_hotels.mjs`](examples/search_hotels.mjs))

```bash
node examples/search_hotels.mjs "Barcelona" 2027-03-10 2027-03-14
```

> Pass an optional `ROUTEANYDAY_API_KEY` environment variable (free at [routeanyday.com/account](https://routeanyday.com/account)) to unlock **120 searches/day (1,500/month)** instead of the anonymous 30/day limit.

### 1-Click Bot & Agent Sign-In (OAuth 2.0 Device Flow)

Agents and CLIs can obtain a user's free API key (`120/day`, `1,500/month`) without manual copy/paste using RFC 8628 Device Flow:

1. `POST https://routeanyday.com/v1/auth/device` with `{"client_name": "Your Agent"}` → returns `device_code` and `verification_uri_complete`.
2. Send `verification_uri_complete` to the user to approve with **Google or GitHub** in 1 click.
3. Poll `POST https://routeanyday.com/v1/auth/device/token` with `{"device_code": "..."}` every 5 seconds until `200 OK` returns `api_key` (`Authorization: Bearer ...`) and `mcp_url`.

---

## Example Prompts for AI Agents

- *"Find 4- and 5-star hotels near the beach in Barcelona for 2 adults, March 10–14, rated 4.3+ with pool and free cancellation."*
- *"Check live nightly rates for Park Hyatt Tokyo next month and compare OTA booking quotes."*
- *"Search Airbnb stays in Kyoto for 4 guests under $900 total with high guest ratings."*

---

## License

MIT — see [LICENSE](LICENSE).
