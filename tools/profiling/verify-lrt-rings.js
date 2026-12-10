// Verify when the LRT station rings, their track and their legend row draw
// (T-128). The gate is `lrtRingsDrawn()`: an LRT band offered by the view
// (Infill: lrt; Permitted height / floor area / room: lrt, lrt800) AND the
// "Show stations on the map" box (`rings=0` unticks it). Future-station rings
// draw only with "Count stations under construction" (`future=1`).
// Full build only (both lenses are `full`); the public build ends PARTIAL:
//   node verify.js --serve <site> --page dev-build-full/index.html lrt-rings
// An "absent" result only counts once the preconditions hold: the hash has been
// restored, the lens named is the one drawing, the band reads on or off as the
// case says, and the station and line data have loaded. Otherwise no ring
// could mean the restore or the fetch had not happened yet.
// The legend keys wait for the station data: the "stations 404" case serves a
// failed fetch and expects no rings and no keys, with the line data loaded.
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`);
  ok ? pass++ : fail++;
}

const OPEN = ['lrt-track', 'lrt-open-halo', 'lrt-open-ring'];
const FUTURE = ['lrt-future-halo', 'lrt-future-ring'];
const H = 'view=development&mode=';
// lens: what draws (scaleLens(), or "infill"). band: lrtRingsOn(). box: state.lrtRings.
const CASES = [
  { name: 'height + lrt', hash: H + 'height&amenity=lrt', lens: 'height', band: true, want: OPEN },
  { name: 'height + lrt800', hash: H + 'height&amenity=lrt800', lens: 'height', band: true, want: OPEN },
  { name: 'height + lrt + future', hash: H + 'height&amenity=lrt&future=1', lens: 'height', band: true,
    want: [...OPEN, ...FUTURE], future: true },
  { name: 'floor area + lrt', hash: H + 'floorarea&amenity=lrt', lens: 'floorarea', band: true, want: OPEN },
  { name: 'room + lrt800', hash: H + 'room&amenity=lrt800', lens: 'room', band: true, want: OPEN },
  { name: 'infill + lrt,school', hash: H + 'infill&amenity=lrt,school', lens: 'infill', band: true, want: OPEN },
  { name: 'height, no band', hash: H + 'height', lens: 'height', band: false, want: [] },
  { name: 'infill + school only', hash: H + 'infill&amenity=school', lens: 'infill', band: false, want: [] },
  { name: 'height + lrt + rings=0', hash: H + 'height&amenity=lrt&rings=0', lens: 'height', band: true,
    box: false, want: [], tick: true },
  { name: 'height + lrt + future + rings=0', hash: H + 'height&amenity=lrt&future=1&rings=0', lens: 'height',
    band: true, box: false, future: true, want: [] },
  { name: 'infill + lrt + rings=0', hash: H + 'infill&amenity=lrt&rings=0', lens: 'infill', band: true,
    box: false, want: [] },
  { name: 'height + lrt, stations 404', hash: H + 'height&amenity=lrt', lens: 'height', band: true,
    want: [], stations404: true },
];

const lrtIds = () => buildLayers().map(l => l.id).filter(id => id.startsWith('lrt-'));
const legendRings = () => document.querySelectorAll('#legend .sw.ring').length;
const waitIds = (page, ids) => page.waitForFunction(ids => {
  const have = new Set(buildLayers().map(l => l.id));
  return ids.every(id => have.has(id));
}, ids, { timeout: 30000 }).catch(() => {});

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
    if (c.stations404) await page.route('**/lrt_stations.json', r => r.fulfill({ status: 404, body: '' }));
    await page.goto(`${url}#${c.hash}`, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForFunction(() => {
      const el = document.getElementById('loading');
      return !el || el.hidden || getComputedStyle(el).display === 'none';
    }, null, { timeout: 60000 });
    if (!(await page.evaluate(() => FULL_BUILD))) { skipped = true; await page.close(); break; }
    // restoreFromHash() clears the hash in its finally, after every tick.
    const restored = await page.waitForFunction(() => !!gridData && !restoring && location.hash === '',
      null, { timeout: 60000 }).then(() => true, () => false);
    check(`${c.name}: precondition — grid loaded and hash restored`, restored);
    if (!restored) { await page.close(); continue; }
    const st = await page.evaluate(async () => {
      ensureLrtStations(); ensureLrtLines();
      await lrtStationsFetch; await lrtLinesFetch;
      return { stations: !!lrtStationsData, lines: !!lrtLinesData,
               lens: state.view === 'infill' ? 'infill' : state.view === 'height' ? scaleLens() : state.view,
               band: lrtRingsOn(), box: state.lrtRings, future: lrtFuture() };
    });
    check(`${c.name}: precondition — station data ${c.stations404 ? 'failed' : 'loaded'}`,
      st.stations === !c.stations404);
    check(`${c.name}: precondition — line data loaded`, st.lines);
    check(`${c.name}: precondition — lens is ${c.lens}`, st.lens === c.lens, `lens=${st.lens}`);
    check(`${c.name}: precondition — LRT band ${c.band ? 'on' : 'off'}`, st.band === c.band);
    check(`${c.name}: precondition — stations box ${c.box === false ? 'unticked' : 'ticked'}`,
      st.box === (c.box !== false));
    if (c.future) check(`${c.name}: precondition — future modifier on`, st.future);
    if (c.want.length) await waitIds(page, c.want);
    // buildLayers() is what the gate returns; the overlay is what reached deck.
    const built = await page.evaluate(lrtIds);
    const drawn = await page.evaluate(() =>
      (overlay._props.layers || []).flat(Infinity).filter(Boolean).map(l => l.id).filter(id => id.startsWith('lrt-')));
    const missing = c.want.filter(id => !built.includes(id));
    const extra = built.filter(id => !c.want.includes(id));
    check(`${c.name}: ring layers ${c.want.length ? 'built' : 'absent'}`, !missing.length && !extra.length,
      `built=[${built}]${missing.length ? ' missing=' + missing : ''}${extra.length ? ' unexpected=' + extra : ''}`);
    check(`${c.name}: overlay carries the same lrt layers`, drawn.slice().sort().join() === built.slice().sort().join(),
      `overlay=[${drawn}]`);
    const sw = await page.evaluate(legendRings);
    check(`${c.name}: legend ring keys ${c.want.length ? 'shown' : 'absent'}`, c.want.length ? sw > 0 : sw === 0,
      `${sw} .sw.ring`);
    if (c.tick) {
      // The share link carries the unticked box; ticking it back drops the key.
      check(`${c.name}: share link carries rings=0`, (await page.evaluate(() => urlHash())).includes('rings=0'));
      await page.check('#amenity-rings-on');
      await waitIds(page, OPEN);
      const after = await page.evaluate(lrtIds);
      check(`${c.name}: ticking the box draws the rings`, OPEN.every(id => after.includes(id)), `built=[${after}]`);
      check(`${c.name}: ticking the box shows the legend keys`, (await page.evaluate(legendRings)) > 0);
      check(`${c.name}: share link drops rings=0`, !(await page.evaluate(() => urlHash())).includes('rings=0'));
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
