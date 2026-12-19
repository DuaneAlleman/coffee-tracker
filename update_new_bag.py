with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Hook updateOverviewSpotlight() into renderAll() if not already hooked
if 'updateOverviewSpotlight();' not in html.split('function renderAll()')[1][:200]:
    html = html.replace(
        'function renderAll() {',
        'function renderAll() {\n      if (typeof updateOverviewSpotlight === "function") updateOverviewSpotlight();',
        1
    )

# 2. Replace the "+ Log New Bag" header button with yesterday's custom Kraft Coffee Bag + Spilling Beans SVG button
old_btn_start = '<button type="button" class="btn btn-primary" onclick="openEntryModal()">'
old_btn_end = '+ Log New Bag\n        </button>'

kraft_bag_btn = '''<button type="button" class="btn btn-primary" onclick="openEntryModal()" title="Log New Coffee Bag" style="display:inline-flex;align-items:center;gap:8px;padding:7px 14px;">
          <svg width="44" height="22" viewBox="0 0 70 30" fill="none" aria-hidden="true">
            <defs>
              <linearGradient id="kraftBagBtn" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#e5c39c"/>
                <stop offset="55%" stop-color="#cfa67a"/>
                <stop offset="100%" stop-color="#b38456"/>
              </linearGradient>
              <linearGradient id="roastBeanBtn" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="#6e3f20"/>
                <stop offset="100%" stop-color="#2e1507"/>
              </linearGradient>
            </defs>
            <path d="M2.5 7.5L6.5 6.5V23.5L2.5 22.5C1.8 22.3 1.5 21.7 1.5 21V9C1.5 8.3 1.8 7.7 2.5 7.5Z" fill="#cfa67a" stroke="#5c381c" stroke-width="1"/>
            <path d="M6.5 6.2C14 5.2 26 5.2 34 6.5L33.5 23.5C25.5 24.8 14 24.8 6.5 23.8V6.2Z" fill="url(#kraftBagBtn)" stroke="#5c381c" stroke-width="1.1"/>
            <rect x="11.5" y="9" width="14.5" height="8.2" rx="1.6" fill="#3a2214" stroke="#b87c3e" stroke-width="0.8"/>
            <line x1="14" y1="12" x2="23.5" y2="12" stroke="#f2c98a" stroke-width="1.2" stroke-linecap="round"/>
            <line x1="15.5" y1="14.6" x2="22" y2="14.6" stroke="#d4a36a" stroke-width="0.9" stroke-linecap="round"/>
            <ellipse cx="35.5" cy="15" rx="3.8" ry="8.2" fill="#2b160b" stroke="#5c381c" stroke-width="1"/>
            <path d="M33.2 6.3C35.2 5.4 37.8 6.4 38.4 8.2C36.8 8.3 35.6 9.8 35.4 15C35.6 20.2 36.8 21.7 38.4 21.8C37.8 23.6 35.2 24.6 33.2 23.7C34.4 20.5 34.6 9.5 33.2 6.3Z" fill="#ebd2b5" stroke="#5c381c" stroke-width="1" stroke-linejoin="round"/>
            <g transform="rotate(-16 39.5 12.2)">
              <ellipse cx="39.5" cy="12.2" rx="4.2" ry="2.8" fill="url(#roastBeanBtn)" stroke="#1c0c04" stroke-width="0.8"/>
              <path d="M36.2 12.2c1.6-.7 3.2.7 6.5 0" stroke="#c89463" stroke-width="0.95" stroke-linecap="round"/>
            </g>
            <g transform="rotate(14 41.2 18.8)">
              <ellipse cx="41.2" cy="18.8" rx="4.3" ry="2.9" fill="url(#roastBeanBtn)" stroke="#1c0c04" stroke-width="0.8"/>
              <path d="M37.8 18.8c1.8.7 3.4-.7 6.7 0" stroke="#c89463" stroke-width="0.95" stroke-linecap="round"/>
            </g>
            <g transform="rotate(24 50.5 9.8)">
              <ellipse cx="50.5" cy="9.8" rx="4.3" ry="2.9" fill="url(#roastBeanBtn)" stroke="#1c0c04" stroke-width="0.8"/>
              <path d="M47.1 9.8c1.8-.7 3.4.7 6.7 0" stroke="#c89463" stroke-width="0.95" stroke-linecap="round"/>
            </g>
            <g transform="rotate(-12 53.5 17.5)">
              <ellipse cx="53.5" cy="17.5" rx="4.5" ry="3.0" fill="url(#roastBeanBtn)" stroke="#1c0c04" stroke-width="0.8"/>
              <path d="M50 17.5c1.9.7 3.6-.7 7 0" stroke="#c89463" stroke-width="1" stroke-linecap="round"/>
            </g>
            <g transform="rotate(18 64.5 14.2)">
              <ellipse cx="64.5" cy="14.2" rx="4.3" ry="2.9" fill="url(#roastBeanBtn)" stroke="#1c0c04" stroke-width="0.8"/>
              <path d="M61.1 14.2c1.8-.7 3.4.7 6.7 0" stroke="#c89463" stroke-width="0.95" stroke-linecap="round"/>
            </g>
          </svg>
          <span>+ New Bag</span>
        </button>'''

if old_btn_start in html and old_btn_end in html:
    s_idx = html.index(old_btn_start)
    e_idx = html.index(old_btn_end, s_idx) + len(old_btn_end)
    html = html[:s_idx] + kraft_bag_btn + html[e_idx:]
    print("Updated header button to custom Kraft Bag + Spilling Beans SVG.")

# 3. Ensure saving a new entry returns to Overview so you immediately see the newly logged active bag
if 'async function saveEntry(event)' in html and 'showAppPage(\'overview\');' not in html.split('async function saveEntry(event)')[1][:1800]:
    html = html.replace(
        'closeEntryModal();',
        'closeEntryModal();\n      if (typeof showAppPage === "function") showAppPage("overview");',
        1
    )

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Done! Refresh browser to verify.")
