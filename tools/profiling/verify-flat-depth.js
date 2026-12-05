// Verify flat layers draw in layer order, not by depth test (T-129,
// 2026-12-04). Depth-tested, deck's per-layer polygon offset did not keep
// coplanar layers apart: on the all-flat height lens at z16.5 / 40° tilt / 37°
// rotation the plane hid 3.8% of the screen (38,965 px at 1280x800) in patches
// that moved with the rotation. Overlapping features inside ONE layer fought
// too (zoning, road segments). Rule: every flat layer drawn before the first
// extruded layer skips the depth test; extruded prisms keep it.
// `full` lenses (height, infill, uses, storm) exist on the full build only; on
// the public build they are skipped and the run ends PARTIAL:
//   node verify.js --serve <site> --page dev-build-full/index.html flat-depth
// Two checks per lens. The flag check covers every view. The pixel check runs
// where a fight was measured: the frame drawn as shipped and with those flat
// layers' depth test forced off must match. It proves the flag takes effect.
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`);
  ok ? pass++ : fail++;
}

const CENTER = [-113.50, 53.545];
// Drawn last and still depth-tested on purpose; on a flat lens nothing under
// it writes depth, so it always passes and cannot fight.
const DEPTH_OK = new Set(['reference-highway']);
// Measured after the fix: 0 px at each camera. A little room for SwiftShader.
const MAX_DIFF_PX = 50;

// cam: the worst camera the pre-fix A/B sweep found for that view (px differing
// then). No cam: no fight was measured, flag check only.
const LENSES = [
  { name: 'height', hash: 'view=development&mode=height', must: ['height-plane', 'height-grid'], full: true,
    cam: { zoom: 16.5, pitch: 40, bearing: 37 } },                   // 38,965 px
  { name: 'infill + LRT band', hash: 'view=development&mode=infill&amenity=lrt',
    must: ['infill-plane', 'infill-amenity-grid'], full: true, cam: { zoom: 16.5, pitch: 40, bearing: 37 } },
  { name: 'uses', hash: 'view=uses', must: ['zoning-ground'], full: true,
    cam: { zoom: 15, pitch: 60, bearing: -18 } },                    // 3,473 px
  { name: 'services roads', hash: 'view=services', must: ['roads-ground'],
    cam: { zoom: 12, pitch: 60, bearing: 37 } },                     // 1,458 px
  { name: 'uses prisms', hash: 'view=uses&prisms=1', must: ['zoning-ground', 'uses-res-prisms'], full: true },
  { name: 'services roads + storm', hash: 'view=services&on=roads,storm&colour=storm',
    must: ['svc-plane', 'roads-ground'], full: true },
  { name: 'development hood', hash: 'view=development&detail=hood', must: ['dev-plane'] },
  { name: 'development grid', hash: 'view=development', must: ['dev-neutral-plane', 'dev-grid-cells'] },
  { name: 'Glass', hash: 'view=money&detail=grid', must: ['glass-plane', 'glass-grid'] },
  { name: 'money', hash: 'view=money', must: ['metric-extrusion'] },
  { name: 'ratio', hash: 'view=ratio', must: ['roads-ground', 'ratio-extrusion'] },
];

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  const skipped = [];
  for (const lens of LENSES) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(`${url}#${lens.hash}`, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForFunction(() => {
      const el = document.getElementById('loading');
      return !el || el.hidden || getComputedStyle(el).display === 'none';
    }, null, { timeout: 60000 });
    if (lens.full && !(await page.evaluate(() => FULL_BUILD))) {
      skipped.push(lens.name); await page.close(); continue;
    }
    await page.waitForFunction(ids => {
      const have = new Set(buildLayers().map(l => l.id));
      return ids.every(id => have.has(id));
    }, lens.must, { timeout: 30000 }).catch(() => {});

    const layers = await page.evaluate(() => buildLayers().map(l => ({
      id: l.id, extruded: !!l.props.extruded,
      depthTest: (l.props.parameters || {}).depthTest,
    })));
    const ids = layers.map(l => l.id);
    const missing = lens.must.filter(id => !ids.includes(id));
    check(`${lens.name}: precondition — the flat layers under test are drawn`, !missing.length,
      missing.length ? `missing ${missing.join(', ')}; drawn ${ids.join(', ')}` : '');
    // Flat = not extruded and drawn before the first extruded layer.
    const k = layers.findIndex(l => l.extruded);
    const flat = layers.filter((l, i) => !l.extruded && (k < 0 || i < k)).map(l => l.id);
    const late = lens.must.filter(id => !flat.includes(id) && !layers.find(l => l.id === id && l.extruded));
    check(`${lens.name}: the flat layers under test draw before any prism`, !late.length, late.join(', '));
    const tested = layers.filter(l => flat.includes(l.id) && l.depthTest !== false && !DEPTH_OK.has(l.id))
      .map(l => l.id);
    check(`${lens.name}: every flat layer draws with depthTest:false`, !tested.length,
      tested.length ? `depth-tested: ${tested.join(', ')}` : '');
    if (!lens.cam) { check(`${lens.name}: no page errors`, !errors.length, errors.join(' | ')); await page.close(); continue; }
    const CAMERA = { center: CENTER, ...lens.cam };

    // Map pixels only: hide the HTML chrome.
    await page.addStyleTag({ content: 'body > *:not(#map){visibility:hidden !important} .maplibregl-ctrl{display:none}' });
    await page.evaluate(c => map.jumpTo(c), CAMERA);
    await page.waitForTimeout(2500);
    // A roads-ground frame takes 20-30 s under SwiftShader (z12/60°, measured
    // 2026-12-05); the 30 s default timed out at random.
    const shipped = await page.screenshot({ timeout: 120000 });
    await page.evaluate(() => {
      const ls = buildLayers(), k = ls.findIndex(l => l.props.extruded);
      overlay.setProps({ layers: ls.map((l, i) => !l.props.extruded && (k < 0 || i < k)
        ? l.clone({ parameters: { ...(l.props.parameters || {}), depthTest: false } }) : l) });
    });
    await page.waitForTimeout(2000);
    const ordered = await page.screenshot({ timeout: 120000 });
    await page.evaluate(() => overlay.setProps({ layers: buildLayers() }));

    const diff = await page.evaluate(async ([a, b]) => {
      const load = src => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = src; });
      const [ia, ib] = await Promise.all([load(a), load(b)]);
      const px = img => { const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
        const g = c.getContext('2d'); g.drawImage(img, 0, 0); return g.getImageData(0, 0, c.width, c.height).data; };
      const da = px(ia), db = px(ib);
      let n = 0;
      for (let i = 0; i < da.length; i += 4)
        if (Math.max(Math.abs(da[i] - db[i]), Math.abs(da[i + 1] - db[i + 1]), Math.abs(da[i + 2] - db[i + 2])) > 40) n++;
      return n;
    }, ['data:image/png;base64,' + shipped.toString('base64'), 'data:image/png;base64,' + ordered.toString('base64')]);
    check(`${lens.name}: depth test changes no pixel at z${CAMERA.zoom}/${CAMERA.pitch}°/${CAMERA.bearing}°`,
      diff <= MAX_DIFF_PX, `${diff} px differ (limit ${MAX_DIFF_PX})`);
    check(`${lens.name}: no page errors`, !errors.length, errors.join(' | '));
    await page.close();
  }
  await browser.close();
  if (skipped.length) console.log(`\nPARTIAL — ran ${pass + fail} checks; public build, skipped: ${skipped.join(', ')}`);
  console.log(`\n${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
