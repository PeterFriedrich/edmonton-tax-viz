// Break the built page on purpose and require the publish gates to go red.
//
// verify-smoke.js and verify-blurbs.js are what stops a bad page going live
// (refresh.yml, deploy.yml). Nothing else in CI notices if one of them stops
// failing: verify-blurbs.js's landing check could not fail from 2026-10-09 to
// 2026-12-22 because of a change to the PAGE, not to the check. So this runs on
// web/ PRs too (tests.yml, gate-falsifiers), not only when a gate changes.
//
// Per gate: a green control on the untouched build, where every check named
// below must PASS, then each break, where the gate must exit non-zero AND print
// FAIL for the named checks. A crash alone doesn't count.
//
// Breaks are applied as the file is served; the build on disk is not touched.
//
//   python3 scripts/build_site.py --src web --out _site
//   node tools/profiling/falsify-gates.js _site
const { spawn } = require('child_process');
const fs = require('fs');
const http = require('http');
const path = require('path');

const root = process.argv[2] && path.resolve(process.argv[2]);
if (!root || !fs.existsSync(path.join(root, 'index.html'))) {
  console.error('usage: node tools/profiling/falsify-gates.js <built site>');
  process.exit(2);
}

const HOODS = 'data/neighbourhood_value_per_acre.geojson';
const GATE_TIMEOUT_MS = 240000;

// Each edit throws if it changes nothing, so a renamed anchor is a red here and
// never a break that silently didn't happen.
const insertAfter = (anchor, added) => src => {
  const n = src.split(anchor).length - 1;
  if (n !== 1) throw new Error(`anchor found ${n} times, want 1: ${anchor}`);
  return src.replace(anchor, () => anchor + added);
};
const dropColumn = (key, onlyFirst) => src => {
  const geo = JSON.parse(src);
  const hit = geo.features.filter(f => key in f.properties).slice(0, onlyFirst ? 1 : undefined);
  if (!hit.length) throw new Error(`no feature has ${key}`);
  hit.forEach(f => delete f.properties[key]);
  return JSON.stringify(geo);
};

const GATES = [
  { script: 'verify-smoke.js', breaks: [
    { name: 'a column missing from every neighbourhood', file: HOODS,
      edit: dropColumn('revenue_per_acre'),
      red: ['B6: every METRICS column is present on every feature'] },
    { name: 'a column missing from one neighbourhood', file: HOODS,
      edit: dropColumn('road_m_per_acre', true),
      red: ['B7: every SERVICES/RATIO_DENOMS column'] },
    { name: 'no neighbourhoods', file: HOODS,
      edit: src => JSON.stringify({ ...JSON.parse(src), features: [] }),
      red: ['B2: the geojson is non-empty'] },
    { name: 'an empty temporal.json', file: 'data/temporal.json',
      edit: () => '{}',
      red: ['B3: temporal.json carries a year list'] },
    { name: 'a script that throws', file: 'index.html',
      edit: insertAfter('<body>', '<script>throw new Error("broken on purpose")</script>'),
      red: ['A3: no uncaught page exceptions', 'A8: no page exceptions'] },
  ] },
  { script: 'verify-blurbs.js', breaks: [
    { name: 'a blurb with no bold term', file: 'index.html',
      edit: insertAfter('const ratioBlurb = () => {', ' return "No bold term here.";'),
      red: ['rules: every public state passes'] },
    { name: 'landing text that differs from the code', file: 'index.html',
      edit: insertAfter('<div id="title-p"><p>', 'Broken on purpose. '),
      red: ['landing: the static HTML blurb'] },
  ] },
];

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css',
                '.json': 'application/json', '.geojson': 'application/geo+json',
                '.svg': 'image/svg+xml', '.png': 'image/png' };

let broken = null;  // { file, body } while a break is being served
let servedBroken = false;
const server = http.createServer((req, res) => {
  const rel = decodeURIComponent(new URL(req.url, 'http://x').pathname).replace(/^\/+/, '') || 'index.html';
  const full = path.join(root, rel);
  if (broken && rel === broken.file) servedBroken = true;
  let body;
  try {
    if (!full.startsWith(root + path.sep)) throw new Error('outside the site');
    body = broken && rel === broken.file ? broken.body : fs.readFileSync(full);
  } catch (e) {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(rel)] || 'application/octet-stream' }).end(body);
});

const run = script => new Promise(resolve => {
  const p = spawn(process.execPath,
    [path.join(__dirname, script), `http://localhost:${server.address().port}/index.html`],
    { stdio: ['ignore', 'pipe', 'pipe'] });
  let out = '', timedOut = false;
  // Own timer, not spawn's `timeout`: Playwright catches the SIGTERM and exits 1,
  // so a gate that hung would look like one that went red.
  const timer = setTimeout(() => { timedOut = true; p.kill(); }, GATE_TIMEOUT_MS);
  p.stdout.on('data', d => { out += d; });
  p.stderr.on('data', d => { out += d; });
  p.on('close', code => { clearTimeout(timer); resolve({ code, timedOut, out }); });
});

(async () => {
  await new Promise(ok => server.listen(0, 'localhost', ok));
  let bad = 0;
  const report = (label, why, t0, r) => {
    console.log(`${why.length ? 'FAIL' : 'PASS'}  ${label}  (${Math.round((Date.now() - t0) / 1000)} s)`);
    if (!why.length) return;
    bad++;
    why.forEach(w => console.log('   ' + w));
    if (r) console.log(r.out.split('\n').slice(-25).map(l => '   | ' + l.slice(0, 300)).join('\n'));
  };
  const has = (r, verdict, name) => r.out.split('\n').some(l => l.startsWith(`${verdict}  ${name}`));

  for (const { script, breaks } of GATES) {
    let t0 = Date.now();
    broken = null;
    const control = await run(script);
    const why = [];
    if (control.code !== 0) why.push(`exited ${control.code} on the unbroken page${control.timedOut ? ' (timed out)' : ''}`);
    if (/^FAIL/m.test(control.out)) why.push('printed FAIL on the unbroken page');
    for (const name of new Set(breaks.flatMap(b => b.red)))
      if (!has(control, 'PASS', name)) why.push(`no passing check named "${name}"`);
    report(`${script}: green on the unbroken page`, why, t0, control);

    for (const b of breaks) {
      t0 = Date.now();
      let r;
      const wrong = [];
      try {
        broken = { file: b.file, body: b.edit(fs.readFileSync(path.join(root, b.file), 'utf8')) };
        servedBroken = false;
        r = await run(script);
        if (!servedBroken) wrong.push(`${b.file} was never requested`);
        if (r.timedOut) wrong.push(`did not finish in ${GATE_TIMEOUT_MS / 1000} s`);
        if (r.code === 0) wrong.push('exited 0: the gate would have let this page publish');
        for (const name of b.red)
          if (!has(r, 'FAIL', name)) wrong.push(`did not go red: "${name}"`);
      } catch (e) {
        wrong.push(`the break could not be applied: ${e.message}`);
      }
      report(`${script}: red on ${b.name}`, wrong, t0, r);
    }
  }
  server.close();
  server.closeAllConnections();
  console.log(bad ? `\n${bad} PROBLEM(S): a publish gate can't be trusted` : '\nBoth gates go red when the page is broken');
  process.exit(bad ? 1 : 0);
})();
