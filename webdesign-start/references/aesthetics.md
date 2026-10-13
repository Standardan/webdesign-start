# The beauty floor: colour, depth and composition

**Load at:** Phase 3, the Phase 4 builder checkpoint, Phase 7 and audit-only requests. Load relevant sections, not every technique.

`design-range.md` governs all 100 reference styles. The acceptance floor is a coherent, polished, business-appropriate render plus factual, rights, accessibility and functional correctness. No palette, font, material, depth treatment or hero composition is the default winner. A script detects patterns; it cannot certify beauty.

| Diagnostic | Tool | Use |
|---|---|---|
| Palette relationships | `palette_check.py` | Check chosen tokens and relevant captures; retain raw output and distinguish actual contrast failures from style heuristics. |
| Focal value structure | `squint_check.py` | Useful for a composition with a dominant visual subject; not a required brightest-object arrangement for every page. |
| Alignment and hierarchy | `composition_audit.js` | Inspect desktop/mobile; numeric findings prompt a rendered check, not automatic reformatting. |
| Whole-page polish | `page_audit.js` | Inspect full scroll for clipping, collisions, missing content and weak finishing. |
| Recent-work resemblance | `better-every-time.md` §3 | In the existing review, reuse a few available recent screenshots. No fresh benchmark renders or tournament. |

## 1. Colour

### 1.1 Choose roles before values

Start with the business, existing brand, imagery and visitor task. Choose grounds, text, controls and any category/state colors together. Neutral white, grey, black, tinted surfaces and large saturated fields are all available. There is no default warm-paper ground, accent count, hue-family quota or accent-area cap.

Name each color's job and verify the actual adjacent colors, including hover, focus and disabled states. Use WCAG AA contrast for applicable text and controls; do not rely on color alone for meaning. A palette may have no chromatic accent, one or several. Repeated cream/red or another familiar pairing needs the same business-fit reasoning as any choice, not a ban or an automatic pass.

### 1.2 Dark grounds

Choose dark grounds when they support the content and audience. Pure black and tinted black are both valid. A dark page does not require a lamp, glow, vignette or simulated room. Check long reading, image detail and control contrast at actual phone size.

### 1.3 Sections, gradients, light and shadow

Keep relationships coherent across sections without requiring alternating light/dark bands or one hue family. When using gradients, inspect transitions for unintended muddy bands and text contrast. When depicting a material, derive highlights and shadows from that material and the chosen visual language. Flat illustration and photography need not inherit every UI color or filter.

### 1.4 Interpret palette diagnostics

`palette_check.py` retains numeric heuristics from earlier spatial-design studies: hue-family counts, chroma/area caps, tinted neutrals, warm ramps and ground ranges. These are not universal design laws. Preserve its exact output. For each relevant finding, check the pixels and record a concise fit decision or a real defect. Do not change thresholds, invent exceptions or relabel the raw result CLEAN. Actual unreadable text or inaccessible state contrast remains a blocker.

### 1.5 Tokens file for the checker

Record the chosen palette in `.webdesign-start/tokens.json`. This illustrates the schema, not a palette recommendation:

```json
[{"name":"ground","hex":"#ffffff","role":"ground","area":0.7},
 {"name":"reading","hex":"#171717","role":"ink","area":0.1,"on":["ground"]}]
```

Roles: `ground`, `surface`, `ink`, `muted`, `accent`, `other`. `area` estimates frame share; `on` names text backgrounds. Existing `field`, `stop` and `maximal` metadata describe the intended use, not permission to bypass readability. Record style findings with their disposition under `design-range.md`.

## 2. Depth and light

### 2.1 Choose whether depth helps

Flat graphic design, unadorned photography, quiet typography and spatial illustration are equally eligible. No minimum depth cues, layers, shadows, props or motion loops apply. Choose a technique because it helps the visitor read, judge or use the site. Do not turn information into tickets, corkboards or objects merely to satisfy a craft checklist.

### 2.2 Lighting when depicting a scene

For a realistically lit scene, state the light source and keep highlights, cast shadows and reflections consistent. A single key light is a useful simple model, not a required upper-left warm lamp. Stylized, flat or deliberately mixed-media work follows its own coherent convention. A static text page needs no light tokens.

### 2.3 Elevation for interface surfaces

Use borders, spacing, color, overlap or shadows to explain grouping and layers. Restyle components to the chosen direction. No fixed shadow ladder, inner highlight or hover-lift effect is required. Focus and selected states must remain clear even when there is no depth effect.

### 2.4 Grounding objects

When an object is meant to rest on a surface, inspect contact and cast shadows, scale and overlap so it does not float accidentally. A flat poster object or a deliberately floating collage need not simulate physical contact. Add detail only where it improves the intended reading.

### 2.5 Angles and perspective in drawn scenes

For spatial realism, choose a consistent projection and check horizon, receding edges, relative scale and shadows. Flat elevation, axonometric and expressive illustration are legitimate too. Use a convergence calculation only when the intended projection requires it; fixed angles, horizon percentages and thickness quotas do not govern all illustrations.

### 2.6 Value structure (the squint test)

Blur or reduce the image when useful to check reading order and competing focal areas. The visitor's action may be the strongest element; a photograph need not always dominate. Quiet space is not a defect, and a flat area does not need texture merely because it is large. A multi-panel interface may intentionally have several priorities. Keep the focal region honest when using `squint_check.py`; explain why its subject-focused heuristic applies or does not.

### 2.7 Recipes

```css
/* derived shadow and highlight from the light vector */
.lit { box-shadow: calc(var(--light-x) * -12px) calc(var(--light-y) * -18px) 40px -14px rgb(var(--shade) / .32),
         inset calc(var(--light-x) * -1px) calc(var(--light-y) * -1px) 0 rgb(var(--key) / .45);
  background-image: radial-gradient(120% 90% at calc(50% + var(--light-x) * 30%) calc(50% + var(--light-y) * 30%),
    rgb(var(--key) / .16), transparent 60%); }
```

```js
// Lambert shading for the faces of boxes, awnings, sills: every face from one light
const L = norm([-0.55, -0.35, 0.76]);
const shade = (n, dark, light, amb = .22) => { const k = amb + (1 - amb) * Math.max(0, dot(norm(n), L));
  return `rgb(${dark.map((v, i) => Math.round(v + (light[i] - v) * k))})`; };
// front [0,0,1], left side [-1,0,0], top [0,-1,0], underside [0,1,0]
function dot(a, b) { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]; }  function norm(v) { const m = Math.hypot(...v); return v.map(x => x / m); }
```

```js
// cast shadow of a form projecting `depth` from the wall, for light elevation `el` and side angle `az` (degrees)
const wallShadow = (pts, depth, el, az) => { const dy = depth * Math.tan(el * Math.PI / 180), dx = -depth * Math.tan(az * Math.PI / 180);
  return 'M' + pts.map(([x, y]) => `${x + dx} ${y + dy}`).join(' L') + 'Z'; };
```

```js
// vanishing-point audit: tag receding lines data-vp="L|R|C"; each family should meet within 2% of the width
function vpAudit(svg, tol = .02) { const W = svg.viewBox.baseVal.width, fam = {};
  svg.querySelectorAll('[data-vp]').forEach(p => (fam[p.dataset.vp] ??= []).push([p.getPointAtLength(0), p.getPointAtLength(p.getTotalLength())]));
  for (const [k, ls] of Object.entries(fam)) { const h = ls.slice(1).map(l => meet(ls[0], l)), cx = h.reduce((s, p) => s + p.x, 0) / h.length,
    cy = h.reduce((s, p) => s + p.y, 0) / h.length, worst = Math.max(...h.map(p => Math.hypot(p.x - cx, p.y - cy))) / W;
    console.log(`VP ${k}: worst miss ${(worst * 100).toFixed(1)}% ${worst > tol ? 'FAIL' : 'ok'}`); } }
function meet([a, b], [c, d]) { const r = ((c.x-a.x)*(d.y-c.y)-(c.y-a.y)*(d.x-c.x)) / ((b.x-a.x)*(d.y-c.y)-(b.y-a.y)*(d.x-c.x)); return { x: a.x + r*(b.x-a.x), y: a.y + r*(b.y-a.y) }; }
```

```css
/* atmospheric perspective by depth band: --z 0 = nearest … 1 = farthest */
.band { fill: color-mix(in oklab, var(--base), var(--haze) calc(var(--z) * 55%));
  filter: contrast(calc(1 - var(--z) * .35)) saturate(calc(1 - var(--z) * .4)); }
```

---

## 3. Composition and geometry

### 3.1 Focal point and balance

Choose reading order from the visitor task. A product image, useful control, name, menu or several related items may lead. Inspect balance at actual size; no universal subject area, axis offset or split ratio applies. Familiar headline/image arrangements are valid, but compare their execution with recent work before repeating by habit.

### 3.2 Alignment and grid

Use a coherent grid or deliberately composed arrangement. Correct accidental near-alignments, tangencies and collisions. Do not force every site into twelve columns, equal halves, one gutter formula or a fixed edge count. Alignments must still survive resizing and text growth.

### 3.3 Spacing, type and measure

Choose type character, scale, weight, tracking, leading and measure together. Body copy, labels and disclosures must be comfortably readable; metadata does not automatically deserve tiny tracked capitals. Display type can be restrained or large. Neither tight Georgia italics nor heavy system sans is a universal shortcut to craft.

Inspect repeated color/italic emphasis throughout the page, not only the hero. A highlighted word needs a semantic or compositional reason; “intentional” alone is insufficient. Two-tone type remains valid. `HEADLINE2` is a diagnostic to inspect, not an instruction to make all headlines monochrome. Check real font loading and fallback metrics (`build-standards.md`).

### 3.4 Radii, rotation and curved type

Choose shapes and lettering for the content and design. Preserve legibility, hit targets and consistent relationships. Rotation and curved type may be expressive, but accidental skew and misaligned baselines need correction. No fixed radius count or rotation whitelist applies.

### 3.5 Overlap, space and edges

Inspect crops, layering and whitespace for purpose. Avoid covering essential subject details or controls, clipped text and accidental edge tangencies. Dense useful content and generous quiet space can both be appropriate; no universal word, control or empty-area quota determines quality.

### 3.6 Phones

Recompose for the visitor's priorities: preserve useful content, legible imagery, comfortable controls and a clear next action. Do not merely shrink the desktop split or force a fixed art-to-text ratio. Inspect 390×844 and intermediate widths where behavior changes. Keep disclosures near the imagery they qualify.

## 4. Reference calibration

All 100 examples remain eligible through `formats/index.md`; use only relevant traits, not a shortlist or copied design. A liked reference establishes a standard of care, not a template. Compare the chosen traits with the render when useful. In the existing final review, use a few already available recent screenshots to assess avoidable resemblance as described in `better-every-time.md` §3. Missing comparison images do not justify fresh benchmark captures, extra reviewers or alternative builds.

## 5. The gate

At the builder checkpoint and final review, inspect current desktop/mobile first frames, full scroll and meaningful states. Reuse unchanged evidence. Completion requires:

- Coherent composition, typography, imagery, spacing and component detail that serve this business and visitor.
- Useful mobile priorities and readable crops, labels and controls.
- No unresolved material visual defect, fabricated fact, rights issue, access barrier or broken function.
- Honest raw diagnostic output with concise rendered dispositions; a script PASS is not a craft verdict.
- A business-fit explanation for salient similarities when recent comparison evidence exists, without novelty quotas or benchmark victories.

Use the one independent review in `review.md`, not an extra gate or panel. Correct concrete defects and rerender affected surfaces. After two attempts at the same defect, escalate it as unresolved; cost limits never convert failure to acceptance.
