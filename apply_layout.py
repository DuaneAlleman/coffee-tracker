import shutil, re, sys

SRC = '/mnt/user/appdata/coffee-tracker/index.html'
BAK = '/mnt/user/appdata/coffee-tracker/index.html.pre-layout.bak'
shutil.copy2(SRC, BAK)

with open(SRC, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Inject new layout CSS right before </style>
layout_css = """
    /* === Applied Mobile-First Overview + Spotlight Layout === */
    .hidden { display: none !important; }

    .section-kicker {
      font-size: 0.7rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
    }

    .spotlight-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 18px;
      padding: 18px;
      margin-bottom: 16px;
      box-shadow: 0 4px 16px rgba(43, 29, 20, 0.05);
    }

    .active-hero {
      display: grid;
      grid-template-columns: 112px 1fr;
      gap: 16px;
      align-items: start;
    }
    @media (max-width: 480px) {
      .active-hero { grid-template-columns: 88px 1fr; gap: 12px; }
    }

    .bag-photo-box {
      width: 100%;
      aspect-ratio: 3 / 4;
      border-radius: 14px;
      background: linear-gradient(145deg, #3c2415, #6f4528);
      color: #f8ede3;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 10px;
      box-shadow: 0 8px 18px rgba(43, 29, 20, 0.18);
      position: relative;
      overflow: hidden;
      cursor: pointer;
    }
    .bag-photo-box img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
    .bag-photo-label {
      font-size: 0.62rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      opacity: 0.8;
    }
    .bag-photo-name {
      font-size: 0.78rem;
      font-weight: 800;
      line-height: 1.2;
    }

    .roaster-pill {
      display: inline-block;
      background: #efe6dd;
      color: #5c3a21;
      font-weight: 800;
      font-size: 0.74rem;
      padding: 3px 9px;
      border-radius: 8px;
    }
    body.dark-roast .roaster-pill {
      background: #33251d;
      color: #e6c7a8;
    }

    .chip-row {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 8px;
    }
    .chip {
      font-size: 0.73rem;
      font-weight: 600;
      padding: 3px 9px;
      border-radius: 999px;
      background: var(--bg-page);
      border: 1px solid var(--border-subtle);
      color: var(--text-secondary);
    }
    .chip.attr {
      background: #eef6f0;
      border-color: #c7e2cf;
      color: #1f5e34;
    }
    body.dark-roast .chip.attr {
      background: #1a2e22;
      border-color: #2c4f3a;
      color: #8fd9a8;
    }

    .hero-footer {
      margin-top: 14px;
      padding-top: 12px;
      border-top: 1px solid var(--border-subtle);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }

    .nav-link-card {
      width: 100%;
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 16px;
      padding: 15px 18px;
      margin-bottom: 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      text-align: left;
      cursor: pointer;
      color: var(--text-primary);
      box-shadow: 0 3px 12px rgba(43, 29, 20, 0.04);
      transition: transform 0.12s ease, border-color 0.15s ease;
    }
    .nav-link-card:hover {
      border-color: #b88a64;
      transform: translateY(-1px);
    }

    .detail-sheet {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 20px;
      width: 100%;
      max-width: 520px;
      padding: 20px;
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.25);
      max-height: 88vh;
      overflow-y: auto;
    }
    .detail-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      margin: 14px 0;
    }
    @media (max-width: 440px) {
      .detail-grid { grid-template-columns: 1fr; }
    }
    .mini-stat {
      background: var(--bg-page);
      border: 1px solid var(--border-subtle);
      border-radius: 12px;
      padding: 10px 12px;
    }
    .mini-stat strong { display: block; font-size: 0.96rem; margin-top: 2px; }
    .mini-stat span { font-size: 0.72rem; color: var(--text-secondary); }
"""

assert '</style>' in html, "Missing </style>"
html = html.replace('</style>', layout_css + '\n  </style>', 1)

# 2. Wrap Overview page vs All Bags page inside <main class="main-container">
main_start_marker = '<main class="main-container">'
toolbar_marker = '<!-- Search, Filter & View Controls Toolbar -->'
main_end_marker = '</main>'

assert main_start_marker in html and toolbar_marker in html and main_end_marker in html, "Missing main markers"

overview_middle = """
      <!-- Current Active Bag Spotlight Card -->
      <section class="spotlight-card" id="active-bag-spotlight" aria-label="Current Active Bag">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <span class="section-kicker" style="color:#1b6b3a;">● Current Active Bag</span>
          <span id="spotlight-date" style="font-size:0.76rem;font-weight:700;color:var(--text-muted);">—</span>
        </div>

        <div class="active-hero">
          <div class="bag-photo-box" id="spotlight-photo-box" onclick="openActiveBagPhoto()">
            <span class="bag-photo-label">Bag Photo</span>
            <div>
              <div id="spotlight-photo-roaster" style="font-size:0.65rem;opacity:0.85;">ROASTER</div>
              <div id="spotlight-photo-name" class="bag-photo-name">Loading...</div>
            </div>
          </div>

          <div>
            <span id="spotlight-roaster" class="roaster-pill">—</span>
            <h2 id="spotlight-name" style="font-size:1.18rem;font-weight:800;margin-top:6px;line-height:1.25;">Loading...</h2>
            <div id="spotlight-chips" class="chip-row"></div>
            <div id="spotlight-flavors-wrap" style="margin-top:10px;">
              <div class="section-kicker" style="margin-bottom:4px;">Flavor Notes</div>
              <div id="spotlight-flavors" class="chip-row" style="margin-top:0;"></div>
            </div>
          </div>
        </div>

        <div class="hero-footer">
          <span id="spotlight-dialin" style="font-size:0.78rem;color:var(--text-secondary);">—</span>
          <button type="button" id="spotlight-details-btn" class="btn btn-secondary btn-sm">View Full Details →</button>
        </div>
      </section>

      <!-- Navigation Card to All Coffee Bags (Defaults to Card View) -->
      <button type="button" class="nav-link-card" onclick="showAppPage('bags')">
        <div>
          <div id="nav-all-bags-title" style="font-weight:800;font-size:0.96rem;">Browse All Coffee Bags (0)</div>
          <div style="font-size:0.78rem;color:var(--text-secondary);margin-top:2px;">Opens in Card View by default · Switch to Table View anytime</div>
        </div>
        <span style="font-weight:800;font-size:1.15rem;color:var(--accent-espresso, #5c3a21);">→</span>
      </button>
"""

html = html.replace(
    main_start_marker,
    main_start_marker + '\n    <div id="page-overview">',
    1
)

html = html.replace(
    toolbar_marker,
    overview_middle + '\n    </div><!-- /#page-overview -->\n\n    <div id="page-bags" class="hidden">\n      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:14px;">\n        <button type="button" class="btn btn-secondary btn-sm" onclick="showAppPage(\'overview\')">← Back to Overview</button>\n        <span class="section-kicker">All Tracked Coffee Bags</span>\n      </div>\n      ' + toolbar_marker,
    1
)

html = html.replace(
    main_end_marker,
    '    </div><!-- /#page-bags -->\n  ' + main_end_marker,
    1
)

# 3. Add Bag Full Details Sheet Modal before Toast Notification
detail_modal_html = """
  <!-- Bag Full Details Sheet Modal -->
  <div id="bag-detail-modal" class="modal-backdrop" role="dialog" aria-modal="true" onclick="if(event.target===this) closeBagDetailModal()">
    <div class="detail-sheet">
      <div style="display:flex;justify-content:space-between;align-items:start;gap:10px;">
        <div>
          <span id="bd-roaster" class="roaster-pill">—</span>
          <h3 id="bd-title" style="font-size:1.25rem;font-weight:800;margin-top:6px;">—</h3>
          <div id="bd-opened" style="font-size:0.78rem;color:var(--text-muted);margin-top:2px;">—</div>
        </div>
        <button type="button" class="modal-close" onclick="closeBagDetailModal()" aria-label="Close">✕</button>
      </div>

      <div id="bd-photo-wrap" class="hidden" style="margin-top:12px;border-radius:12px;overflow:hidden;max-height:220px;border:1px solid var(--border-subtle);">
        <img id="bd-photo-img" src="" alt="Bag photo" style="width:100%;max-height:220px;object-fit:cover;display:block;" />
      </div>

      <div id="bd-attrs" class="chip-row"></div>

      <div class="detail-grid">
        <div class="mini-stat">
          <span class="section-kicker">Bag Size & Cost</span>
          <strong id="bd-cost">—</strong>
          <span id="bd-shot">—</span>
        </div>
        <div class="mini-stat">
          <span class="section-kicker">Dial-In & Grind</span>
          <strong id="bd-grind">—</strong>
          <span id="bd-rating">—</span>
        </div>
      </div>

      <div>
        <div class="section-kicker" style="margin-bottom:5px;">Flavor Notes</div>
        <div id="bd-flavors" class="chip-row" style="margin-top:0;"></div>
      </div>

      <div style="margin-top:14px;">
        <div class="section-kicker" style="margin-bottom:4px;">Tasting & Dial-In Notes</div>
        <p id="bd-notes" style="font-size:0.84rem;color:var(--text-secondary);line-height:1.45;">—</p>
      </div>

      <div style="display:flex;gap:8px;margin-top:18px;">
        <button type="button" id="bd-edit-btn" class="btn btn-espresso" style="flex:1;justify-content:center;">Edit Bag</button>
        <button type="button" class="btn btn-secondary" style="flex:1;justify-content:center;" onclick="closeBagDetailModal()">Close</button>
      </div>
    </div>
  </div>
"""

toast_marker = '<!-- Toast Notification -->'
assert toast_marker in html, "Missing toast marker"
html = html.replace(toast_marker, detail_modal_html + '\n  ' + toast_marker, 1)

# 4. Default viewMode to 'cards' unless user explicitly chose 'table'
html = html.replace(
    "let viewMode = localStorage.getItem(VIEW_MODE_KEY) || 'table';",
    "let viewMode = localStorage.getItem(VIEW_MODE_KEY) || 'cards';"
)

# 5. Inject spotlight & page-switching JS right after renderAll()
spotlight_js = """
    let activeSpotlightBagId = null;

    function showAppPage(page) {
      const ov = document.getElementById('page-overview');
      const bg = document.getElementById('page-bags');
      if (!ov || !bg) return;
      ov.classList.toggle('hidden', page !== 'overview');
      bg.classList.toggle('hidden', page !== 'bags');
      if (page === 'bags') {
        setViewMode(localStorage.getItem(VIEW_MODE_KEY) || 'cards');
      }
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function openActiveBagPhoto() {
      if (activeSpotlightBagId && typeof openLightbox === 'function') {
        const item = entries.find(e => e.id === activeSpotlightBagId);
        if (item && item.photo) openLightbox(item.id);
      }
    }

    function openBagDetailModal(id) {
      const item = entries.find(e => e.id === id);
      if (!item) return;
      const parts = typeof getCoffeeParts === 'function'
        ? getCoffeeParts(item)
        : { roaster: item.roaster || '', coffeeName: item.coffeeName || item.coffee || 'Coffee Bag' };

      document.getElementById('bd-roaster').textContent = parts.roaster || 'Roaster';
      document.getElementById('bd-title').textContent = parts.coffeeName || item.coffee || 'Coffee Bag';
      document.getElementById('bd-opened').textContent = 'Opened ' + (typeof formatDisplayDate === 'function' ? formatDisplayDate(item.dateOpened, item.dateLabel) : (item.dateOpened || ''));

      const photoWrap = document.getElementById('bd-photo-wrap');
      const photoImg = document.getElementById('bd-photo-img');
      if (item.photo) {
        photoImg.src = item.photo;
        photoWrap.classList.remove('hidden');
      } else {
        photoWrap.classList.add('hidden');
      }

      const attrs = [];
      if (item.bagSize) attrs.push(`${item.bagSize} ${item.bagUnit || 'oz'}`);
      if (item.singleOrigin) attrs.push('Single Origin');
      if (item.organic) attrs.push('Organic');
      if (item.moldPesticideTested) attrs.push('Mold / Pesticide Tested');
      document.getElementById('bd-attrs').innerHTML = attrs.map((a, i) => `<span class="chip ${i > 0 ? 'attr' : ''}">${escapeHtml(a)}</span>`).join('');

      const oz = typeof convertToOunces === 'function' ? convertToOunces(item.bagSize, item.bagUnit) : 0;
      const costNum = parseFloat(item.cost);
      const sizeStr = item.bagSize ? `${item.bagSize} ${item.bagUnit || 'oz'}` : 'Size —';
      document.getElementById('bd-cost').textContent = (!isNaN(costNum) && costNum > 0) ? `${sizeStr} · $${costNum.toFixed(2)}` : sizeStr;
      if (!isNaN(costNum) && costNum > 0 && oz > 0) {
        const perOz = costNum / oz;
        const perShot = perOz * (18 / 28.3495);
        document.getElementById('bd-shot').textContent = `$${perOz.toFixed(2)}/oz · ~$${perShot.toFixed(2)}/shot`;
      } else {
        document.getElementById('bd-shot').textContent = 'No cost logged';
      }

      document.getElementById('bd-grind').textContent = `Grind ${item.grind || '4.0'} · ${item.drinkProfile || 'Espresso'}`;
      const r = Number(item.rating) || 0;
      document.getElementById('bd-rating').textContent = r > 0 ? `${'★'.repeat(r)}${'☆'.repeat(5 - r)} (${r}/5)` : `${item.intensity || 3}/5 Intensity`;

      const notesArr = Array.isArray(item.flavorNotes) ? item.flavorNotes : [];
      document.getElementById('bd-flavors').innerHTML = notesArr.length
        ? notesArr.map(f => `<span class="chip">${escapeHtml(f)}</span>`).join('')
        : '<span style="font-size:0.8rem;color:var(--text-muted);">No flavor notes logged</span>';

      document.getElementById('bd-notes').textContent = item.notes || item.dialInNote || 'No tasting notes logged yet.';
      document.getElementById('bd-edit-btn').onclick = function() {
        closeBagDetailModal();
        openEntryModal(item.id);
      };
      document.getElementById('bag-detail-modal').classList.add('open');
    }

    function closeBagDetailModal() {
      document.getElementById('bag-detail-modal').classList.remove('open');
    }

    function updateOverviewSpotlight() {
      const navTitle = document.getElementById('nav-all-bags-title');
      if (navTitle) navTitle.textContent = `Browse All Coffee Bags (${entries.length})`;

      const spotlight = document.getElementById('active-bag-spotlight');
      if (!spotlight) return;
      if (!entries.length) {
        spotlight.classList.add('hidden');
        return;
      }
      spotlight.classList.remove('hidden');

      // Pick newest opened bag (preserving array order for ties)
      const sorted = entries.map((e, idx) => ({ e, idx })).sort((a, b) => {
        const da = a.e.dateOpened || '';
        const db = b.e.dateOpened || '';
        if (db !== da) return db.localeCompare(da);
        return a.idx - b.idx;
      });
      const active = sorted[0].e;
      activeSpotlightBagId = active.id;

      const parts = typeof getCoffeeParts === 'function'
        ? getCoffeeParts(active)
        : { roaster: active.roaster || '', coffeeName: active.coffeeName || active.coffee || 'Coffee Bag' };

      document.getElementById('spotlight-date').textContent = 'Opened ' + (typeof formatDisplayDate === 'function' ? formatDisplayDate(active.dateOpened, active.dateLabel) : (active.dateOpened || ''));
      document.getElementById('spotlight-roaster').textContent = parts.roaster || 'Roaster';
      document.getElementById('spotlight-name').textContent = parts.coffeeName || active.coffee || 'Coffee Bag';

      const photoBox = document.getElementById('spotlight-photo-box');
      if (active.photo) {
        photoBox.innerHTML = `<img src="${active.photo}" alt="${escapeHtml(parts.coffeeName || 'Bag')}" />`;
      } else {
        photoBox.innerHTML = `<span class="bag-photo-label">Bag Photo</span><div><div style="font-size:0.65rem;opacity:0.85;">${escapeHtml((parts.roaster || 'COFFEE').toUpperCase())}</div><div class="bag-photo-name">${escapeHtml(parts.coffeeName || 'Coffee Bag')}</div></div>`;
      }

      const chips = [];
      if (active.bagSize) chips.push(`<span class="chip">${escapeHtml(String(active.bagSize))} ${escapeHtml(active.bagUnit || 'oz')} Bag</span>`);
      if (active.singleOrigin) chips.push('<span class="chip attr">Single Origin</span>');
      if (active.organic) chips.push('<span class="chip attr">Organic</span>');
      if (active.moldPesticideTested) chips.push('<span class="chip attr">Mold / Pesticide Tested</span>');
      document.getElementById('spotlight-chips').innerHTML = chips.join('');

      const flavors = Array.isArray(active.flavorNotes) ? active.flavorNotes : [];
      const fWrap = document.getElementById('spotlight-flavors-wrap');
      if (flavors.length) {
        fWrap.classList.remove('hidden');
        document.getElementById('spotlight-flavors').innerHTML = flavors.map(f => `<span class="chip">${escapeHtml(f)}</span>`).join('');
      } else {
        fWrap.classList.add('hidden');
      }

      const oz = typeof convertToOunces === 'function' ? convertToOunces(active.bagSize, active.bagUnit) : 0;
      const costNum = parseFloat(active.cost);
      let shotText = '';
      if (!isNaN(costNum) && costNum > 0 && oz > 0) {
        const perShot = (costNum / oz) * (18 / 28.3495);
        shotText = ` · $${perShot.toFixed(2)}/shot`;
      }
      document.getElementById('spotlight-dialin').innerHTML = `Grind <strong>${escapeHtml(String(active.grind || '4.0'))}</strong> · ${escapeHtml(String(active.intensity || 3))}/5 Intensity${shotText}`;
      document.getElementById('spotlight-details-btn').onclick = function() {
        openBagDetailModal(active.id);
      };
    }
"""

m = re.search(r"(function renderAll\(\) \{[\s\S]*?\n    \})", html)
assert m, "Could not find renderAll()"
target_render_all = m.group(1)
_unused = """
      updateKPIs();
      updateFlavorFilterOptions();
      renderEntries();
      populateCoffeeDatalists();
    }"""

assert target_render_all in html, "Could not find renderAll() block"
html = html.replace(
    target_render_all,
    spotlight_js + '\n' + target_render_all.replace(target_render_all[:-1], '      updateOverviewSpotlight();\n    }'),
    1
)

with open(SRC, 'w', encoding='utf-8') as f:
    f.write(html)

print("Successfully applied mobile-first Overview + Spotlight layout to index.html")
