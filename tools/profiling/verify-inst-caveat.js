// One-off verify for the institutional caveat on the MONEY tooltip (2026-08-15).
// The Lab bands a >=25%-institutional hood into a range and asserts no value;
// the default map keeps the solid prism and says it in words instead. Checks:
// the caveat fires on all three revenue cuts and NOT under Value (exemption
// changes whether a levy is collected, not what a parcel is assessed at); the
// hood set matches the Lab's threshold constant exactly; a low-institutional
// hood stays clean; the copy names ZONING (the row above it is a class share)
// and never asserts a direction.
//   node verify-inst-caveat.js <url>
const { chromium } = require('playwright');
const [url] = process.argv.slice(2);

// The wording rule from DECISIONS.md 2026-08-08, same list verify-deviation.js
// greps for: nothing may read as revenue the City fails to collect.
const BANNED = /\b(lost|uncollected|foregone|should be|really|actually)\b/i;

(async () => {
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--ignore-gpu-blocklist', '--enable-webgl'],
  });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  page.on('pageerror', e => console.log('PAGE EXCEPTION:', e.message));
  page.on('console', m => { if (m.type() === 'error') console.log('PAGE ERROR:', m.text()); });
  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(4000);

  let fail = 0;
  const check = (name, cond, extra) => {
    console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${extra ? '  ' + extra : ''}`);
    if (!cond) fail++;
  };

  const tip = (hood, metric) => page.evaluate(([hood, metric]) => {
    if (state.metric !== metric) applyMetric(metric);
    const f = state.data.features.find(x => x.properties.neighbourhood_name === hood);
    return f ? viewTooltip({ object: f }).html : null;
  }, [hood, metric]);

  const CAVEAT = /of revenue is on land that may not be taxed in full/;
  const EXEMPT = /the City does not publish which properties are exempt/;

  // ---- ground truth, from the SERVED FILE ----------------------------------
  // ⚠️ EVERY COUNT AND SHARE BELOW IS DERIVED HERE, NEVER PINNED. The roll
  // moves them with nothing wrong: account 9977123 left on 2026-11-16 (#818)
  // and took VIRGINIA PARK, and three literals here went red. The column names
  // and the 0.25 bar are written out rather than read from EXEMPT_COL or
  // exemptFrac, so a regression in those helpers cannot also move the answer.
  // Which zones count as exempt candidates is the pipeline's, pinned by pytest.
  const OWN_COL = { revenue_per_acre: 'rev_frac_exempt',
                    res_revenue_per_acre: 'rev_frac_exempt_res',
                    nonres_revenue_per_acre: 'rev_frac_exempt_nonres' };
  const BAR = 0.25;   // EXEMPT_UNCERTAIN_MIN and INST_CONSEQUENCE_MIN, both
  const truth = await page.evaluate(async ([OWN_COL, BAR]) => {
    const d = await (await fetch('./data/neighbourhood_value_per_acre.geojson')).json();
    const all = d.features.map(f => f.properties);
    const live = cut => all.filter(p => !p.is_set_aside && p[cut]);
    const cuts = {};
    for (const [cut, col] of Object.entries(OWN_COL)) {
      applyMetric(cut);
      const sc = moneyScale(), sqrt = METRICS[cut].transform === 'sqrt';
      const t = x => { const r = Math.max(0, Math.min(1, x / sc.clamp)); return sqrt ? Math.sqrt(r) : r; };
      const caveat = live(cut).filter(p => (p[col] || 0) >= BAR);
      cuts[cut] = {
        caveat: caveat.map(p => p.neighbourhood_name).sort(),
        banded: caveat.filter(p => t(p[cut]) - t(p[cut] * (1 - p[col])) >= BAR)
                      .map(p => p.neighbourhood_name).sort(),
      };
    }
    applyMetric('revenue_per_acre');
    const pick = p => p && { name: p.neighbourhood_name, tot: p.rev_frac_exempt || 0,
                             nonres: p.rev_frac_exempt_nonres || 0, v: p.revenue_per_acre };
    // The per-cut case: under the bar on the total, over it on its own cut.
    const split = live('nonres_revenue_per_acre')
      .filter(p => (p.rev_frac_exempt || 0) < BAR && (p.rev_frac_exempt_nonres || 0) >= BAR)
      .sort((a, b) => b.rev_frac_exempt_nonres - a.rev_frac_exempt_nonres)[0];
    return { cuts, split: pick(split),
             ua: pick(all.find(p => p.neighbourhood_name === 'UNIVERSITY OF ALBERTA')),
             dt: pick(all.find(p => p.neighbourhood_name === 'DOWNTOWN')) };
  }, [OWN_COL, BAR]);
  const money = s => Number(s.replace(/[$,]/g, ''));

  // --- fires on Total, and prints the hood's own share ----------------------
  const ua = await tip('UNIVERSITY OF ALBERTA', 'revenue_per_acre');
  console.log('U of A / Total :', ua.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim());
  check('caveat fires on Total revenue', CAVEAT.test(ua) && EXEMPT.test(ua));
  check('share is the hood\'s own rev_frac_exempt',
    ua.includes(`${Math.round(100 * truth.ua.tot)}% of revenue`), `served ${truth.ua.tot}`);
  // U of A is in the CONSEQUENCE tier, so its headline is a range, not a
  // figure: a hollow prism beside a single confident number contradicts itself.
  // Endpoints are parsed and compared to the served value, not to a string
  // built with the page's own formatter.
  check('U of A is in the consequence tier (the served shift clears the bar)',
    truth.cuts.revenue_per_acre.banded.includes('UNIVERSITY OF ALBERTA'));
  const range = /\$([\d,]+) to \$([\d,]+)\s*\/ acre/.exec(ua.replace(/<[^>]+>/g, ''));
  check('a hollow hood prints a RANGE, low end first, from the served value',
    !!range && Math.abs(money(range[1]) - truth.ua.v * (1 - truth.ua.tot)) <= 1
      && Math.abs(money(range[2]) - truth.ua.v) <= 1,
    range ? range[0] : 'no range');

  // --- the subset cuts use THEIR OWN share (per-cut PR 2, 2026-11-20) -------
  // docs/PROPOSAL_per_cut_exempt_share.md. Before it, every cut read the
  // share of the TOTAL levy: ASPEN GARDENS (9% total, 100% of its non-res
  // levy) got no caveat on Non-residential, and Residential flagged hoods
  // whose exempt levy is all non-residential.
  const CUT_CAVEAT = {
    res_revenue_per_acre: /of its residential revenue is on land that may not be taxed in full/,
    nonres_revenue_per_acre: /of its non-residential revenue is on land that may not be taxed in full/,
  };
  // The exemplar is whichever served hood is furthest over the bar on its own
  // non-residential share while under it on the total (ASPEN GARDENS, 9% / 100%,
  // on the 11-16 roll). No such hood means the data cannot tell the two
  // shares apart, which is itself the finding.
  check('the served file has a hood under the bar on Total but over it on Non-residential',
    !!truth.split, truth.split ? `${truth.split.name} ${truth.split.tot} / ${truth.split.nonres}` : 'none');
  if (truth.split) {
    const s = truth.split;
    const splitNon = await tip(s.name, 'nonres_revenue_per_acre');
    console.log('split / Non-res:', splitNon.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim());
    check(`*** ${s.name} carries the caveat on Non-residential (its own share) ***`,
      CUT_CAVEAT.nonres_revenue_per_acre.test(splitNon) && EXEMPT.test(splitNon));
    check(`and prints its non-residential share, not its ${Math.round(100 * s.tot)}% total`,
      splitNon.includes(`${Math.round(100 * s.nonres)}% of its non-residential`));
    const splitTot = await tip(s.name, 'revenue_per_acre');
    check(`${s.name} has no caveat on Total`, !CAVEAT.test(splitTot) && !EXEMPT.test(splitTot));
  }
  for (const cut of Object.keys(OWN_COL)) {
    const r = await page.evaluate(cut => {
      applyMetric(cut);
      const live = state.data.features.map(f => f.properties)
        .filter(p => !p.is_set_aside && p[cut]);
      const re = /may not be taxed in full/;
      return {
        tipped: live.filter(p => re.test(viewTooltip({ object: { properties: p } }).html))
                    .map(p => p.neighbourhood_name).sort(),
        total: live.filter(p => (p.rev_frac_exempt || 0) >= EXEMPT_UNCERTAIN_MIN).length,
        banded: live.filter(instBandedMoney).map(p => p.neighbourhood_name).sort(),
        wrongWords: cut === 'revenue_per_acre' ? 0 : live.filter(p =>
          / of revenue is on land that may not be taxed in full/.test(viewTooltip({ object: { properties: p } }).html)).length,
      };
    }, cut);
    const want = truth.cuts[cut];
    check(`${cut}: the tooltip set is the served own-share set (${want.caveat.length} hoods)`,
      JSON.stringify(want.caveat) === JSON.stringify(r.tipped),
      `${r.tipped.length} tipped (the total share would give ${r.total})`);
    check(`${cut}: the band prisms are the served consequence set (${want.banded.length})`,
      JSON.stringify(want.banded) === JSON.stringify(r.banded), r.banded.join(', '));
    if (cut !== 'revenue_per_acre')
      check(`${cut}: no tooltip says bare "of revenue"`, r.wrongWords === 0, `${r.wrongWords}`);
  }
  // Both cut-level checks above are vacuous on an empty set.
  check('the Total caveat tier is non-empty', truth.cuts.revenue_per_acre.caveat.length > 0);
  check('Non-residential has band prisms to compare', truth.cuts.nonres_revenue_per_acre.banded.length > 0);

  // --- and NOT under Value -------------------------------------------------
  const uaVal = await tip('UNIVERSITY OF ALBERTA', 'value_per_acre');
  check('NO caveat under Value (assessment is not uncertain)',
        !CAVEAT.test(uaVal) && !EXEMPT.test(uaVal));

  // --- a low-institutional hood stays clean --------------------------------
  const dt = await tip('DOWNTOWN', 'revenue_per_acre');
  check('DOWNTOWN is under the bar in the served file', truth.dt.tot < BAR, `${truth.dt.tot}`);
  check('DOWNTOWN has no caveat', !CAVEAT.test(dt) && !EXEMPT.test(dt));

  // --- the hood set is the Lab's, by construction --------------------------
  // Not a re-derived list: both surfaces must read EXEMPT_UNCERTAIN_MIN, so a
  // future change to the threshold moves them together or this fails.
  const sets = await page.evaluate(() => {
    if (state.metric !== 'revenue_per_acre') applyMetric('revenue_per_acre');
    const props = state.data.features.map(f => f.properties);
    const live = props.filter(p => !p.is_set_aside && p.revenue_per_acre);
    return {
      min: EXEMPT_UNCERTAIN_MIN,
      flagged: live.filter(p => exemptFrac(p) >= EXEMPT_UNCERTAIN_MIN)
                   .map(p => p.neighbourhood_name).sort(),
      tipped: live.filter(p => /may not be taxed in full/.test(viewTooltip({ object: { properties: p } }).html))
                  .map(p => p.neighbourhood_name).sort(),
    };
  });
  check('threshold is the Lab constant, not a copy', sets.min === 0.25, `min=${sets.min}`);
  check('tooltip set == threshold set',
        JSON.stringify(sets.flagged) === JSON.stringify(sets.tipped),
        `${sets.tipped.length} hoods`);
  check('the threshold set is the served own-share set',
        JSON.stringify(sets.flagged) === JSON.stringify(truth.cuts.revenue_per_acre.caveat),
        sets.flagged.join(', '));

  // --- the consequence tier: which prisms become bands ---------------------
  const hollow = await page.evaluate(() => {
    if (state.metric !== 'revenue_per_acre') applyMetric('revenue_per_acre');
    const props = state.data.features.map(f => f.properties);
    const live = props.filter(p => !p.is_set_aside && p.revenue_per_acre);
    const set = p => live.filter(p2 => p2 === p);
    const hollowed = live.filter(instBandedMoney);
    const caveat = live.filter(p => exemptFrac(p) >= EXEMPT_UNCERTAIN_MIN);
    const main = overlay._props.layers.find(l => l.id === 'metric-extrusion');
    const lev = overlay._props.layers.find(l => l.id === 'inst-band-levied');
    const ex = overlay._props.layers.find(l => l.id === 'inst-band-exempt');
    const edges = overlay._props.layers.find(l => l.id === 'top-edges');
    const feat = n => state.data.features.find(f => f.properties.neighbourhood_name === n);
    const ua = feat('UNIVERSITY OF ALBERTA');
    // Same set with the sqrt colour toggle flipped — it must not move.
    const before = hollowed.map(p => p.neighbourhood_name).sort();
    state.colorAdjust = !state.colorAdjust;
    const after = live.filter(instBandedMoney).map(p => p.neighbourhood_name).sort();
    state.colorAdjust = !state.colorAdjust;
    return {
      names: before,
      caveatNames: caveat.map(p => p.neighbourhood_name).sort(),
      outsideCaveat: hollowed.filter(p => exemptFrac(p) < EXEMPT_UNCERTAIN_MIN).length,
      layersExist: !!lev && !!ex,
      bandData: lev ? lev.props.data.length : -1,
      filled: lev ? lev.props.filled : null,
      wireframe: lev ? lev.props.wireframe : null,
      color: lev ? lev.props.getLineColor : null,
      fillAlpha: lev ? lev.props.getFillColor[3] : null,
      fillAlphaExempt: ex ? ex.props.getFillColor[3] : null,
      lineAlpha: lev ? lev.props.getLineColor[3] : null,
      order: (() => {
        const ids = overlay._props.layers.map(l => l.id);
        return ids.indexOf('inst-band-exempt') < ids.indexOf('inst-band-levied')
          ? 'exempt-first' : 'levied-first';
      })(),
      uaFill: main.props.getFillColor(ua),
      uaElev: main.props.getElevation(ua),
      uaLev: lev.props.getElevation(ua),
      uaEx: ex.props.getElevation(ua),
      edgeCount: edges.props.data.length,
      // Rings, not hoods — a MultiPolygon hood emits one path per part, so
      // 406 hoods make 454 rings and a hood-count comparison is meaningless.
      totalRings: topRings(state.data.features, moneyScale().colKey,
                           moneyScale().elevationScale).length,
      afterToggle: after,
    };
  });
  console.log('band set     :', hollow.names.join(', '));
  const wantBand = truth.cuts.revenue_per_acre.banded;
  check(`the Total band prisms are the served consequence set (${wantBand.length})`,
    JSON.stringify(hollow.names) === JSON.stringify(wantBand), hollow.names.join(', '));
  check('*** the band set is a SUBSET of the caveat tier ***', hollow.outsideCaveat === 0,
    `${hollow.outsideCaveat} outside`);
  check('it is a STRICT subset (the floor hoods keep their prisms)',
    hollow.names.length < hollow.caveatNames.length,
    `${hollow.names.length} of ${hollow.caveatNames.length}`);
  check('the two endpoint layers exist', hollow.layersExist);
  check('they carry ONLY the banded hoods, not all 406', hollow.bandData === wantBand.length,
    `${hollow.bandData} features`);
  // ⚠️ FILLED since 2026-08-15 — bare wireframes were the Lab's weak point
  // ("that hollow prism is super hard to see"). The 2026-08-12 rule is kept by
  // giving BOTH endpoints the SAME alpha, so neither world gets primacy.
  check('both endpoints are translucent prisms with opaque edges',
    hollow.filled === true && hollow.wireframe === true);
  check('*** both endpoints carry the SAME alpha (no world gets primacy) ***',
    hollow.fillAlpha === hollow.fillAlphaExempt && hollow.fillAlpha === 128,
    `${hollow.fillAlpha} / ${hollow.fillAlphaExempt}`);
  check('the edge stays fully opaque (it carries the ΔE guarantee)',
    hollow.lineAlpha === 255, `${hollow.lineAlpha}`);
  // Exempt must draw BEFORE levied so the certain base composites denser.
  check('exempt layer is drawn before levied', hollow.order === 'exempt-first',
    hollow.order);
  // ⚠️ NOT the Lab's white: glow's peak is #fff6e4 and white against it is
  // ΔE 3.5. Azure #2ec4ff clears 21.5 normal / 19.5 CVD across all three ramps.
  check('outline is the measured azure, not white',
    JSON.stringify((hollow.color || []).slice(0, 3)) === JSON.stringify([46, 196, 255]),
    JSON.stringify(hollow.color));
  check('*** a banded hood draws NO RAMP-COLOURED prism ***',
    hollow.uaElev === 0 && hollow.uaFill[3] === 0, `elev ${hollow.uaElev} alpha ${hollow.uaFill[3]}`);
  check('exempt endpoint sits BELOW levied (always, on an absolute rate)',
    hollow.uaEx < hollow.uaLev, `${Math.round(hollow.uaEx)} < ${Math.round(hollow.uaLev)}`);
  check('the roof-ring layer skips the banded hoods',
    hollow.edgeCount < hollow.totalRings, `${hollow.edgeCount} rings / ${hollow.totalRings} hoods`);
  // ⚠️ A display preference must not change which prisms exist. Under the
  // linear setting the set otherwise loses UNIVERSITY OF ALBERTA FARM.
  check('*** the sqrt colour toggle does NOT move the band set ***',
    JSON.stringify(hollow.names) === JSON.stringify(hollow.afterToggle),
    hollow.afterToggle.join(', '));

  const valHollow = await page.evaluate(() => {
    applyMetric('value_per_acre');
    const n = state.data.features.filter(f => instBandedMoney(f.properties)).length;
    const lev = overlay._props.layers.find(l => l.id === 'inst-band-levied');
    applyMetric('revenue_per_acre');
    return { n, band: lev ? lev.props.data.length : -1 };
  });
  check('NO band prisms under Value', valHollow.n === 0 && valHollow.band === 0,
    `${valHollow.n} hoods, ${valHollow.band} banded`);

  // --- the prism is its own hover target (2026-08-17) -----------------------
  // ⚠️ THE BUG THIS CATCHES IS NOT "no tooltip", IT IS THE WRONG HOOD'S.
  // A banded hood's metric-extrusion geometry is flattened to 0 and painted
  // transparent, so if the azure prism standing over that footprint is not
  // pickable the cursor falls through to whatever is BEHIND it — measured at
  // pitch 55 before the fix: MCKERNAN, RIVER VALLEY VICTORIA, WÎHKWÊNTÔWIN,
  // all while the pointer sat on the U of A's geometry. A flat overhead test
  // cannot see this: at pitch 0 the transparent footprint picks correctly.
  const pick = await page.evaluate(async () => {
    const f = state.data.features.find(
      x => x.properties.neighbourhood_name === 'UNIVERSITY OF ALBERTA');
    const rg = f.geometry.type === 'Polygon'
      ? f.geometry.coordinates[0] : f.geometry.coordinates[0][0];
    let lng = 0, lat = 0;
    for (const c of rg) { lng += c[0]; lat += c[1]; }
    lng /= rg.length; lat /= rg.length;
    map.jumpTo({ center: [lng, lat], zoom: 12.4, pitch: 60, bearing: 0 });
    await new Promise(r => setTimeout(r, 1800));
    const vp = overlay._deck.getViewports()[0];
    const [sx, sy] = vp.project([lng, lat]);
    // Walk UP the screen from the footprint, through the prism body.
    const hits = [];
    for (let dy = -30; dy >= -200; dy -= 10) {
      const i = overlay._deck.pickObject({ x: Math.round(sx), y: Math.round(sy + dy), radius: 0 });
      if (i) hits.push({ layer: i.layer.id, hood: i.object.properties.neighbourhood_name });
    }
    const band = overlay._props.layers.filter(l => l.id.startsWith('inst-band'));
    return { hits, pickable: band.map(l => !!l.props.pickable),
             highlight: band.map(l => !!l.props.autoHighlight) };
  });
  const onBand = pick.hits.filter(h => h.layer.startsWith('inst-band'));
  check('*** the azure prism BODY is pickable, not just the flat below it ***',
    onBand.length > 0, `${onBand.length} of ${pick.hits.length} sampled pixels`);
  check('*** every pick on the band returns ITS OWN hood ***',
    onBand.length > 0 && onBand.every(h => h.hood === 'UNIVERSITY OF ALBERTA'),
    [...new Set(onBand.map(h => h.hood))].join(', ') || 'none');
  check('both band layers are pickable',
    pick.pickable.length === 2 && pick.pickable.every(Boolean), JSON.stringify(pick.pickable));
  // The pick lands on ONE of the two shells, so a highlight would light the
  // levied world and leave the exempt one dark — the primacy the band refuses.
  check('neither band layer autoHighlights',
    pick.highlight.every(h => !h), JSON.stringify(pick.highlight));

  // --- the hover glow (2026-08-18) ------------------------------------------
  // ⚠️ WHAT FAILS SILENTLY HERE IS *CONFIRMATION*: pickable alone made the band
  // answer on hover, but it did not light up like every other prism, so nothing
  // on screen told you which hood you were on (Peter). The glow is index-driven
  // rather than autoHighlight so BOTH shells light — autoHighlight lights only
  // the shell the pick landed on, which is the primacy the band refuses.
  // Driven through bandHover() directly rather than a real pointer move: the
  // wiring is asserted separately, and a synthetic call cannot go flaky on the
  // SwiftShader picking pass.
  const glow = await page.evaluate(() => {
    // ⚠️ Report a MISSING handler as a failed check, not a stack trace: a
    // build without it should say which contract broke.
    if (typeof bandHover !== 'function') return { absent: true };
    const bands = () => overlay._deck.props.layers.filter(l => l.id.startsWith('inst-band'));
    const idxs = () => bands().map(l => l.props.highlightedObjectIndex);
    const lev = bands().find(l => l.id === 'inst-band-levied');
    const i = lev.props.data.findIndex(
      f => f.properties.neighbourhood_name === 'UNIVERSITY OF ALBERTA');
    const before = idxs();
    bandHover({ picked: true, index: i, layer: { id: 'inst-band-levied' } });
    const during = idxs();
    const colors = bands().map(l => l.props.highlightColor.join(','));
    // Moving off the band must put it out again.
    bandHover({ picked: false, layer: null });
    const off = idxs();
    // A rebuild must CLEAR it: the banded subset is rebuilt by the same toggles,
    // so a carried index would light a different hood than the cursor is on.
    bandHover({ picked: true, index: i, layer: { id: 'inst-band-levied' } });
    overlay.setProps({ layers: buildLayers() });
    const afterRebuild = idxs();
    return { i, before, during, off, afterRebuild, colors,
             wired: overlay._props.onHover === bandHover,
             hood: lev.props.data[i].properties.neighbourhood_name };
  });
  check('the band hover handler EXISTS', !glow.absent);
  if (glow.absent) { glow.before = glow.during = glow.off = glow.afterRebuild = [];
                     glow.colors = []; }
  check('the hover handler is wired into deck', !glow.absent && glow.wired);
  check('nothing is lit at rest', !glow.absent && glow.before.length === 2 && glow.before.every(v => v === -1), JSON.stringify(glow.before));
  check('*** hovering the band lights BOTH shells, not just the picked one ***',
    !glow.absent && glow.during.length === 2 && glow.during.every(v => v === glow.i),
    `${JSON.stringify(glow.during)} for index ${glow.i} (${glow.hood})`);
  check('the glow is the same white every other prism uses',
    !glow.absent && glow.colors.length === 2 && glow.colors.every(c => c === '255,255,255,60'), glow.colors.join(' | '));
  check('moving off the band puts it out', !glow.absent && glow.off.length === 2 && glow.off.every(v => v === -1),
    JSON.stringify(glow.off));
  // ⚠️ Not cosmetic: switching cut or denominator re-selects the banded hoods,
  // so a carried index is a confident highlight on the WRONG neighbourhood.
  check('*** a layer rebuild CLEARS the glow (the index is subset-relative) ***',
    !glow.absent && glow.afterRebuild.length === 2 && glow.afterRebuild.every(v => v === -1), JSON.stringify(glow.afterRebuild));

  // --- wording -------------------------------------------------------------
  // The share also counts named accounts on other zoning (T-133).
  check('copy names no land type (F6)', !/institution|zoned/i.test(ua.replace(/<[^>]+>/g, ' ')));
  check('copy asserts no direction', !BANNED.test(ua.replace(/<[^>]+>/g, ' ')));
  check('does not claim the City fails to collect', !/fails? to collect|owed|should have/i.test(ua));

  console.log(fail ? `\n${fail} FAILED` : '\nall passed');
  await browser.close();
  process.exit(fail ? 1 : 0);
})();
