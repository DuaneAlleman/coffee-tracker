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
