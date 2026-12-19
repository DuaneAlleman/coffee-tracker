# Coffee Tracker Dashboard

A lightweight, self-hosted Node.js web application for tracking espresso beans, roaster spend, cost-per-cup analytics, and 60/90-day Apple Health caffeine intake trends.

## Features
- **Bag & Roaster Logging:** Track roasters, coffee names, bag weights, and spend with custom combo-box inputs.
- **Cost & Value Analytics:** KPI cards for top roasters, top coffees by count, and highest spend.
- **Apple Health Integration:** Ingests 90-day caffeine exports via an iOS/iPadOS Shortcut.
- **Mobile-Ready UI:** Responsive layout with dedicated views for desktop and mobile.

## Quick Start (Docker / Node.js)
1. Clone the repository:
   git clone https://github.com/<YOUR-USERNAME>/coffee-tracker.git
   cd coffee-tracker
2. Install dependencies and start:
   npm install
   node server.js
3. Configure your local data directory (`data/coffee-data.json` and `data/caffeine-data.json`).

## License
MIT
