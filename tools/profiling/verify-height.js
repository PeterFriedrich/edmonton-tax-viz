// Verify Development → Permitted height (T-123 step 3, 2026-12-01; a Uses
// toggle until it moved to Development's lens row, 2026-12-02): the 100 m grid
// coloured by the height the zoning permits, in six stepped classes, grey where
// the limit is known for under half the cell, with an LRT 600 m / 800 m walk
// filter. FULL BUILD ONLY (the #devmode row is):
//   node verify.js --serve <site> --page dev-build-full/index.html height
// Every count is re-derived from the RAW grid columns with literal thresholds
// (0.5, 10/12/16/23/45, 600/800), never through the page's own helpers — a
// re-derivation with the rule under test proves nothing. The literals are what
// the legend and blurb promise, so moving a constant without the copy fails.
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`);
  ok ? pass++ : fail++;
}

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  const errors = [];
  page.on('pageerror', e => { errors.push(e.message); console.log('PAGE EXCEPTION:', e.message); });
  page.on('console', m => { if (m.type() === 'error') console.log('PAGE ERROR:', m.text()); });
  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(4000);

  const click = sel => page.$eval(sel, b => b.click()); // swiftshader hangs page.click
  const shown = id => `getComputedStyle(document.getElementById('${id}')).display !== 'none'`;
  const chrome = () => page.evaluate(`(() => {
    const layers = overlay._deck.props.layers.filter(Boolean);
    const grid = layers.find(l => l.id === 'height-grid') || null;
    let drawn = null, grey = null, byClass = null;
    if (grid) {
      const f = grid.props.getFillColor, data = grid.props.data;
      const greyRgb = tc(UNKNOWN_SCALE_COLOR).join();
      drawn = data.length;
      grey = data.filter(d => f(d).join() === greyRgb).length;
      byClass = {};
      data.forEach(d => { const k = f(d).join(); byClass[k] = (byClass[k] || 0) + 1; });
    }
    return {
      view: state.view,
      devActive: document.querySelector('#views button[data-view="development"]').classList.contains('active'),
      modeShown: ${shown('devmode')},
      heightBtn: getComputedStyle(document.querySelector('#devmode button[data-devmode="height"]')).display !== 'none',
      heightActive: document.querySelector('#devmode button[data-devmode="height"]').classList.contains('active'),
      farBtn: getComputedStyle(document.querySelector('#devmode button[data-devmode="floorarea"]')).display !== 'none',
      farActive: document.querySelector('#devmode button[data-devmode="floorarea"]').classList.contains('active'),
      roomBtn: getComputedStyle(document.querySelector('#devmode button[data-devmode="room"]')).display !== 'none',
      roomActive: document.querySelector('#devmode button[data-devmode="room"]').classList.contains('active'),
      legendLabel: document.getElementById('legend-label').textContent,
      lensOrder: [...document.querySelectorAll('#devmode button')].map(b => b.dataset.devmode).join(),
      lensTop: Math.round(document.getElementById('devmode').getBoundingClientRect().top),
      metricShown: ${shown('devmetric')},
      windowShown: ${shown('devwindow')},
      usesModeGone: !document.getElementById('usesmode'),
      prismsShown: ${shown('uses-prisms')},
      amenityShown: ${shown('amenity')},
      lrtRow: ${shown('amenity-lrt-row')},
      lrt800Row: ${shown('amenity-lrt800-row')},
      schoolRow: ${shown('amenity-school-row')},
      lrtChecked: document.getElementById('amenity-lrt-on').checked,
      lrt800Checked: document.getElementById('amenity-lrt800-on').checked,
      futureRow: ${shown('amenity-future-row')},
      futureChecked: document.getElementById('amenity-future-on').checked,
      amenity: JSON.parse(JSON.stringify(state.amenity.height)),
      infillAmenity: JSON.parse(JSON.stringify(state.amenity.infill)),
      title: document.getElementById('title-h').textContent,
      blurb: document.getElementById('title-p').textContent,
      legend: [...document.querySelectorAll('#legend-cats .cat')].map(e => e.textContent),
      legendSw: [...document.querySelectorAll('#legend-cats .cat .sw')].map(e => e.style.background),
      layers: layers.map(l => l.id),
      drawn, grey, byClass,
      hash: urlHash(),
    };
  })()`);
  // The raw-column answer: which cells, how many grey, how many per class.
  const raw = (band, col = 'dist_lrt_m') => page.evaluate(([band, col]) => {
    const g = gridStore[100], c = g.columns;
    const cells = g.cells.filter(d => band == null ||
      (d[c[col]] != null && d[c[col]] <= band));
    const known = d => d[c.scale_known_frac] != null && d[c.scale_known_frac] >= 0.5
      && d[c.permitted_h_m] != null;
    const cls = h => h <= 10 ? 0 : h <= 12 ? 1 : h <= 16 ? 2 : h <= 23 ? 3 : h <= 45 ? 4 : 5;
    const classes = [0, 0, 0, 0, 0, 0];
    cells.filter(known).forEach(d => classes[cls(d[c.permitted_h_m])]++);
    return { n: cells.length, grey: cells.filter(d => !known(d)).length, classes };
  }, [band, col]);

  // 1. Development opens on Housing built; the height button appears once the
  // 100 m grid has landed (Development itself does not load it).
  await click('#views button[data-view="development"]');
  await page.waitForTimeout(5000);
  let c = await chrome();
  check('development: opens on Housing built', c.view === 'development' && !c.heightActive, c.view);
  check('development: lens row is Housing built · Permitted floor area · Room to build · Permitted height · Infill',
    c.modeShown && c.lensOrder === 'development,floorarea,room,height,infill', c.lensOrder);
  check('development: no amenity rows in Housing built', !c.amenityShown);
  check('uses: the old Land use / Permitted height toggle is gone', c.usesModeGone);
  // Read AFTER the button check: loading the grid here would mask a broken
  // warm-up in syncDevControls. PARTIAL is only honest when the column is absent.
  const hasScaleCol = await page.evaluate(async () => {
    await loadGridData(100);
    return !!gridStore[100] && gridStore[100].columns.permitted_h_m >= 0;
  });
  check('development: height button shown iff the grid carries permitted_h_m',
    c.heightBtn === hasScaleCol, JSON.stringify({ button: c.heightBtn, column: hasScaleCol }));
  if (!c.heightBtn) {
    console.log(`\n${pass} passed, ${fail} failed`);
    console.log('PARTIAL — the served value_grid.json has no permitted_h_m; the button correctly stays hidden');
    await browser.close();
    process.exit(fail ? 1 : 0);
  }

  // 2. Permitted height, no band.
  await click('#devmode button[data-devmode="height"]');
  await page.waitForTimeout(3000);
  const housingLensTop = c.lensTop;
  c = await chrome();
  let r = await raw(null);
  // The amenity rows show only in Permitted height and Infill; above the Lens
  // row they pushed it down on every lens switch (S275 moved it above them).
  check('height: Lens row does not move when the lens switches', c.lensTop === housingLensTop,
    `housing=${housingLensTop} height=${c.lensTop}`);
  check('height: internal view, Development button stays active', c.view === 'height' && c.devActive && c.heightActive);
  check('height: no Metric or Window picker (they drive Housing built and Infill)',
    !c.metricShown && !c.windowShown, JSON.stringify({ metric: c.metricShown, window: c.windowShown }));
  check('height: grid drawn over a plane, no hood hover layer',
    c.layers.includes('height-grid') && c.layers.includes('height-plane') && !c.layers.includes('hood-hover'),
    JSON.stringify(c.layers));
  check('height: every cell drawn when no band is on', c.drawn === r.n, `drawn=${c.drawn} raw=${r.n}`);
  check('height: grey count matches the raw known-share column (< 0.5 or null)',
    c.grey === r.grey, `rendered=${c.grey} raw=${r.grey}`);
  // Six classes + grey: exactly seven distinct fills, and the coloured ones'
  // counts are the raw per-class counts (as a multiset — order is the ramp's).
  const coloured = Object.values(c.byClass).sort((a, b) => a - b);
  const expect = [...r.classes.filter(n => n > 0), r.grey].sort((a, b) => a - b);
  check('height: per-class counts match the raw column at 10/12/16/23/45 m',
    JSON.stringify(coloured) === JSON.stringify(expect),
    `rendered=${JSON.stringify(coloured)} raw=${JSON.stringify(expect)}`);
  check('height: grey is a real minority, not the map', r.grey / r.n < 0.5,
    `${(100 * r.grey / r.n).toFixed(1)}%`);
  check('height: legend has six classes plus the grey row',
    c.legend.length === 7 && /10 m or less/.test(c.legend[0]) && /Over 45 m/.test(c.legend[5]) &&
    /not known/.test(c.legend[6]), JSON.stringify(c.legend));
  check('height: prisms toggle hidden', !c.prismsShown);
  check('height: amenity offers the two LRT rows, never school',
    c.amenityShown && c.lrtRow && c.lrt800Row && !c.schoolRow,
    JSON.stringify({ lrt: c.lrtRow, lrt800: c.lrt800Row, school: c.schoolRow }));
  check('height: title', /Height the Zoning Permits/.test(c.title), c.title);
  check('height: blurb names the measured thing and the grey', /height its zoning permits/.test(c.blurb) &&
    /Grey = the limit is known for less than half the cell \(city-wide, mostly industrial, rural and park land\)/.test(c.blurb) && !/Showing the/.test(c.blurb), c.blurb);
  check('height: blurb within the 400-character budget', c.blurb.length <= 400, `${c.blurb.length}`);
  check('height: URL state', c.hash === 'view=development&mode=height', c.hash);

  // 3. LRT 600 m.
  await click('#amenity-lrt-on');
  await page.waitForTimeout(1500);
  c = await chrome();
  r = await raw(600);
  check('600: only in-band cells drawn (raw dist_lrt_m <= 600)', c.drawn === r.n, `drawn=${c.drawn} raw=${r.n}`);
  check('600: grey count in band matches raw', c.grey === r.grey, `rendered=${c.grey} raw=${r.grey}`);
  check('600: blurb carries the live count and the band',
    c.blurb.includes(`Showing the ${r.n.toLocaleString()} cells within 600 m of an LRT station by road`), c.blurb);
  check('600: blurb within 400 characters', c.blurb.length <= 400, `${c.blurb.length}`);
  check('600: URL carries the band', c.hash === 'view=development&mode=height&amenity=lrt', c.hash);
  const n600 = r.n;

  // 4. LRT 800 m replaces 600 (one LRT band at a time).
  await click('#amenity-lrt800-on');
  await page.waitForTimeout(1500);
  c = await chrome();
  r = await raw(800);
  check('800: ticking 800 clears 600', c.amenity.lrt800 && !c.amenity.lrt && c.lrt800Checked && !c.lrtChecked,
    JSON.stringify(c.amenity));
  check('800: in-band cells match raw dist_lrt_m <= 800', c.drawn === r.n, `drawn=${c.drawn} raw=${r.n}`);
  check('800: wider than 600', r.n > n600, `800=${r.n} 600=${n600}`);
  check('800: blurb names 800 m', /within 800 m of an LRT station by road/.test(c.blurb), c.blurb);
  check('800: blurb within 400 characters', c.blurb.length <= 400, `${c.blurb.length}`);

  // 4b. Count stations under construction (2026-12-01): the band measures from
  // the open + future column instead. Self-gated on the column, like the rows.
  const hasFuture = await page.evaluate(() => gridStore[100].columns.dist_lrt_future_m >= 0);
  if (hasFuture) {
    check('future: row shown under a ticked LRT band', c.futureRow && !c.futureChecked);
    await click('#amenity-future-on');
    await page.waitForTimeout(1500);
    c = await chrome();
    const rf = await raw(800, 'dist_lrt_future_m');
    check('future: drawn = raw dist_lrt_future_m <= 800', c.drawn === rf.n, `drawn=${c.drawn} raw=${rf.n}`);
    check('future: wider than open-only 800 m', rf.n > r.n, `future=${rf.n} open=${r.n}`);
    check('future: grey count matches raw', c.grey === rf.grey, `rendered=${c.grey} raw=${rf.grey}`);
    check('future: blurb names open or future LRT and the live count',
      c.blurb.includes(`Showing ${rf.n.toLocaleString()} cells within 800 m of open or future LRT by road`), c.blurb);
    check('future: blurb within 400 characters', c.blurb.length <= 400, `${c.blurb.length}`);
    check('future: URL carries it', c.hash === 'view=development&mode=height&amenity=lrt800&future=1', c.hash);
    await click('#amenity-future-on');
    await page.waitForTimeout(1500);
    c = await chrome();
    check('future: unticking restores the open-only band', c.drawn === r.n && !c.hash.includes('future'),
      `drawn=${c.drawn} raw=${r.n} hash=${c.hash}`);
  } else {
    check('future: no column, so no row', !c.futureRow);
  }
  await click('#amenity-lrt-on');
  await page.waitForTimeout(1500);
  c = await chrome();
  check('600 again: ticking 600 clears 800', c.amenity.lrt && !c.amenity.lrt800, JSON.stringify(c.amenity));

  // 5. A cell tooltip, and no hood panel offered.
  const tip = await page.evaluate(() => {
    const g = gridStore[100], c = g.columns;
    const d = g.cells.find(d => d[c.scale_known_frac] === 1 && d[c.permitted_far] == null && d[c.built_far] != null);
    const grey = g.cells.find(d => d[c.scale_known_frac] === 0);
    const layer = { id: 'height-grid' };
    return {
      known: tooltipFor({ object: d, layer }).html,
      grey: tooltipFor({ object: grey, layer }).html,
      h: d[c.permitted_h_m],
      panel: hoodPanelLens(),
    };
  });
  check('tooltip: a known cell prints its height and the no-FAR-limit line',
    tip.known.includes(`Permitted height ${Math.round(tip.h)} m`) && /No FAR limit/.test(tip.known), tip.known);
  check('tooltip: a grey cell says it is not coloured, and prints no height',
    /not coloured/.test(tip.grey) && !/Permitted height/.test(tip.grey), tip.grey);
  check('height: no hood panel (a cell names no hood)', tip.panel === false);

  // 5b. Permitted floor area (T-123 P3): the same internal view with
  // state.scale = floorarea, so the 600 m band ticked above carries over.
  // Classes re-derived from the RAW permitted_far_any with literal steps.
  const hasFarCol = await page.evaluate(() =>
    gridStore[100].columns.permitted_far_any >= 0 && gridStore[100].columns.far_est_frac >= 0);
  c = await chrome();
  check('floor area: button shown iff the grid carries permitted_far_any and far_est_frac',
    c.farBtn === hasFarCol, JSON.stringify({ button: c.farBtn, column: hasFarCol }));
  if (hasFarCol) {
    const rawFar = band => page.evaluate(band => {
      const g = gridStore[100], c = g.columns;
      const cells = g.cells.filter(d => band == null ||
        (d[c.dist_lrt_m] != null && d[c.dist_lrt_m] <= band));
      const known = d => d[c.scale_known_frac] != null && d[c.scale_known_frac] >= 0.5
        && d[c.permitted_far_any] != null;
      const cls = f => f <= 1.5 ? 0 : f <= 2 ? 1 : f <= 2.5 ? 2 : f <= 3.5 ? 3 : f <= 5 ? 4 : 5;
      const classes = [0, 0, 0, 0, 0, 0];
      cells.filter(known).forEach(d => classes[cls(d[c.permitted_far_any])]++);
      return { n: cells.length, grey: cells.filter(d => !known(d)).length, classes };
    }, band);
    await click('#devmode button[data-devmode="floorarea"]');
    await page.waitForTimeout(2000);
    c = await chrome();
    let rf = await rawFar(600);
    check('floor area: same internal view, its button active, height\'s not',
      c.view === 'height' && c.devActive && c.farActive && !c.heightActive,
      JSON.stringify({ view: c.view, far: c.farActive, height: c.heightActive }));
    check('floor area: the 600 m band carries over from height', c.amenity.lrt && c.lrtChecked && c.drawn === rf.n,
      `drawn=${c.drawn} raw600=${rf.n}`);
    check('floor area: grey in band matches raw (known < 0.5, or no FAR)', c.grey === rf.grey,
      `rendered=${c.grey} raw=${rf.grey}`);
    await click('#amenity-lrt-on');  // untick: the class check below wants the whole city
    await page.waitForTimeout(1500);
    c = await chrome();
    rf = await rawFar(null);
    const colouredF = Object.values(c.byClass).sort((a, b) => a - b);
    const expectF = [...rf.classes.filter(n => n > 0), rf.grey].sort((a, b) => a - b);
    check('floor area: per-class counts match raw permitted_far_any at 1.5/2/2.5/3.5/5',
      JSON.stringify(colouredF) === JSON.stringify(expectF),
      `rendered=${JSON.stringify(colouredF)} raw=${JSON.stringify(expectF)}`);
    check('floor area: grey is a real minority', rf.grey / rf.n < 0.5, `${(100 * rf.grey / rf.n).toFixed(1)}%`);
    check('floor area: legend has six classes plus the grey row',
      c.legend.length === 7 && /Up to 1.5× the lot/.test(c.legend[0]) && /Over 5×/.test(c.legend[5]) &&
      /not known/.test(c.legend[6]) && /Floor area the zoning permits/.test(c.legendLabel),
      JSON.stringify([c.legendLabel, ...c.legend]));
    check('floor area: title', /Floor Area the Zoning Permits/.test(c.title), c.title);
    check('floor area: blurb names the measured thing, the estimate and the grey',
      /floor area its zoning permits/.test(c.blurb) && /estimated/.test(c.blurb) &&
      /Mixed Use can exempt homes/.test(c.blurb) &&
      /Grey = the limit is known for less than half the cell/.test(c.blurb), c.blurb);
    check('floor area: blurb within 400 characters', c.blurb.length <= 400, `${c.blurb.length}`);
    check('floor area: URL state', c.hash === 'view=development&mode=floorarea', c.hash);
    await click('#amenity-lrt800-on');
    await page.waitForTimeout(1500);
    c = await chrome();
    check('floor area: blurb within 400 characters at 800 m', c.blurb.length <= 400, `${c.blurb.length}`);
    await click('#amenity-lrt800-on');
    await page.waitForTimeout(1000);
    const ftip = await page.evaluate(() => {
      const g = gridStore[100], c = g.columns, layer = { id: 'height-grid' };
      const est = g.cells.find(d => d[c.scale_known_frac] === 1 && d[c.far_est_frac] === 1 && d[c.permitted_far_any] != null);
      const bylaw = g.cells.find(d => d[c.scale_known_frac] === 1 && d[c.far_est_frac] === 0 && d[c.permitted_far_any] != null);
      return { est: est && tooltipFor({ object: est, layer }).html, estFar: est && est[c.permitted_far_any],
               bylaw: bylaw && tooltipFor({ object: bylaw, layer }).html };
    });
    check('floor area tooltip: an estimated cell says so, with FAR in brackets',
      !!ftip.est && /Estimated for 100%/.test(ftip.est) && ftip.est.includes(`(FAR ${ftip.estFar.toFixed(2)})`), ftip.est);
    check('floor area tooltip: a bylaw-FAR cell carries no estimate line',
      !!ftip.bylaw && /Permitted floor area/.test(ftip.bylaw) && !/Estimated/.test(ftip.bylaw), ftip.bylaw);
    // Back to height: re-colours by height, the lens state survives.
    await click('#devmode button[data-devmode="height"]');
    await page.waitForTimeout(1500);
    c = await chrome();
    check('floor area → height: height active again, height legend and URL',
      c.heightActive && !c.farActive && /Height the zoning permits/.test(c.legendLabel) &&
      c.hash === 'view=development&mode=height', JSON.stringify({ label: c.legendLabel, hash: c.hash }));
    await click('#amenity-lrt-on');  // restore step 6's precondition (600 m on in height)
    await page.waitForTimeout(1000);
  }

  // 5c. Room to build (T-123 P4): built_far_known ÷ permitted_far_any, the
  // same internal view again. Classes re-derived from the RAW columns with
  // literal steps, and matched CLASS BY CLASS against the ramp colour (a sorted
  // multiset of counts would pass with two classes' colours swapped).
  const hasRoomCol = await page.evaluate(() => gridStore[100].columns.built_far_known >= 0 &&
    gridStore[100].columns.permitted_far_any >= 0 && gridStore[100].columns.far_est_frac >= 0);
  c = await chrome();
  check('room: button shown iff the grid carries built_far_known', c.roomBtn === hasRoomCol,
    JSON.stringify({ button: c.roomBtn, column: hasRoomCol }));
  if (hasRoomCol) {
    const rawRoom = band => page.evaluate(band => {
      const g = gridStore[100], c = g.columns;
      const cells = g.cells.filter(d => band == null ||
        (d[c.dist_lrt_m] != null && d[c.dist_lrt_m] <= band));
      const known = d => d[c.scale_known_frac] != null && d[c.scale_known_frac] >= 0.5 &&
        d[c.permitted_far_any] != null && d[c.permitted_far_any] > 0 && d[c.built_far_known] != null;
      const pct = d => 100 * d[c.built_far_known] / d[c.permitted_far_any];
      // FARs are served to 3 decimals, so exact steps occur: 0.27 / 1.35 is
      // 20.000000000000004 in floating point (3 cells on 2026-12-03). "Up to
      // 20%" includes 20%, hence the tolerance; without it those cells move up.
      const e = 1e-9;
      const cls = p => p <= 15 + e ? 0 : p <= 20 + e ? 1 : p <= 25 + e ? 2 : p <= 35 + e ? 3 : p <= 100 + e ? 4 : 5;
      const classes = [0, 0, 0, 0, 0, 0];
      cells.filter(known).forEach(d => classes[cls(pct(d))]++);
      return { n: cells.length, grey: cells.filter(d => !known(d)).length, classes };
    }, band);
    await click('#devmode button[data-devmode="room"]');
    await page.waitForTimeout(2000);
    c = await chrome();
    let rr = await rawRoom(600);
    check('room: same internal view, its button active, the others not',
      c.view === 'height' && c.devActive && c.roomActive && !c.farActive && !c.heightActive,
      JSON.stringify({ view: c.view, room: c.roomActive, far: c.farActive, height: c.heightActive }));
    check('room: the 600 m band carries over', c.amenity.lrt && c.lrtChecked && c.drawn === rr.n,
      `drawn=${c.drawn} raw600=${rr.n}`);
    check('room: grey in band matches raw', c.grey === rr.grey, `rendered=${c.grey} raw=${rr.grey}`);
    await click('#amenity-lrt-on');  // untick: the class check wants the whole city
    await page.waitForTimeout(1500);
    c = await chrome();
    rr = await rawRoom(null);
    const ramp = await page.evaluate(() => [0, 1, 2, 3, 4, 5].map(i => heightRampAt(i).join()));
    const renderedByClass = ramp.map(k => c.byClass[k] || 0);
    check('room: each class\'s count matches raw built_far_known ÷ permitted_far_any at 15/20/25/35/100%',
      JSON.stringify(renderedByClass) === JSON.stringify(rr.classes),
      `rendered=${JSON.stringify(renderedByClass)} raw=${JSON.stringify(rr.classes)}`);
    check('room: grey count matches raw city-wide', c.grey === rr.grey, `rendered=${c.grey} raw=${rr.grey}`);
    check('room: the over-100% class is populated (precondition for its colour check)', rr.classes[5] > 0,
      `${rr.classes[5]}`);
    check('room: grey is a real minority', rr.grey / rr.n < 0.5, `${(100 * rr.grey / rr.n).toFixed(1)}%`);
    // A null built_far_known on otherwise-coloured land greys: "not known", never 0%.
    const nullBuilt = await page.evaluate(() => {
      const g = gridStore[100], c = g.columns;
      const layer = overlay._deck.props.layers.filter(Boolean).find(l => l.id === 'height-grid');
      const d = g.cells.find(d => d[c.scale_known_frac] >= 0.5 && d[c.permitted_far_any] > 0 &&
                                  d[c.built_far_known] == null);
      return d ? { fill: layer.props.getFillColor(d).join(), grey: tc(UNKNOWN_SCALE_COLOR).join(),
                   tip: tooltipFor({ object: d, layer: { id: 'height-grid' } }).html } : null;
    });
    check('room: a known-limit cell with no recorded floor area is grey, and its tooltip says why',
      !!nullBuilt && nullBuilt.fill === nullBuilt.grey && /No built floor area recorded/.test(nullBuilt.tip),
      JSON.stringify(nullBuilt));
    check('room: legend has six classes plus the grey row',
      c.legend.length === 7 && /Up to 15%/.test(c.legend[0]) && /Over 100%/.test(c.legend[5]) &&
      /Not known/.test(c.legend[6]) && /% of permitted floor area built/.test(c.legendLabel),
      JSON.stringify([c.legendLabel, ...c.legend]));
    check('room: title', /Floor Area Built vs Permitted/.test(c.title), c.title);
    check('room: blurb names the share, the room and the estimate',
      /share of what its zoning permits/.test(c.blurb) && /more room to build/.test(c.blurb) &&
      /our estimate/.test(c.blurb) && /the most it could be/.test(c.blurb), c.blurb);
    // BRB1: "citywide, most cells rest wholly on it". Citywide only: near stations
    // it can be under half (39% within 400 m of open or future LRT, 2026-12-30).
    // A pipeline change that enters more bylaw FARs can make the sentence false.
    const wholly = await page.evaluate(() => {
      const g = gridStore[100], k = g.columns;
      const known = g.cells.filter(d => d[k.scale_known_frac] >= 0.5 && d[k.permitted_far_any] > 0 &&
        d[k.built_far_known] != null);
      const est = known.filter(d => d[k.far_est_frac] >= 0.995).length;
      return { all: est / g.cells.length, coloured: est / known.length };
    });
    check('room: blurb says most cells rest wholly on the estimate, and the raw grid agrees',
      /citywide, most cells rest wholly on it\./.test(c.blurb) && wholly.all > 0.5 && wholly.coloured > 0.5,
      JSON.stringify(wholly));
    check('room: blurb within 400 characters', c.blurb.length <= 400, `${c.blurb.length}`);
    check('room: URL state', c.hash === 'view=development&mode=room', c.hash);
    await click('#amenity-lrt800-on');
    await page.waitForTimeout(1500);
    const hasFuture = await page.evaluate(() => gridStore[100].columns.dist_lrt_future_m >= 0);
    if (hasFuture) { await click('#amenity-future-on'); await page.waitForTimeout(1500); }
    c = await chrome();
    check('room: blurb within 400 characters at 800 m (future ticked when offered)', c.blurb.length <= 400,
      `${c.blurb.length}`);
    check('room: the band rides the URL', c.hash.startsWith('view=development&mode=room&amenity=lrt800'), c.hash);
    if (hasFuture) { await click('#amenity-future-on'); await page.waitForTimeout(500); }
    await click('#amenity-lrt800-on');
    await page.waitForTimeout(1000);
    // Tooltip numbers re-derived from the raw columns.
    const rtip = await page.evaluate(() => {
      const g = gridStore[100], c = g.columns, layer = { id: 'height-grid' };
      const ok = d => d[c.scale_known_frac] === 1 && d[c.permitted_far_any] > 0 && d[c.built_far_known] != null;
      const pick = f => { const d = g.cells.find(d => ok(d) && f(d)); return d && {
        html: tooltipFor({ object: d, layer }).html, b: d[c.built_far_known], p: d[c.permitted_far_any] }; };
      return { est: pick(d => d[c.far_est_frac] === 1), bylaw: pick(d => d[c.far_est_frac] === 0),
               over: pick(d => d[c.built_far_known] > d[c.permitted_far_any]),
               // Partly known: the one place built_far and built_far_known differ,
               // so the tooltip's numerator is only tested here.
               partial: (() => { const d = g.cells.find(d => d[c.scale_known_frac] >= 0.5 &&
                 d[c.scale_known_frac] < 1 && d[c.permitted_far_any] > 0 && d[c.built_far_known] != null &&
                 d[c.built_far] != null && d[c.built_far].toFixed(2) !== d[c.built_far_known].toFixed(2));
                 return d && { html: tooltipFor({ object: d, layer }).html, b: d[c.built_far_known],
                               p: d[c.permitted_far_any] }; })() };
    });
    const line = t => `Built ${t.b.toFixed(2)} of ${t.p.toFixed(2)} permitted (${Math.round(100 * t.b / t.p)}%)`;
    check('room tooltip: built of permitted with the share, from the raw columns, and the estimate line',
      !!rtip.est && rtip.est.html.includes(line(rtip.est)) && /estimated for 100%/.test(rtip.est.html),
      rtip.est && rtip.est.html);
    check('room tooltip: a bylaw-FAR cell carries no estimate line',
      !!rtip.bylaw && rtip.bylaw.html.includes(line(rtip.bylaw)) && !/estimated/i.test(rtip.bylaw.html),
      rtip.bylaw && rtip.bylaw.html);
    check('room tooltip: an over-100% cell prints its share past 100',
      !!rtip.over && rtip.over.html.includes(line(rtip.over)) && Math.round(100 * rtip.over.b / rtip.over.p) > 100,
      rtip.over && rtip.over.html);
    check('room tooltip: a partly-known cell divides built_far_known, not built_far',
      !!rtip.partial && rtip.partial.html.includes(line(rtip.partial)), rtip.partial && rtip.partial.html);
    // A shared link lands on the lens.
    const linked = await browser.newPage({ viewport: { width: 1280, height: 800 } });
    linked.on('pageerror', e => { errors.push(e.message); console.log('PAGE EXCEPTION:', e.message); });
    await linked.goto(url + '#view=development&mode=room&amenity=lrt', { waitUntil: 'networkidle', timeout: 30000 });
    await linked.waitForTimeout(6000);
    const ls = await linked.evaluate(() => ({ view: state.view, scale: state.scale, hash: urlHash(),
      active: document.querySelector('#devmode button.active')?.dataset.devmode }));
    check('room: a mode=room link opens Room to build with its band',
      ls.view === 'height' && ls.active === 'room' && ls.hash === 'view=development&mode=room&amenity=lrt',
      JSON.stringify(ls));
    await linked.close();
    await click('#devmode button[data-devmode="height"]');
    await page.waitForTimeout(1500);
    c = await chrome();
    check('room → height: height active again, height legend and URL',
      c.heightActive && !c.roomActive && /Height the zoning permits/.test(c.legendLabel) &&
      c.hash === 'view=development&mode=height', JSON.stringify({ label: c.legendLabel, hash: c.hash }));
    await click('#amenity-lrt-on');  // restore step 6's precondition (600 m on in height)
    await page.waitForTimeout(1000);
  }

  // 6. Infill must not inherit an LRT-800 band from Permitted height.
  await click('#amenity-lrt800-on');
  await page.waitForTimeout(1000);
  await click('#views button[data-view="development"]');
  await page.waitForTimeout(500);
  await click('#devmode button[data-devmode="infill"]');
  await page.waitForTimeout(3000);
  c = await chrome();
  check('infill: no 800 m row, and the 800 m state does not filter',
    !c.lrt800Row && !c.layers.includes('infill-amenity-grid') && c.amenity.lrt800,
    JSON.stringify({ row: c.lrt800Row, layers: c.layers, amenity: c.amenity }));
  check('infill: the link does not carry height\'s 800 m band', c.hash === 'view=development&mode=infill', c.hash);

  // 6b. The 600 m row is offered by BOTH views. Ticking it in Infill must not
  // filter Permitted height, nor turn on next to height's 800 m band.
  await click('#amenity-lrt-on');
  await page.waitForTimeout(1000);
  c = await chrome();
  check('infill: 600 m ticked there is Infill\'s own', c.infillAmenity.lrt && !c.amenity.lrt && c.amenity.lrt800,
    JSON.stringify({ infill: c.infillAmenity, height: c.amenity }));
  await click('#devmode button[data-devmode="height"]');
  await page.waitForTimeout(3000);
  c = await chrome();
  r = await raw(800);
  check('height again: only its own 800 m band is on (600 m box unticked)',
    c.lrt800Checked && !c.lrtChecked && c.hash === 'view=development&mode=height&amenity=lrt800',
    JSON.stringify({ lrt: c.lrtChecked, lrt800: c.lrt800Checked, hash: c.hash }));
  check('height again: drawn = the raw 800 m band, not 600 m', c.drawn === r.n, `drawn=${c.drawn} raw800=${r.n}`);
  await click('#amenity-lrt800-on');  // untick: step 7 expects no band
  await page.waitForTimeout(1000);

  // 7. Back to Housing built, then Uses: both unchanged by the move.
  await click('#devmode button[data-devmode="development"]');
  await page.waitForTimeout(3000);
  c = await chrome();
  check('back to housing built: development view, no amenity rows, Metric picker back',
    c.view === 'development' && !c.amenityShown && c.metricShown && c.hash.startsWith('view=development') &&
    !c.hash.includes('mode='), JSON.stringify({ view: c.view, hash: c.hash }));
  await click('#views button[data-view="uses"]');
  await page.waitForTimeout(3000);
  c = await chrome();
  check('uses: Land use only, zoning ground drawn, no lens row',
    c.view === 'uses' && c.layers.includes('zoning-ground') && !c.amenityShown && !c.modeShown,
    JSON.stringify(c.layers));

  // 8. A reader in Development before the 100 m grid lands. The idle warm
  // (warmGrid) usually wins the race, which is why steps 1-7 cannot see a
  // broken re-sync: hold the grid file back, enter Development first, and the
  // button must still appear when it lands.
  const slow = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  slow.on('pageerror', e => { errors.push(e.message); console.log('PAGE EXCEPTION:', e.message); });
  let release;
  const held = new Promise(res => { release = res; });
  await slow.route('**/data/value_grid.json*', async r => { await held; await r.continue(); });
  await slow.goto(url, { waitUntil: 'load', timeout: 30000 });
  await slow.waitForFunction(() => typeof state !== 'undefined' && !!state.data, null, { timeout: 30000 });
  await slow.$eval('#views button[data-view="development"]', b => b.click());
  await slow.waitForTimeout(2000);
  const heightBtnShown = () => slow.evaluate(() => getComputedStyle(
    document.querySelector('#devmode button[data-devmode="height"]')).display !== 'none');
  const before = await slow.evaluate(() => [state.view, !!gridStore[100]]);
  const btnBefore = await heightBtnShown();
  release();
  await slow.waitForTimeout(5000);
  const after = await slow.evaluate(() => [state.view, !!gridStore[100]]);
  check('late grid: Development entered before the grid landed (precondition)',
    before[0] === 'development' && !before[1] && !btnBefore, JSON.stringify({ before, btnBefore }));
  check('late grid: the height button appears once the grid lands, no click needed',
    after[1] && await heightBtnShown(), JSON.stringify({ after }));
  await slow.close();

  // 9. Five lenses wrap to two rows (Peter, S279), never clip: at phone and
  // desktop width every #devmode button is inside the row's box and hit-tests
  // as itself. ⚠️ This box has no web fonts, so labels read wider than on a
  // real device; the check is containment and clickability, not a line count.
  for (const vp of [{ width: 390, height: 844 }, { width: 1280, height: 800 }]) {
    const pg = await browser.newPage({ viewport: vp });
    pg.on('pageerror', e => { errors.push(e.message); console.log('PAGE EXCEPTION:', e.message); });
    await pg.goto(url + '#view=development', { waitUntil: 'networkidle', timeout: 30000 });
    await pg.waitForTimeout(6000);
    const res = await pg.evaluate(() => {
      document.getElementById('optpanel')?.classList.remove('folded');
      const row = document.getElementById('devmode');
      row.scrollIntoView({ block: 'center' });
      const rr = row.getBoundingClientRect();
      return [...row.querySelectorAll('button')].map(b => {
        const r = b.getBoundingClientRect();
        const top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        return { mode: b.dataset.devmode, shown: getComputedStyle(b).display !== 'none',
                 inside: r.left >= rr.left - 0.5 && r.right <= rr.right + 0.5 &&
                         r.top >= rr.top - 0.5 && r.bottom <= rr.bottom + 0.5 && r.width > 2,
                 hit: b === top || b.contains(top), top: Math.round(r.top) };
      });
    });
    const bad = res.filter(b => !(b.shown && b.inside && b.hit));
    check(`lens row at ${vp.width} px: all ${res.length} buttons shown, unclipped and clickable`,
      res.length === 5 && bad.length === 0, JSON.stringify(bad.length ? bad : res));
    await pg.close();
  }

  check('no page exceptions', errors.length === 0, errors.join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  console.log(`COMPLETE — ran ${pass + fail} checks`);
  await browser.close();
  process.exit(fail ? 1 : 0);
})();
