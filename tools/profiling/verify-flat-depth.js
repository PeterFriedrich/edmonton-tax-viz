// Verify the flat lenses draw in layer order, not by depth test (T-129,
// 2026-12-04). Permitted height and Infill are all-flat: a plane, then grid
// cells on the same z=0 surface. Depth-tested, deck's per-layer polygon offset
// did not keep them apart, and at z16.5 / 40° tilt / 37° rotation the plane hid
// 3.8% of the screen (38,965 px at 1280x800) in patches that moved with the
// rotation. FULL BUILD ONLY (the lens row is):
//   node verify.js --serve <site> --page dev-build-full/index.html flat-depth
// Two checks per lens. The pixel one is the real one: the same frame drawn as
// shipped and with depth testing forced off everywhere must match, because on
// a flat lens depth can only ever decide a tie it gets wrong.
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`);
  ok ? pass++ : fail++;
}

// The worst camera the T-129 sweep found, before the fix.
const CAMERA = { center: [-113.50, 53.545], zoom: 16.5, pitch: 40, bearing: 37 };
// Drawn last over the flat data and still depth-tested on purpose; with nothing
// under it writing depth it always passes, so it cannot fight.
const DEPTH_OK = new Set(['reference-highway']);
// Measured after the fix: 0 px at this camera. A little room for SwiftShader.
const MAX_DIFF_PX = 50;

const LENSES = [
  { name: 'height', hash: 'view=development&mode=height', must: ['height-plane', 'height-grid'] },
  { name: 'infill + LRT band', hash: 'view=development&mode=infill&amenity=lrt',
    must: ['infill-plane', 'infill-amenity-grid'] },
];

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  for (const lens of LENSES) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(`${url}#${lens.hash}`, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForFunction(() => {
      const el = document.getElementById('loading');
      return !el || el.hidden || getComputedStyle(el).display === 'none';
    }, null, { timeout: 60000 });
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
    const extruded = layers.filter(l => l.extruded).map(l => l.id);
    check(`${lens.name}: nothing is extruded (the lens is flat)`, !extruded.length, extruded.join(', '));
    const tested = layers.filter(l => l.depthTest !== false && !DEPTH_OK.has(l.id)).map(l => l.id);
    check(`${lens.name}: every flat layer draws with depthTest:false`, !tested.length,
      tested.length ? `depth-tested: ${tested.join(', ')}` : '');

    // Map pixels only: hide the HTML chrome.
    await page.addStyleTag({ content: 'body > *:not(#map){visibility:hidden !important} .maplibregl-ctrl{display:none}' });
    await page.evaluate(c => map.jumpTo(c), CAMERA);
    await page.waitForTimeout(2500);
    const shipped = await page.screenshot();
    await page.evaluate(() => overlay.setProps({ layers: buildLayers().map(l =>
      l.clone({ parameters: { ...(l.props.parameters || {}), depthTest: false } })) }));
    await page.waitForTimeout(2000);
    const ordered = await page.screenshot();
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
  console.log(`\n${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
