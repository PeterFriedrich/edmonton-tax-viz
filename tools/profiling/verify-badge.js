// Verify the work-in-progress badge (T-24, light-mode audit F3) keeps clear of
// the map chrome. build_site.py injects it, so it exists only in a BUILT tree:
//   node tools/profiling/verify.js --serve <_site> badge
//   node tools/profiling/verify.js --serve <_site> --page dev-build-full/index.html badge
//
// The load-bearing claims:
//   1. Phones (<= 640 px): the badge shows its SHORT label, sits clear of every
//      visible box in #botleft (legend, Center and rotate buttons), the three
//      bottom-right pods and the MapLibre attribution, and stays on screen. At
//      bottom-centre it covered the legend's last line in every view.
//   2. Phones: it stacks BELOW the bottom sheets (z 4) and the opened pods (z 5),
//      so an open sheet or menu covers the badge, not the reverse.
//   3. Desktop: the long label, bottom-centre, clear of the legend and the
//      attribution (the 2026-08-28 claim this file used to state in a comment).
//   4. Tablets (641-900 px, T-125): the SHORT label, still bottom-centre, clear
//      of the boxed legend. The long one clipped its last line there.
//   5. The grid-loading toast (#gridbusy, forced on) clears the badge and every
//      #botleft box on tablets and desktop. Bottom-centre, it sat under the badge
//      at every width, and on a tablet over the legend's last line (T-125).
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

const ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
              '--ignore-gpu-blocklist', '--enable-webgl'];
const PHONES = [[360, 780], [390, 844]];
const DESKTOP = [1280, 800];
const TABLETS = [[641, 900], [700, 900], [844, 390]];

(async () => {
  let fail = 0, ran = 0;
  const check = (name, cond, extra) => {
    ran++;
    console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${extra ? '  ' + extra : ''}`);
    if (!cond) fail++;
  };

  const measure = () => {
    const vis = el => {
      if (!el) return null;
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      return cs.display === 'none' || cs.visibility === 'hidden' || !r.width || !r.height ? null : r;
    };
    const b = document.getElementById('wip-badge');
    if (!b) return null;
    const box = r => r && { l: r.left, t: r.top, r: r.right, b: r.bottom };
    const others = {};
    // Leaf-level boxes only: #botleft's own wrapper spans the gaps between its
    // children, so testing the wrapper would forbid space nothing occupies.
    document.querySelectorAll('#botleft *').forEach((el, i) => {
      if (el.children.length) return;
      const r = vis(el);
      if (r) others[`botleft>${el.id || el.className || el.tagName}#${i}`] = box(r);
    });
    for (const id of ['share', 'about', 'a11y']) {
      const r = vis(document.getElementById(id));
      if (r) others[id] = box(r);
    }
    const attrib = vis(document.querySelector('.maplibregl-ctrl-bottom-right .maplibregl-ctrl'));
    if (attrib) others.attribution = box(attrib);
    const long = vis(b.querySelector('.wip-long')), short = vis(b.querySelector('.wip-short'));
    return { badge: box(vis(b)), others, long: !!long, short: !!short,
             text: (long || short) ? (long ? b.querySelector('.wip-long') : b.querySelector('.wip-short')).textContent : '',
             z: getComputedStyle(b).zIndex, w: innerWidth, h: innerHeight,
             views: [...document.querySelectorAll('#views [data-view]')].filter(v => vis(v)).map(v => v.dataset.view) };
  };
  const overlap = (a, b) => a.l < b.r && b.l < a.r && a.t < b.b && b.t < a.b;
  // A missing or hidden badge must print a FAIL, not crash on a null box.
  const hits = m => m && m.badge ? Object.entries(m.others).filter(([, o]) => overlap(m.badge, o)).map(([k]) => k) : ['(no badge)'];

  // Shows the toast the way a grid fetch does, then lists what it overlaps.
  const toastHits = page => page.evaluate(() => {
    showGridBusy(100);
    const vis = el => {
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      return cs.display === 'none' || cs.visibility === 'hidden' || !r.width || !r.height ? null : r;
    };
    const t = vis(document.getElementById('gridbusy'));
    if (!t) return ['(toast not shown)'];
    const over = r => r && t.left < r.right && r.left < t.right && t.top < r.bottom && r.top < t.bottom;
    const out = [];
    if (over(vis(document.getElementById('wip-badge')))) out.push('wip-badge');
    document.querySelectorAll('#botleft *').forEach((el, i) => {
      if (!el.children.length && over(vis(el))) out.push(`botleft>${el.id || el.tagName}#${i}`);
    });
    hideGridBusy();
    return out;
  });

  const browser = await chromium.launch({ args: ARGS });
  const open = async (w, h, view) => {
    const touch = w < 641;
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch });
    const page = await ctx.newPage();
    await page.goto(`${url}#view=${view}`, { waitUntil: 'networkidle', timeout: 90000 });
    await page.waitForFunction(() => {
      const el = document.getElementById('loading');
      return !el || el.hidden || getComputedStyle(el).display === 'none';
    }, null, { timeout: 90000 });
    await page.waitForTimeout(800);
    return { ctx, page };
  };

  try {
    // Refuse a raw web/ tree in the runner's skip form: there is no badge to check.
    const probe = await open(...DESKTOP, 'money');
    const first = await probe.page.evaluate(measure);
    await probe.ctx.close();
    if (!first) {
      console.log('FAIL  PARTIAL — ran 0 checks: no #wip-badge (raw web/? serve a build_site.py tree)');
      process.exit(1);
    }

    // Every view this build offers: the bottom-left cluster's height differs per
    // view (legend lines, checkboxes), and the specialist build offers more.
    const VIEWS = first.views;
    for (const [w, h] of PHONES) for (const view of VIEWS) {
      const { ctx, page } = await open(w, h, view);
      const m = await page.evaluate(measure);
      const tag = `${w}x${h} ${view}`;
      check(`${tag}: badge shows the short label only`, m && m.badge && m.short && !m.long, m && m.text);
      check(`${tag}: badge clears the legend, buttons, pods and attribution`, !hits(m).length,
            hits(m).join(', '));
      check(`${tag}: badge is on screen`, m && m.badge && m.badge.l >= 0 && m.badge.r <= m.w && m.badge.t >= 0 && m.badge.b <= m.h,
            JSON.stringify(m.badge));
      // Every sheet/card that opens over the bottom band, and the opened About pod.
      const zs = await page.evaluate(() => {
        const out = {};
        for (const id of ['budget', 'temporal', 'peek']) {
          const e = document.getElementById(id);
          if (e) out[id] = Number(getComputedStyle(e).zIndex);
        }
        const a = document.getElementById('about');
        if (a) { a.classList.add('open'); out['about.open'] = Number(getComputedStyle(a).zIndex); a.classList.remove('open'); }
        return out;
      });
      const zbad = Object.entries(zs).filter(([, z]) => !(Number(m && m.z) < z)).map(([k]) => k);
      check(`${tag}: badge stacks below the bottom sheets and opened pods`,
            m && Number(m.z) < 4 && Object.keys(zs).length >= 3 && !zbad.length, `badge z ${m && m.z}, ${JSON.stringify(zs)}`);
      await ctx.close();
    }

    for (const view of VIEWS) {
      const { ctx, page } = await open(...DESKTOP, view);
      const m = await page.evaluate(measure);
      const tag = `${DESKTOP.join('x')} ${view}`;
      check(`${tag}: badge shows the long label only`, m && m.badge && m.long && !m.short, m && m.text);
      check(`${tag}: badge is bottom-centre`, m && m.badge && Math.abs((m.badge.l + m.badge.r) / 2 - m.w / 2) <= 2 && m.h - m.badge.b <= 12,
            JSON.stringify(m.badge));
      check(`${tag}: badge clears the legend, buttons, pods and attribution`, !hits(m).length,
            hits(m).join(', '));
      check(`${tag}: grid toast clears the badge and the bottom-left stack`, !(await toastHits(page)).length,
            (await toastHits(page)).join(', '));
      await ctx.close();
    }

    for (const [w, h] of TABLETS) for (const view of VIEWS) {
      const { ctx, page } = await open(w, h, view);
      const m = await page.evaluate(measure);
      const tag = `${w}x${h} ${view}`;
      check(`${tag}: badge shows the short label only`, m && m.badge && m.short && !m.long, m && m.text);
      check(`${tag}: badge is bottom-centre`, m && m.badge && Math.abs((m.badge.l + m.badge.r) / 2 - m.w / 2) <= 2 && m.h - m.badge.b <= 12,
            JSON.stringify(m && m.badge));
      check(`${tag}: badge clears the legend, buttons, pods and attribution`, !hits(m).length,
            hits(m).join(', '));
      check(`${tag}: grid toast clears the badge and the bottom-left stack`, !(await toastHits(page)).length,
            (await toastHits(page)).join(', '));
      await ctx.close();
    }
  } finally {
    await browser.close();
  }
  console.log(fail ? `${fail} of ${ran} checks FAILED` : `ALL CHECKS PASSED (${ran})`);
  process.exit(fail ? 1 : 0);
})();
