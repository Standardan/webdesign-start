// Fill audit for webdesign-start (references/creative-direction.md, "Use the width").
// Paste into the browser console (or evaluate with your browser tool) at 1440x900 and again at 390x844.
// It scrolls the page in half-screen steps and marks what is on screen at each step, so in-view reveals,
// sticky and pinned sections count where the visitor sees them. Content is text, images, media and controls;
// panels, cards and section backgrounds are reported separately, because an empty card is still empty.
// Mark one deliberate quiet moment with data-quiet. Returns a promise of { metrics, findings }.
(async () => {
  const vw = innerWidth, vh = innerHeight, ph = vw < 700, CELL = 16, F = [];
  // Calibrated on 14 rendered gallery pages against the sparse salon preview that prompted this check (CHANGELOG).
  const C = { span: ph ? 0.4 : 0.3, voidPx: 480, fill: 0.2 };
  const H = document.documentElement.scrollHeight, cols = Math.ceil(vw / CELL), rows = Math.ceil(H / CELL);
  const content = new Uint8Array(cols * rows), panels = new Uint8Array(cols * rows);
  const cs = e => getComputedStyle(e), shown = e => { const s = cs(e); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0.05; };
  const mark = (g, b, y) => { if (b.bottom <= 0 || b.top >= vh || b.right <= 0 || b.left >= vw) return;
    const x0 = Math.max(0, Math.floor(b.left / CELL)), x1 = Math.min(cols, Math.ceil(b.right / CELL)), y0 = Math.max(0, Math.floor((Math.max(b.top, 0) + y) / CELL)), y1 = Math.min(rows, Math.ceil((Math.min(b.bottom, vh) + y) / CELL));
    for (let r = y0; r < y1; r++) for (let x = x0; x < x1; x++) g[r * cols + x] = 1; };
  const sizes = {};
  for (let y = 0; y < H; y += Math.round(vh / 2)) {
    scrollTo(0, y); await new Promise(r => setTimeout(r, 160)); const sy = scrollY;
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n; (n = walker.nextNode());) {
      const p = n.parentElement; if (!p || !n.textContent.trim() || !shown(p)) continue;
      const range = document.createRange(); range.selectNodeContents(n);
      for (const b of range.getClientRects()) if (b.width > 1) mark(content, b, sy);
      if (y === 0) { const fs = Math.round(parseFloat(cs(p).fontSize)); sizes[fs] = (sizes[fs] || 0) + n.textContent.trim().length; }
    }
    for (const e of document.querySelectorAll('body *')) {
      if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') continue;
      const b = e.getBoundingClientRect(); if (b.width * b.height < 400 || b.bottom <= 0 || b.top >= vh || !shown(e)) continue;
      const s = cs(e);
      // Grain, glow and pattern overlays are depth, not content: faint, hidden from assistive tech, or click-through layers over the page.
      if (+s.opacity < 0.3 || e.closest('[aria-hidden=true]') || (s.pointerEvents === 'none' && /fixed|absolute/.test(s.position) && b.width >= vw * 0.9)) continue;
      if (/^(IMG|SVG|CANVAS|VIDEO|PICTURE|IFRAME|INPUT|SELECT|TEXTAREA|BUTTON)$/i.test(e.tagName) || /url\(/.test(s.backgroundImage)) mark(content, b, sy);
      else if (b.width < vw * 0.92 && (s.backgroundColor !== 'rgba(0, 0, 0, 0)' || s.boxShadow !== 'none')) mark(panels, b, sy);
    }
  }
  scrollTo(0, 0);
  const quiet = [...document.querySelectorAll('[data-quiet]')].slice(0, 1).map(e => { const b = e.getBoundingClientRect(); return [b.top + scrollY, b.bottom + scrollY]; });
  const inQuiet = r => quiet.some(([a, b]) => r * CELL >= a && r * CELL < b);
  const share = (g, top) => { let f = 0, t = 0; for (let r = Math.floor(top / CELL); r < Math.min(rows, Math.floor((top + vh) / CELL)); r++) { if (inQuiet(r)) continue; for (let x = 0; x < cols; x++) { t++; f += g[r * cols + x]; } } return t ? f / t : 1; };
  const screens = []; for (let top = 0; top < H; top += vh) screens.push({ top, fill: share(content, top), boxed: share(panels, top), tall: Math.min(vh, H - top) });
  // FILL: below the first screen, screens where real content covers under C.fill of the area.
  const judged = screens.slice(1).filter(s => s.tall > vh * 0.6), thin = judged.filter(s => s.fill < C.fill);
  if (judged.length && thin.length > judged.length / 3) F.push(`FILL ${thin.length} of ${judged.length} screens below the first carry under ${C.fill * 100}% content (text, images, controls): ${thin.map(s => `${s.top}px ${(s.fill * 100) | 0}%${s.boxed > 0.3 ? ` in ${(s.boxed * 100) | 0}% panels` : ''}`).join(', ')}`);
  // SPAN: how much of the width a typical content row uses, leftmost to rightmost content cell.
  const spans = [];
  for (let r = Math.ceil(vh / CELL); r < rows; r++) { if (inQuiet(r)) continue; let a = -1, b = -1; for (let x = 0; x < cols; x++) if (content[r * cols + x]) { if (a < 0) a = x; b = x; } if (a >= 0) spans.push((b - a + 1) / cols); }
  spans.sort((a, b) => a - b); const span = spans.length ? spans[spans.length >> 1] : 1;
  if (spans.length > 20 && span < C.span) F.push(`SPAN the median content row below the first screen uses ${(span * 100) | 0}% of the width (min ${C.span * 100}%): content sits in a narrow band with empty sides`);
  // VOID: the tallest run of rows with no content (a data-quiet moment excepted).
  let run = 0, worst = 0, at = 0;
  for (let r = 0; r < rows; r++) { let any = inQuiet(r) ? 1 : 0; for (let x = 0; !any && x < cols; x++) any = content[r * cols + x]; run = any ? 0 : run + 1; if (run > worst) { worst = run; at = (r - run + 1) * CELL; } }
  if (worst * CELL > C.voidPx) F.push(`VOID ${worst * CELL}px of page with no content starting at ${at}px (max ${C.voidPx}px)`);
  const body = +Object.entries(sizes).sort((a, b) => b[1] - a[1])[0]?.[0] || 16;
  const hs = [...document.querySelectorAll('h1,h2')].filter(shown);
  const metrics = { viewport: `${vw}x${vh}`, pageHeight: H, contentPct: screens.map(s => Math.round(s.fill * 100)), panelPct: screens.map(s => Math.round(s.boxed * 100)), medianSpanPct: Math.round(span * 100), voidPx: worst * CELL,
    bodyPx: body, headings: hs.map(e => `${e.tagName}:${Math.round(parseFloat(cs(e).fontSize))}/${cs(e).fontWeight}`).slice(0, 8),
    // Visible section headings, read by run_check.py against the sections planned from the industry research.
    headingTexts: [...document.querySelectorAll('h1,h2,h3,[role=heading]')].filter(e => shown(e) && e.getBoundingClientRect().width > 0).map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean) };
  console.log(`${F.length} findings at ${vw}x${vh}\n` + JSON.stringify(metrics) + '\n' + F.join('\n'));
  return { metrics, findings: F };
})();
