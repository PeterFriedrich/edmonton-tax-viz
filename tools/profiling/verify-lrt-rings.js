// Verify when the LRT station rings, their track and their legend row draw
// (T-128). The gate is `lrtRingsDrawn()`: an LRT band offered by the view
// (Infill: lrt; Permitted height / floor area / room: lrt, lrt800) AND the
// "Show stations on the map" box (`rings=0` unticks it). Future-station rings
// draw only with "Count stations under construction" (`future=1`).
// Full build only (both lenses are `full`); the public build ends PARTIAL:
//   node verify.js --serve <site> --page dev-build-full/index.html lrt-rings
// Each "none" case first loads the station and line data, so an absent ring
// means the gate said no, not that the fetch had not landed yet.
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`);
  ok ? pass++ : fail++;
}

const OPEN = ['lrt-track', 'lrt-open-halo', 'lrt-open-ring'];
const FUTURE = ['lrt-future-halo', 'lrt-future-ring'];
const CASES = [
  { name: 'height + lrt', hash: 'view=development&mode=height&amenity=lrt', want: OPEN, not: FUTURE },
  { name: 'height + lrt800', hash: 'view=development&mode=height&amenity=lrt800', want: OPEN, not: FUTURE },
  { name: 'height + lrt + future', hash: 'view=development&mode=height&amenity=lrt&future=1',
    want: [...OPEN, ...FUTURE], future: true },
  { name: 'floor area + lrt', hash: 'view=development&mode=floorarea&amenity=lrt', want: OPEN },
  { name: 'infill + lrt,school', hash: 'view=development&mode=infill&amenity=lrt,school', want: OPEN },
  { name: 'height, no band', hash: 'view=development&mode=height', want: [] },
  { name: 'infill + school only', hash: 'view=development&mode=infill&amenity=school', want: [] },
  { name: 'height + lrt + rings=0', hash: 'view=development&mode=height&amenity=lrt&rings=0', want: [],
    tick: true },
  { name: 'height + lrt + future + rings=0',
    hash: 'view=development&mode=height&amenity=lrt&future=1&rings=0', want: [] },
  { name: 'infill + lrt + rings=0', hash: 'view=development&mode=infill&amenity=lrt&rings=0', want: [] },
];

const lrtIds = () => buildLayers().map(l => l.id).filter(id => id.startsWith('lrt-'));
const legendRings = () => document.querySelectorAll('#legend .sw.ring').length;

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  let skipped = false;
  for (const c of CASES) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(`${url}#${c.hash}`, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForFunction(() => {
      const el = document.getElementById('loading');
      return !el || el.hidden || getComputedStyle(el).display === 'none';
    }, null, { timeout: 60000 });
    if (!(await page.evaluate(() => FULL_BUILD))) { skipped = true; await page.close(); break; }
    // The rings wait on the grid (amenityOfferable) and on their own fetches.
    await page.waitForFunction(() => !!gridData, null, { timeout: 60000 }).catch(() => {});
    const loaded = await page.evaluate(async () => {
      ensureLrtStations(); ensureLrtLines();
      await lrtStationsFetch; await lrtLinesFetch;
      return !!lrtStationsData && !!lrtLinesData;
    });
    check(`${c.name}: precondition — station and line data loaded`, loaded);
    if (c.future) check(`${c.name}: precondition — future modifier on`, await page.evaluate(() => lrtFuture()));
    if (c.want.length) {
      await page.waitForFunction(ids => {
        const have = new Set(buildLayers().map(l => l.id));
        return ids.every(id => have.has(id));
      }, c.want, { timeout: 30000 }).catch(() => {});
    }
    // buildLayers() is what the gate returns; the overlay is what reached deck.
    const built = await page.evaluate(lrtIds);
    const drawn = await page.evaluate(() =>
      (overlay._props.layers || []).flat(Infinity).filter(Boolean).map(l => l.id).filter(id => id.startsWith('lrt-')));
    const missing = c.want.filter(id => !built.includes(id));
    const extra = c.want.length ? (c.not || []).filter(id => built.includes(id)) : built;
    check(`${c.name}: ring layers ${c.want.length ? 'built' : 'absent'}`, !missing.length && !extra.length,
      `built=[${built}]${missing.length ? ' missing=' + missing : ''}${extra.length ? ' unexpected=' + extra : ''}`);
    check(`${c.name}: overlay carries the same lrt layers`, drawn.slice().sort().join() === built.slice().sort().join(),
      `overlay=[${drawn}]`);
    const sw = await page.evaluate(legendRings);
    check(`${c.name}: legend ring keys ${c.want.length ? 'shown' : 'absent'}`, c.want.length ? sw > 0 : sw === 0,
      `${sw} .sw.ring`);
    if (c.tick) {
      // The UI path back: ticking the box redraws the rings and their keys.
      const box = await page.evaluate(() => document.getElementById('amenity-rings-on').checked);
      check(`${c.name}: the box reads unticked`, box === false);
      await page.check('#amenity-rings-on');
      await page.waitForFunction(ids => {
        const have = new Set(buildLayers().map(l => l.id));
        return ids.every(id => have.has(id));
      }, OPEN, { timeout: 30000 }).catch(() => {});
      const after = await page.evaluate(lrtIds);
      check(`${c.name}: ticking the box draws the rings`, OPEN.every(id => after.includes(id)), `built=[${after}]`);
      check(`${c.name}: ticking the box shows the legend keys`, (await page.evaluate(legendRings)) > 0);
      check(`${c.name}: hash drops rings=0`, !(await page.evaluate(() => location.hash)).includes('rings=0'));
    }
    check(`${c.name}: no page errors`, !errors.length, errors.join(' | '));
    await page.close();
  }
  await browser.close();
  if (skipped) {
    console.log(`PARTIAL: not the full build; ring lenses skipped. ${pass} passed, ${fail} failed`);
  } else {
    console.log(fail ? `${fail} FAILED, ${pass} passed` : `ALL CHECKS PASSED (${pass})`);
  }
  process.exit(fail ? 1 : 0);
})();
