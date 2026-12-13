// Hit-test guard for the control chrome (added 2026-07-24 after the #84
// foldable-Options refactor shipped Detail/Denominator unclickable: #layers
// carries class="panel" (pointer-events:none) and got dropped from the flip
// list, so its buttons fell through to #opt-body).
//
// The functional verifies (verify-money-denom, verify-development, …) drive
// controls with page.$eval(sel, b => b.click()) — a direct JS .click() that
// bypasses pointer-events AND z-order, so they can't catch a control that is
// visible but not actually clickable. This script does the opposite: for every
// view, it unfolds the Options panel and asserts each *visible* control button
// hit-tests as itself — the topmost element at its centre is the button (or a
// child), and its computed pointer-events isn't "none". That is exactly what a
// real mouse needs, and exactly what the #84 regression broke.
//
// The default-state pass only sees what each view shows as it opens, at one
// desktop size. Two passes at the end (2026-12-13) cover the rest: a WALK that
// clicks every control once and hit-tests whatever that reveals (Change's
// window, Infill's amenity rows, a service's colour radios, the grid's 50 m
// button), and a PHONE pass at 390x844 on a fresh page.
//   node verify-controls-clickable.js <url>
// Falsifier: FALSIFY_CSS='<css>' injects a stylesheet after load, e.g.
//   FALSIFY_CSS='#devwindow button{pointer-events:none}'  -> only the walk reds
//   FALSIFY_CSS='@media (max-width:640px){#views button{pointer-events:none}}'
//                                                         -> only the phone pass reds
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);
const FALSIFY_CSS = process.env.FALSIFY_CSS;

// Every button that is genuinely on screen: laid out, non-zero, inside the
// viewport, and with no display:none ancestor. Returns the ones a mouse could
// NOT actuate (blocked by an overlay or pointer-events:none), and how many were
// tested and skipped off-screen, so a pass that tested nothing can't read green.
const hitTest = () => {
  const vw = innerWidth, vh = innerHeight;
  const blocked = [];
  let tested = 0, offscreen = 0;
  const buttons = [
    // buttons + form controls: the services checkboxes/radios and the prism
    // slider live in #layers too, so they'd break the same way.
    ...document.querySelectorAll('#controls button, #controls input'),
    document.getElementById('a11y-btn'), // Display popover trigger (bottom-right)
    document.getElementById('share-btn'), // Copy link (top of the bottom-right stack)
  ].filter(Boolean);
  for (const el of buttons) {
    if (getComputedStyle(el).display === 'none') continue;
    // display:none anywhere up the chain?
    let hidden = false;
    for (let n = el; n; n = n.parentElement)
      if (n.nodeType === 1 && getComputedStyle(n).display === 'none') { hidden = true; break; }
    if (hidden) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    if (cx < 0 || cy < 0 || cx > vw || cy > vh) { offscreen++; continue; }
    tested++;
    const top = document.elementFromPoint(cx, cy);
    const pe = getComputedStyle(el).pointerEvents;
    const hit = el.contains(top) || top === el;
    if (!hit || pe === 'none') {
      blocked.push({
        label: (el.id ? '#' + el.id : '') +
               (el.dataset && Object.keys(el.dataset)[0]
                 ? `[${Object.keys(el.dataset)[0]}=${el.dataset[Object.keys(el.dataset)[0]]}]` : '') +
               (el.closest('[data-service]') && el.tagName === 'INPUT'
                 ? `${el.closest('[data-service]').dataset.service}/${el.type}` : '') +
               ' “' + (el.textContent || '').trim().slice(0, 24) + '”',
        pointerEvents: pe,
        blockedBy: top ? (top.tagName + (top.id ? '#' + top.id : '')) : null,
      });
    }
  }
  return { blocked, tested, offscreen };
};

// The walk skips what isn't a mode: the fold (would hide the rest), the panels
// that open over the map, and the slider. Identity as in verify-url-state.js.
const WALK_SKIP = '#views *, #opt-fold, #hoodmode-btn, #budget-btn, #prism-opacity, input[type="range"]';
const IDENT = `el => el.closest('[id]').id + '|' + (el.id || JSON.stringify(
  Object.fromEntries(Object.entries(el.dataset).filter(([k]) => k !== 'tok')))
  + (el.closest('[data-service]') ? el.closest('[data-service]').dataset.service + '/' + el.type : ''))`;

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  page.on('pageerror', e => console.log('PAGE EXCEPTION:', e.message));
  page.on('console', m => { if (m.type() === 'error') console.log('PAGE ERROR:', m.text()); });
  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  if (FALSIFY_CSS) await page.addStyleTag({ content: FALSIFY_CSS });
  await page.waitForTimeout(4000);

  let fail = 0;
  const check = (name, cond, extra) => {
    console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${extra ? '  ' + extra : ''}`);
    if (!cond) fail++;
  };

  // The views actually offered in this build (public build hides some).
  const views = await page.$$eval('#views button', bs =>
    bs.filter(b => getComputedStyle(b).display !== 'none').map(b => b.dataset.view));
  console.log('views offered  :', views.join(', '));

  for (const view of views) {
    await page.$eval(`#views button[data-view="${view}"]`, b => b.click());
    await page.waitForTimeout(1200);
    // Unfold the Options panel so its body is laid out (default is folded on
    // mobile; on desktop it's open, but force it either way).
    await page.evaluate(() => document.getElementById('optpanel').classList.remove('folded'));
    await page.waitForTimeout(150);

    const { blocked } = await page.evaluate(hitTest);
    check(`[${view}] all visible controls hit-test as themselves`,
      blocked.length === 0,
      blocked.length ? '\n    ' + blocked.map(b => JSON.stringify(b)).join('\n    ') : '');
  }

  // --- double-tap zoom on the controls --------------------------------------
  // iOS Safari keeps double-tap-to-zoom on a device-width viewport, so tapping
  // a control twice quickly — the natural way to rotate further — zoomed the
  // page. `touch-action: manipulation` on the chrome roots kills only that
  // gesture. Headless Chromium cannot reproduce the iOS behaviour, so what is
  // asserted here is the mechanism: the property actually lands on every
  // control (touch-action resolves against ancestors, so a control outside all
  // three roots would silently miss out), and the MAP does NOT inherit it,
  // since double-tap zoom is the standard gesture there and must survive.
  const ta = await page.evaluate(() => {
    // Every control, not just the ones visible in the current view — a pod
    // that is hidden here shows in another, and would carry the bug with it.
    const ctrls = [...document.querySelectorAll('button, input')];
    const bad = ctrls.filter(el => {
      const v = getComputedStyle(el).touchAction;
      return v !== 'manipulation' && v !== 'none';
    }).map(el => (el.id || el.tagName) + ' “' +
                 (el.textContent || '').trim().slice(0, 20) + '”');
    const canvas = document.querySelector('#map canvas');
    return {
      total: ctrls.length, bad,
      map: getComputedStyle(document.getElementById('map')).touchAction,
      canvas: canvas ? getComputedStyle(canvas).touchAction : null,
    };
  });
  check('every control suppresses double-tap zoom (hidden ones too)',
        ta.bad.length === 0, `${ta.total - ta.bad.length}/${ta.total}` +
        (ta.bad.length ? ' — ' + JSON.stringify(ta.bad) : ''));
  check('the map keeps its own double-tap zoom gesture',
        ta.map !== 'manipulation', `#map touch-action: ${ta.map}`);

  // Between the phone seam and ~900px the top-right control column used to run
  // into the top-left title, mill rates and search/? buttons (light-mode audit
  // F2). syncControlsTop drops the column below them; no control box may
  // intersect any of them, in any view, at the widths in that band.
  for (const width of [641, 720, 800, 900]) {
    await page.setViewportSize({ width, height: 900 });
    for (const view of views) {
      await page.$eval(`#views button[data-view="${view}"]`, b => b.click());
      // Polled, not a fixed wait: the column follows the title through a
      // ResizeObserver, which waits for a frame, and a view switch's frames
      // are slow under software GL (a 2.5s wait was still stale on 1 of 16).
      // A layout that never clears fails at the timeout with the overlaps.
      const hitsNow = () => {
        const box = el => { const r = el && el.getBoundingClientRect(); return r && r.height ? r : null; };
        const meet = (a, b) => a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom;
        const left = ['title', 'millrates', 'search', 'guide-btn']
          .map(id => [id, box(document.getElementById(id))]).filter(([, r]) => r);
        const out = [];
        for (const c of document.getElementById('controls').children) {
          const r = box(c);
          if (r) for (const [id, l] of left) if (meet(r, l)) out.push(`${c.id}×${id}`);
        }
        return out;
      };
      await page.waitForTimeout(600);
      await page.waitForFunction(`(${hitsNow})().length === 0`, null, { timeout: 8000 }).catch(() => {});
      const hits = await page.evaluate(hitsNow);
      check(`${width}px ${view}: the control column clears the title column`,
            hits.length === 0, hits.join(' '));
    }
  }

  // --- walk: every control once, hit-testing what each click reveals --------
  // JS .click() to actuate (the house convention: no ~4 s stability wait per
  // click under software GL); the hit-test after each click is the assertion.
  // A control is walked once across all views, not once per view: leaving a
  // grid page costs 10–25 s here (verify-url-state.js).
  await page.setViewportSize({ width: 1280, height: 800 });
  const walked = new Set();
  for (const view of views) {
    await page.$eval(`#views button[data-view="${view}"]`, b => b.click());
    await page.waitForTimeout(1200);
    await page.evaluate(() => document.getElementById('optpanel').classList.remove('folded'));
    const found = [];
    let clicks = 0;
    for (; clicks < 80; clicks++) {
      const key = await page.evaluate(([skip, ident, done]) => {
        const id = eval(ident);
        const el = [...document.querySelectorAll('#controls button, #controls input')]
          .find(el => !el.matches(skip) && el.checkVisibility() && !done.includes(id(el)));
        if (!el) return null;
        el.click();
        return id(el);
      }, [WALK_SKIP, IDENT, [...walked]]);
      if (key === null) break;
      walked.add(key);
      await page.waitForTimeout(800);
      const { blocked } = await page.evaluate(hitTest);
      for (const b of blocked) found.push(`after ${key}: ${JSON.stringify(b)}`);
    }
    check(`[${view}] walk: controls revealed by ${clicks} click(s) hit-test as themselves`,
      found.length === 0 && clicks < 80,
      (clicks >= 80 ? 'walk hit its 80-click cap ' : '') +
      (found.length ? '\n    ' + [...new Set(found)].join('\n    ') : ''));
  }
  check('walk clicked at least one control', walked.size > 0, `${walked.size} controls walked`);

  // --- phone: the default-state pass again at 390x844, on a fresh page -------
  // Fresh, because the Options fold and the phone layout are set at load.
  const phone = await browser.newPage({ viewport: { width: 390, height: 844 } });
  phone.on('pageerror', e => console.log('PAGE EXCEPTION (phone):', e.message));
  await phone.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  if (FALSIFY_CSS) await phone.addStyleTag({ content: FALSIFY_CSS });
  await phone.waitForTimeout(4000);
  for (const view of views) {
    await phone.$eval(`#views button[data-view="${view}"]`, b => b.click());
    await phone.waitForTimeout(1200);
    await phone.evaluate(() => document.getElementById('optpanel').classList.remove('folded'));
    await phone.waitForTimeout(150);
    const { blocked, tested, offscreen } = await phone.evaluate(hitTest);
    check(`390px [${view}] all visible controls hit-test as themselves`,
      blocked.length === 0 && tested > 0,
      `${tested} tested, ${offscreen} off-screen` +
      (blocked.length ? '\n    ' + blocked.map(b => JSON.stringify(b)).join('\n    ') : ''));
  }

  console.log(fail ? `\n${fail} CHECK(S) FAILED` : '\nALL CHECKS PASSED');
  await browser.close();
  process.exit(fail ? 1 : 0);
})();
