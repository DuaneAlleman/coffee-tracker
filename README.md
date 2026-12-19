# Coffee Tracker Dashboard

A lightweight, self-hosted Node.js web application for tracking espresso beans, roaster spend, cost-per-cup analytics, and 60/90-day Apple Health caffeine intake trends.

## Features

- **Bag & Roaster Logging:** Track roasters, coffee names, bag weights, grind settings, flavor notes, and spend with custom combo-box inputs.
- **Cost & Value Analytics:** KPI cards for top roasters, top coffees by count, highest spend (with bag count), average cost per shot, and best value bags.
- **Weekly Coffee Consumption:** Calculates weekly volume in ounces, pounds, 12 oz bag equivalents, and 4 oz espresso cups from synced caffeine logs (`18 g` / shot).
- **Apple Health Integration:** Ingests 90-day caffeine history via an iOS/iPadOS Shortcut (`POST /api/caffeine`) with interactive `14d` / `30d` / `60d` / `90d` / `All` trend charts and a month-filterable daily history log.
- **Mobile-Ready UI:** Responsive layout designed for desktop, iPad, and iPhone with Crema Light and Dark Roast themes.

## Quick Start (Node.js)

1. Clone the repository:

```bash
git clone [https://github.com/DuaneAlleman/coffee-tracker.git](https://github.com/DuaneAlleman/coffee-tracker.git)
cd coffee-tracker
```

2. Initialize your local data files (if not already present):

```bash
mkdir -p data
echo "[]" > data/coffee-data.json
echo "[]" > data/caffeine-data.json
```

3. Start the server:

```bash
node server.js
```

4. Open the dashboard in your browser:

```text
http://localhost:8088
```

## Apple Health Shortcut Integration

To sync caffeine logs from an iPhone or iPad, create an iOS Shortcut that loops over **Health Samples** (Caffeine) and sends a `POST` request to `http://<SERVER-IP>:8088/api/caffeine` with a JSON body:

```json
{
  "date": "2026-12-13",
  "mg": 1000,
  "shots": 4,
  "source": "Apple Health"
}
```

> **Tip:** For bulk historical imports (e.g., 90+ days), enable **Settings -> Apps -> Shortcuts -> Advanced -> Allow Sharing Large Amounts of Data** on iOS.

## Data Storage & Versioning

- `data/coffee-data.json` — Coffee bag entries, roaster details, pricing, and flavor notes.
- `data/caffeine-data.json` — Daily synced caffeine totals and shot counts.
- `ct-version.sh` — Local Git checkpoint script for quick snapshots and rollbacks (`./ct-version.sh save "message"`).

*(Both `data/` files are excluded from Git via `.gitignore` so personal logs stay local.)*

## License

MIT
