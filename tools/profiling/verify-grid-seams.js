// Verify the 100 m grids draw on their own lattice, with no holes at the cell
// corners (T-129 item 4, 2026-12-05). Both grid files bin in EPSG:3400, whose
// lattice is turned 1.214° clockwise of true north at the city centre
// (pyproj). GridCellLayer drew every cell axis-aligned from its SW corner,
// which left a hole at each corner: 9 px at z16, ~130 px at z18 in this
// script's window.
//   node verify.js --serve <site> --page dev-build-full/index.html grid-seams
// Two checks:
//  1. Props: every GridCellLayer in the views below carries the lattice
//     angle (radians), the turned offset and the nominal 100 m size (see
//     gridLattice for why not the 10-TM ground length). The expected angle
//     is pyproj's, written here, not read from the page.
//  2. Pixels: the Glass grid redrawn flat in one opaque colour, straight
//     down, over corners where all four cells exist. Any pixel near the
//     corner that is not that colour is a hole.
// The height and infill views exist on the full build only; on the public
// build they are skipped and the run ends PARTIAL.
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`);
  ok ? pass++ : fail++;
}

// pyproj at -113.49, 53.54 (2026-12-05): north axis at azimuth +1.2142°.
// deck's angle is counter-clockwise, so negative.
const ANGLE = -1.2142 * Math.PI / 180;
const CELL_M = 100;
const OFFSET = [Math.cos(ANGLE) - Math.sin(ANGLE), Math.sin(ANGLE) + Math.cos(ANGLE)];

const VIEWS = [
  { name: 'Glass', hash: 'view=money&detail=grid', must: ['glass-grid'] },
  { name: 'Glass institutional bands', hash: 'view=money&detail=grid',
    must: ['glass-inst-levied', 'glass-inst-cap'] },
  { name: 'development grid', hash: 'view=development', must: ['dev-grid-cells'] },
  { name: 'height', hash: 'view=development&mode=height', must: ['height-grid'], full: true },
  { name: 'infill + LRT band', hash: 'view=development&mode=infill&amenity=lrt',
    must: ['infill-amenity-grid'], full: true },
];
// The angle's hole shows from z15 and grows with zoom (master, 2026-12-05:
// 9 / ~130 / ~1,600 px per corner at z16 / z18 / z20).
const ZOOMS = [16, 18, 20];
const N_CORNERS = 4;
const MAX_HOLE_PX = 0;
const PROBE = [255, 0, 255];

async function open(browser, hash) {
  const page = await browser.newPage({ viewport: { width: 800, height: 600 } });
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto(`${url}#${hash}`, { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForFunction(() => {
    const el = document.getElementById('loading');
    return !el || el.hidden || getComputedStyle(el).display === 'none';
  }, null, { timeout: 60000 });
  return { page, errors };
}

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  const skipped = [];

  for (const v of VIEWS) {
    const { page, errors } = await open(browser, v.hash);
    if (v.full && !(await page.evaluate(() => FULL_BUILD))) {
      skipped.push(v.name); await page.close(); continue;
    }
    await page.waitForFunction(ids => {
      const have = new Set(buildLayers().map(l => l.id));
      return ids.every(id => have.has(id));
    }, v.must, { timeout: 30000 }).catch(() => {});
    const layers = await page.evaluate(ids => buildLayers().filter(l => ids.includes(l.id))
      .map(l => ({ id: l.id, cls: l.constructor.layerName, angle: l.props.angle,
                   offset: l.props.offset, cellSize: l.props.cellSize })), v.must);
    const missing = v.must.filter(id => !layers.find(l => l.id === id));
    check(`${v.name}: precondition — the grid layers are drawn`, !missing.length, missing.join(', '));
    for (const l of layers) {
      const bad = [];
      if (l.cls !== 'GridCellLayer') bad.push(`class ${l.cls}`);
      if (!(Math.abs(l.angle - ANGLE) < 1e-5)) bad.push(`angle ${l.angle} ≠ ${ANGLE.toFixed(6)} rad`);
      if (!(Array.isArray(l.offset) && Math.abs(l.offset[0] - OFFSET[0]) < 1e-5 &&
            Math.abs(l.offset[1] - OFFSET[1]) < 1e-5)) bad.push(`offset ${JSON.stringify(l.offset)}`);
      if (!(Math.abs(l.cellSize - CELL_M) < 0.002)) bad.push(`cellSize ${l.cellSize} ≠ ${CELL_M}`);
      check(`${v.name}: ${l.id} draws on the EPSG:3400 lattice`, !bad.length, bad.join('; '));
    }
    check(`${v.name}: no page errors`, !errors.length, errors.join(' | '));
    await page.close();
  }

  // --- pixels: holes at interior corners of the Glass grid ------------------
  const { page, errors } = await open(browser, 'view=money&detail=grid');
  await page.waitForFunction(() => buildLayers().some(l => l.id === 'glass-grid'),
    null, { timeout: 30000 }).catch(() => {});
  // Corners shared by four present cells, nearest the centre. Neighbours are
  // found by distance from the data alone (W, S and SW at 100 m, ±5 m), not
  // from the page's lattice code, so a wrong lattice cannot pick its own corners.
  const corners = await page.evaluate(n => {
    const cells = gridData.cells, M = 111319.49;
    const c0 = [-113.50, 53.545];
    const kx = M * Math.cos(c0[1] * Math.PI / 180);
    const near = cells.filter(d => Math.abs(d[0] - c0[0]) * kx < 2000 && Math.abs(d[1] - c0[1]) * M < 2000);
    const has = (d, ex, ny) => near.some(e =>
      Math.hypot((e[0] - d[0]) * kx - ex, (e[1] - d[1]) * M - ny) < 5);
    near.sort((a, b) => Math.hypot((a[0] - c0[0]) * kx, (a[1] - c0[1]) * M) -
                        Math.hypot((b[0] - c0[0]) * kx, (b[1] - c0[1]) * M));
    const out = [];
    for (const d of near) {
      if (has(d, -100, 0) && has(d, 0, -100) && has(d, -100, -100)) out.push([d[0], d[1]]);
      if (out.length >= n) break;
    }
    return out;
  }, N_CORNERS);
  check(`precondition — ${N_CORNERS} interior corners found near the centre`,
    corners.length === N_CORNERS, `${corners.length} found`);

  await page.addStyleTag({ content: 'body > *:not(#map){visibility:hidden !important} .maplibregl-ctrl{display:none}' });
  // The page rebuilds its layers after a camera move, on timers of its own,
  // so every later setProps is made to carry the probe layer instead.
  await page.evaluate(col => {
    const g = buildLayers().find(l => l.id === 'glass-grid');
    const probe = [g.clone({
      id: 'probe-grid', extruded: false, opacity: 1, material: false,
      getFillColor: [...col, 255], parameters: { depthTest: false },
      updateTriggers: { getFillColor: 'probe' },
    })];
    const set = overlay.setProps.bind(overlay);
    overlay.setProps = p => set({ ...p, layers: probe });
    overlay.setProps({});
  }, PROBE);
  const vp = page.viewportSize();
  for (const z of ZOOMS) {
    const mpp = 40075016.686 * Math.cos(53.54 * Math.PI / 180) / (512 * 2 ** z);
    const half = Math.min(40, Math.floor(0.4 * 100 / mpp)); // stay inside the four cells
    let holes = 0; const per = [];
    for (const c of corners) {
      await page.evaluate(([c, z]) => map.jumpTo({ center: c, zoom: z, pitch: 0, bearing: 0 }), [c, z]);
      await page.waitForTimeout(2000);
      const shot = await page.screenshot({ timeout: 120000, clip: {
        x: vp.width / 2 - half, y: vp.height / 2 - half, width: 2 * half, height: 2 * half } });
      const n = await page.evaluate(async ([src, col]) => {
        const img = await new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = src; });
        const cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height;
        const g = cv.getContext('2d'); g.drawImage(img, 0, 0);
        const d = g.getImageData(0, 0, cv.width, cv.height).data;
        let k = 0;
        for (let i = 0; i < d.length; i += 4)
          if (Math.max(Math.abs(d[i] - col[0]), Math.abs(d[i + 1] - col[1]), Math.abs(d[i + 2] - col[2])) > 60) k++;
        return k;
      }, ['data:image/png;base64,' + shot.toString('base64'), PROBE]);
      holes += n; per.push(n);
      if (process.env.SEAMS_DUMP) require('fs').writeFileSync(`${process.env.SEAMS_DUMP}/z${z}-${per.length}.png`, shot);
    }
    check(`Glass grid: no hole at ${corners.length} interior corners at z${z} (±${half} px)`,
      holes <= MAX_HOLE_PX, `${holes} px not cell-coloured [${per.join(', ')}]`);
  }
  check('pixel pass: no page errors', !errors.length, errors.join(' | '));
  await page.close();
  await browser.close();
  if (skipped.length) console.log(`\nPARTIAL — ran ${pass + fail} checks; public build, skipped: ${skipped.join(', ')}`);
  console.log(`\n${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
