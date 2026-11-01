# Build standards

**Load at:** Phase 4.

These standards set the engineering floor under the Business Quality Contract. They stop an ambitious site from shipping broken. They are not a style guide: the look comes from the Creative Direction Paragraph.

## Build modes

**Use the existing codebase or authorized project workflow first.** A preview is not restricted to one HTML file. For new work, recommend the mode that fits real component needs; ask only when the choice remains material and unresolved:
- "One file you can open or upload anywhere" → **Single-file mode**. Best for one-page sites, launches, portfolios and quick sharing.
- "A full project a developer can grow" → **Project mode**. Best for multi-page sites, stores, CMS content, or when the component plan leans on React libraries.

Record the answer in the brief.

**Single-file mode:**
- One `index.html` with CSS in `<style>` and JavaScript in `<script>`.
- Web fonts may load from Google Fonts, and small libraries (GSAP, three.js, Motion) from a CDN (jsDelivr or cdnjs), only when the page will be served with network access and no blocking CSP; otherwise embed (first-pass check 1). Use native controls in this mode. Real BoardUI React source belongs in project mode; do not replace it with an unverified plain-JS lookalike (`component-sourcing.md`).
- **Offline variant**, when the user needs it to work with no network: no external requests. Use system stacks or appropriately licensed fonts/images embedded in the file; a bundled offline project may use local files. Record embedding/redistribution rights, preserve notices, budget payload size and test from disk. Do not force SVG lettering or system fonts merely because network requests are unavailable.
- Works when opened directly from disk (`file://`), with fonts falling back gracefully when offline.

**Project mode** (an existing codebase, or a new one when the user chooses it):
- Detect and follow the existing stack, conventions and file layout. Never add a framework the project doesn't use without asking.
- For a new project, propose a modern stack that suits the component plan (for example Next.js or Vite with React, Tailwind and Motion) and confirm it with the user.
- Web fonts: self-host where permitted by the font license, use `font-display: swap`, subset only when permitted, and preload only needed faces. Verify local/embedded font bytes load under the actual CSP and delivery mode, preserve license notices and inspect fallback metrics. A blocked hosted request calls for a supported licensed asset path or deliberate fallback, not an automatic aesthetic downgrade. Never relax security or acquire assets without authorization.
- Real photography is allowed and encouraged when it exists. Treat it by the concept: duotone, cut-out, framed as plates, graded to the palette, cropped with intent. Serve modern formats with sizes and `srcset`. Stock photographs are stand-ins: chosen as a matched set and art-directed into the layout like the client's own (`photography.md`), labelled as stand-ins in the report, and never presented as the client's work. Photography is placed with real `<img>` elements, sized, lazy-loaded below the fold, preloaded where a selection will swap it in (`photography.md` §6).
- BoardUI is the component source (`component-sourcing.md`), not a runtime package. Preserve source/dependency/license receipts and compile before wrapping or publishing the output. Existing static previews keep working; do not rebuild or migrate them merely to adopt BoardUI. Other dependencies remain allowed for genuine project needs.
- Keep the tokens (colours, type, easing, spacing) in one place: CSS custom properties, or the project's theme file, and wire every component to them.

## Structure

- Valid HTML5: doctype, `lang`, charset, viewport meta, a meaningful `<title>` and meta description, and a `theme-color` matching the ground.
- Semantic landmarks (`header`, `nav`, `main`, `section` with headings, `footer`), one `h1`, and a logical heading order.
- `<button type="button">` for actions and `<a href>` for navigation. Never use clickable `div`s.
- Unique ids, and labels tied to every control.
- Decorative SVG and canvas get `aria-hidden="true"`. Meaningful art gets `role="img"` and a real description.
- Open Graph title, description and a share image when the site will be shared (in single-file mode, a share image can be skipped or rendered later).

## Tokens first

Before writing sections, define the paragraph's values once:
```css
:root {
  --ground: #f4eee2; --ink: #2a2622; --accent: #b3261e;   /* named in comments after the paragraph's things */
  --display: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
  --ease-reveal: cubic-bezier(.18,.7,.16,1); --ease-spring: cubic-bezier(.3,1.6,.5,1);
  --measure: 36rem; --space: clamp(1rem, 2.5vw, 2rem);
}
```
No raw colour or font values are allowed elsewhere, except inside drawn art, where gradients and shading legitimately need extra tones derived from the palette.

## Responsive: recompose, don't scale

- Support widths from 360px to large desktops with no horizontal scroll at any width. Check 360, 390, 768, 1024, 1440 and 1920.
- Give heroes and scenes their own phone composition (`craft.md` §2): crop bands, repositioned subjects, fewer elements, type that restacks.
- Use `svh`/`dvh` units, or an `innerHeight`-based `--vh`, for full-height stages so the mobile URL bar doesn't cause jumps.
- Canvases follow their container and devicePixelRatio (capped at 2), and re-layout on resize.
- Touch targets are at least 44×44px. Hover-only behaviour needs a tap or focus equivalent.

## Motion and performance

- Animate transform and opacity. Avoid animating layout properties, and heavy filters on large areas.
- Use one `requestAnimationFrame` loop per concern, paused on `visibilitychange` and when its element is off-screen.
- Clamp `dt`, and use frame-rate-independent smoothing.
- Pre-render sprites and static layers, and re-bake only on a debounced resize.
- **Reduced motion is a designed variant**, detected in both CSS and JavaScript, with live `change` handling:
  - freeze ambient loops on a chosen frame;
  - show assemblies in their finished state;
  - replace motion with short fades;
  - thin particles;
  - jump instead of smooth-scrolling;
  - keep every interaction working.
- Budgets (guidance): first paint shows the finished hero; no long task over about 50ms after load on a mid-range phone; animation holds about 60fps on a mid-range laptop and degrades gracefully (fewer particles, lower buffer resolution) on phones.
- Audio: synthesised with Web Audio or supplied files, starting only after a user gesture, with a visible mute toggle and off by default on business sites.

## Accessibility floor

- **Contrast:** body text at least 4.5:1; large text and essential UI at least 3:1. Check text over art at its worst point, and add a scrim, shadow or repositioning where needed. Muted labels still count.
- **Focus:** a visible `:focus-visible` style in the site's own language (an accent ring, a double ring, an LED glow), never removed. For cards with a stretched link, ring the whole card with `:has(:focus-visible)`.
- **Keyboard:** every interaction is reachable and operable. Custom widgets follow ARIA patterns (arrow keys for radio groups, sliders and tabs). Dialogs move focus in and return it on close, and close on Escape.
- **No single-key global shortcuts** unless they can be turned off or only work while a widget has focus.
- **Text stays text.** Headlines drawn as SVG keep an accessible name. Kinetic per-letter spans have an `aria-label` on the parent.
- **Live updates** that matter (a reveal result, a state change) are announced politely. Continuous readouts (gauges) use `aria-live="off"`.
- **Forms:** visible labels, clear errors next to the field, correct input types and autocomplete.
- **Motion safety:** no flashing more than three times a second, and reduced motion respected.

## Honesty and content

- No lorem ipsum. Write real copy in the paragraph's voice, or mark placeholders clearly (`[Placeholder: opening hours]`) and list them in the report.
- Never invent testimonials, client logos, reviews, metrics, awards or press for a real business. Fictional projects label their fiction in the page, for example in the footer.
- Hedge facts that are approximate. Invented data never uses "live", "now" or real-time language.

## Robustness

- No console errors on load or on basic interaction.
- Storage access (`localStorage` and similar) is wrapped in try/catch, and the page works without it.
- Decorative steps (grain generation, sound) fail silently and never break the page.
- External requests (fonts, CDNs, APIs) are intentional and listed in the brief. The offline single-file variant makes none.
- Include a print stylesheet when the content is something people print (recipes, menus, itineraries).

## First-pass checklist (run once, before hand-off to review)

These are the defects that most often fail a first build. Each is checkable in the render. Fix them while building so review finds nothing. Record each result with its evidence in `run.json` `first_pass.checks`, under these ids in order: `fonts`, `overflow`, `phone_first_screen`, `small_text`, `facts_trace`, `assets_note`, `drawn_art`, `links_controls`, `tokens_motion`.

1. **Declared fonts are the rendered fonts.** In the rendered page list `[...document.fonts].map(f => f.family + ' ' + f.status)`: every face you declare must say `loaded`. A remote font link that the delivery environment blocks (CSP, offline wrapper, no network) never loads and the page silently shows generic fallbacks. Fix by embedding or self-hosting a licensed face (base64 `woff2` or a relative file, verified under the actual CSP), or by dropping the family and writing the stack for the system face that really renders, then judging the screenshot in that face. For a system stack, the first name you rely on must exist on the render machine. List every font in the assets note.
2. **No horizontal overflow, ever.** At 360, 390, 768 and 1440 `document.documentElement.scrollWidth <= innerWidth`. To find an offender: `[...document.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > innerWidth + 1)`. Fix the cause (fixed or `min-width` widths, flex children without `min-width:0`, SVG with a fixed width, `100vw` plus padding, long unbroken strings, side padding missing on a section). Never hide it with `overflow-x:hidden` on `html` or `body`: it clips content and breaks `position:sticky`.
3. **Phone first screen:** at 390×844 the primary action is fully visible without scrolling and sits before any large illustration; no control is cut off at the bottom edge.
4. **Small text floor:** nothing under 12px on a phone. Disclosures and notes beside art are at least 13px with their own space, never squeezed into a corner of the artwork.
5. **Facts trace to a source.** Every name, number, hour, price, policy and operational statement (payment, booking, response, availability, "no X") is in the verified facts or is removed (`human-copy.md` §2b). JSON-LD says what the visible page says.
6. **Page and assets note agree.** Every image, font, icon and illustration the page uses is listed with source and rights; the note lists nothing the page does not use; every stand-in is labelled beside the image in words that match the note.
7. **Drawn art reads at phone size** (`craft.md` §3): each object is recognisable from its silhouette; no empty outlined frames; SVG layers are in paint order (later in the source paints on top).
8. **Links and controls:** every link and anchor resolves; an outbound link you cannot verify is removed; every promised control changes what it promises, by mouse, touch and keyboard.
9. Tokens are defined and used with no stray colours or fonts, reduced motion has been checked by emulation, and the first viewports at 1440×900 and 390×844 are finished before any interaction.

Then run `review.md`.
