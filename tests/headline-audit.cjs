// Uses an existing Playwright installation; no downloads or application server.
// NODE_PATH=/path/to/existing/node_modules node tests/headline-audit.cjs
// Optionally set CHROMIUM_EXECUTABLE and BASELINE_LAYOUT_AUDIT (unchanged audit).
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const script = fs.readFileSync(path.join(__dirname, '../webdesign-start/scripts/layout_audit.js'), 'utf8');
const baseline = process.env.BASELINE_LAYOUT_AUDIT && fs.readFileSync(process.env.BASELINE_LAYOUT_AUDIT, 'utf8');
const base = `<style>body{margin:0;font:16px Arial;color:#111;background:white}h1,h2,h3,h4,[role=heading]{font-size:32px;line-height:1.2;margin:0 0 20px}em,.accent{color:#ce183b}section{padding:20px}.spacer{height:1100px}.sr{position:absolute;width:1px;height:1px;clip:rect(0,0,0,0);overflow:hidden}</style>`;
const cases = [
  ['whole document and nested accent deduplication', `<h1>A considered <em><span>beginning</span></em></h1><div class=spacer></div><h2>Know the <em>process</em></h2><h3>Choose your <em>service</em></h3><div role=heading aria-level=4>Meet the <em>people</em></div>`, f => {
    assert.match(f[0], /4 of 4 rendered headings/);
    assert.match(f[0], /3 below the first viewport/);
    assert.match(f[0], /<h3> at document y=\d+px/);
    assert.match(f[0], /<div> at document y=\d+px/);
    assert.match(f[0], /does not require single-colour headings/);
  }],
  ['no emphasis and italic-only emphasis', `<h1>A clear beginning</h1><h2 style="color:blue">A whole blue heading</h2><h3>A helpful <i>distinction</i></h3>`, f => assert.deepEqual(f, [])],
  ['hidden copies excluded', `<h1>A clear beginning</h1><div hidden><h2>Hidden <em>colour</em> headline</h2></div><h2 class=sr>Screen reader <em>heading</em></h2><div style="opacity:0"><h3>Invisible colour <em>heading</em></h3></div><div aria-hidden=true><div role=heading>Duplicate colour <em>heading</em></div></div><h2>Visible plain heading <em style="display:none">accent</em></h2>`, f => assert.deepEqual(f, [])],
  ['partial gradient below fold', `<h1>A clear beginning</h1><div class=spacer></div><h4>Find your <span style="background:linear-gradient(red,blue);background-clip:text;color:transparent">direction</span></h4>`, f => {
    assert.match(f[0], /1 of 2 rendered headings/); assert.match(f[0], /1 below the first viewport/); assert.match(f[0], /a gradient/);
  }],
  ['existing word-share and minimum-word thresholds', `<h1>Two <em>words</em></h1><h2>One <em>two three four</em></h2><h3>One two <em>three</em></h3>`, f => assert.match(f[0], /1 of 2 rendered headings/)],
  ['partial opacity preserves existing foreground-distance detection', `<h1>A dimmed <span style="opacity:.35">phrase</span></h1><h2>A barely dimmed <span style="opacity:.95">phrase</span></h2>`, f => { assert.match(f[0], /1 of 2 rendered headings/); assert.match(f[0], /another colour/); }],
  // The audit does not scroll or mount lazy content. Recheck affected content after it becomes visible.
  ['unmounted lazy heading requires an affected recheck', `<h1>A clear beginning</h1><template><h3>A later <em>heading</em></h3></template>`, f => assert.deepEqual(f, [])],
  ['existing colour-distance threshold', `<h1>Subtle <span style="color:#222">colour</span> change</h1><h2>Strong <span style="color:#ff0000">colour</span> change</h2>`, f => assert.match(f[0], /1 of 2 rendered headings/)],
  ['formula hero remains diagnosed', `<main><section><h1 style="font-size:48px">A considered <em>beginning</em></h1><p>Here is a sufficiently long descriptive sentence about our useful services.</p><a href="#contact" style="display:inline-block;padding:16px;background:#111;color:white">Book now</a></section></main>`, (f, all) => { assert.equal(f.length, 1); assert.ok(all.some(x => x.startsWith('HERO '))); }],
];
(async () => {
  const browser = await chromium.launch({ headless: true, ...(process.env.CHROMIUM_EXECUTABLE ? { executablePath: process.env.CHROMIUM_EXECUTABLE } : {}) });
  let passed = 0;
  try {
    for (const viewport of [{ width: 1440, height: 900 }, { width: 390, height: 844 }]) {
      const page = await browser.newPage({ viewport });
      try {
        for (const [name, html, check] of cases) {
          await page.setContent(base + html);
          const all = await page.evaluate(script);
          const headlines = all.filter(x => x.startsWith('HEADLINE2 '));
          assert.ok(headlines.length <= 1, name);
          check(headlines, all);
          if (baseline) {
            const old = await page.evaluate(baseline);
            if (name.startsWith('partial opacity')) {
              const oldHeadlines = old.filter(x => x.startsWith('HEADLINE2 '));
              assert.equal(oldHeadlines.length, 1, 'baseline detects dimmed phrase');
              assert.match(oldHeadlines[0], /another colour/);
            }
            assert.deepEqual(all.filter(x => !x.startsWith('HEADLINE2 ')), old.filter(x => !x.startsWith('HEADLINE2 ')), `${name}: other audit findings changed`);
          }
          passed++;
        }
      } finally { await page.close(); }
    }
    console.log(`PASS ${passed} rendered checks (desktop + mobile)${baseline ? '; all non-HEADLINE2 findings match baseline' : ''}`);
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
