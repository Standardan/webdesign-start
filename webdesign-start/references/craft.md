# Craft: art direction for singular sites

**Scope:** `design-range.md` takes precedence. Style recipes below are contextual guidance, not bans on other gallery styles. Aesthetic detector findings are documented design decisions when intentional; factual, rights, readability, accessibility and functional defects remain blockers.

**Load at:** Phases 4 and 5.

**The measurable floor under these principles** (colour harmony, depth and light, composition and geometry, with checking scripts) lives in `aesthetics.md`. Craft says what to aim for; the floor says what must never go wrong.

These principles come from close teardowns of the benchmark gallery's strongest pages (a lighthouse long-read, a weather sky, a pendulum instrument, a paper diorama, an ocean descent and a holographic card), checked against 100 pages. Each rule states the craft move and why it matters. Code recipes live in `techniques.md`.

## Contemporary by default

Sites look **modern** unless the user asks for something else. Modern doesn't mean generic. It means today's design language, used with conviction:

- **Type:** contemporary families chosen for the concept (sharp neo-grotesks, refined geometrics, high-contrast modern serifs, variable fonts), set with confidence: large display sizes, tight tracking at scale, precise hierarchy. Pick faces for this site, not the same favourites every time.
- **Layout:** asymmetric grids, full-bleed media, generous negative space, deliberate overlap, and precise alignment. Composition carries the energy, not ornament.
- **Depth and light:** soft, realistic shadows, layered translucency, subtle 3D, and light as the accent. No skeuomorphic bevels, no glossy clip-art shading, no faux-vintage textures unless asked for.
- **Imagery:** photography art-directed into the layout (`photography.md`: a matched set, concept-driven crops and masks, cut-outs, scale contrast, one grade, full-bleed moments, natural rectangles or equal grids when useful), 3D or rendered-looking objects, motivated generative visuals, or clean modern illustration (flat planes, subtle gradients, crisp edges).
- **Motion:** fluid and physical: springs, scroll-linked scenes, crisp micro-interactions. Fast feedback, unhurried reveals.
- **Components:** premium modern components, restyled to the concept (`component-sourcing.md`).

**Registers change how these principles apply** (`registers.md`). In the product register, the governing idea is a product truth and the product is the hero, studio-lit, with no invented world. In the interface register, the design system and real data carry the beauty. The world-building rules below (scenes, material UI, information inside the world) apply fully only to the world register. **Light and time are tools, not themes:** don't build a site around time of day unless time is genuinely its subject.

**Retro, heritage, hand-drawn or illustrated storybook styles** are used only when the user asks for them, or when their particulars point strongly that way *and* they pick that concept. Even then, execute them with modern polish: crisp rendering, fluid motion and a clean layout. The governing idea, the particulars and the diversity rules still apply: modern is the register, not a template.

## 1. One coherent idea across the relevant systems

Name the governing idea in one word or phrase (light, paper, depth, ink, tide, signal, growth). Then carry it through the relevant systems below; no four-system quota applies:

| System | Example: "light leaving a lamp" | Example: "cut paper" |
|---|---|---|
| Hero art | A beam sweeping from the lighthouse | Nine layered paper planes |
| Progress or navigation | Reading progress as a light cone from a tiny lighthouse | A luggage-tag title that swings on a string |
| Controls | "Return to the light" button | Torn-edge paper buttons |
| Ornaments and dividers | A drop cap with faint rays | Deckle-edged frame and stitched seams |
| Transitions | Dusk to night as you scroll | Day and night change layer by layer, back to front |
| Figures and data | A Fresnel lens diagram whose rays are red | Seeded "recut" of the forest |

**Test:** remove the words. Could you still tell what the site is about? Reject any effect that could be pasted into an unrelated site.

## 2. Compose the first frame for the task

Choose the composition from what visitors need to see or do (`hero.md`, `primary-action.md`). Familiar headline/image arrangements, a browsing grid, a typographic opening or an image-led scene can all work. Inspect the actual reading order and mobile recomposition; do not select a named hero type just to avoid a detector.

Typography and imagery should relate through scale, alignment and meaning. They need not overlap or touch. A useful action may be the strongest element. For a spatial scene, plan crops and consistent perspective; for a flat graphic or quiet page, preserve its clarity without adding layers, light or motion to meet a quota. Seed randomness if used so the initial state is reliable.

## 3. Finish the chosen illustration language

When the brief calls for a realistic place or object, check viewpoint, contact, perspective, material behavior, scale and coherent lighting. Accidental floating objects or contradictory projections need correction. When it calls for a flat illustration, diagram or collage, assess crisp shapes, meaningful detail and composition on those terms. Rectangles, clean edges and quiet fields are not inherently unfinished.

**Readability test for any drawn scene, once, at 390 wide:** name each object from its silhouette alone, as a stranger would.
- An object that could be taken for something else (a costume for a garment bag, a lamp for a razor) needs another shape, a companion object that shows its use, or a caption.
- Drawn people tend to read as mannequins or avatar icons. Prefer the trade's own objects and tools; draw a figure only with a real pose and a task.
- The scene fills its frame with purposeful content: no small subject floating in empty ground, and no outlined empty rectangles (they read as missing images).
- If an object still misreads after one redraw, switch that element to disclosed photography or plain typography (`photography.md` §0) instead of redrawing again.

Use silhouette and squint checks when they answer a real question about recognition or hierarchy. Add props, texture or shadows only when they improve the intended scene, not because a benchmark had more of them. Compare the illustration with its selected traits, not a requirement to make every hero photorealistic.

## 4. Information lives inside the world

Hours, addresses, prices and calls to action placed as a web card on top of the art break the illusion and compete with the focal point. That is "UI pasted on a painting".

- **Put the information into the scene's own surfaces:** painted on the glass, lettered on the transom or awning, chalked on a board standing *in* the scene (drawn in the scene's perspective and light, casting a shadow), on a paper notice taped inside the window, stamped on a tag.
- **If an interface panel is unavoidable,** make it part of the world: same material, same light direction, a real shadow in the scene. Keep it off the focal point, and keep it compact. On phones, allocate space to the visitor task; an art-led scene and an information-led page need different proportions. Essential information and controls must remain readable.
- **One focal point.** If the name, the art and an info panel all compete, demote two of them.

## 5. Material: make everything from the world

- **Pick one material and make the interface from it too.** Paper concepts get torn-edge buttons and stitched labels. Brass concepts get engraved plaques and knurled knobs. Glass concepts get frosted panels only over a living background. Default rounded cards and gradient buttons break the spell.
- **Frame the world as an object** when it helps: a mat, a vitrine, a bezel, a book plate, a gilt frame. Let the frame move less than its contents.
- **Borrow the real artefact's apparatus.** A magazine has a masthead, issue number, plate captions, folios, endnotes and a colophon. A ledger has ruled columns and stamped dates. A blueprint has a title block, scale and revision table. Instruments have engraved legends and LED indicators. These details read as crafted.
- **Controls as hardware or objects:** small tracked labels, hairline boxes, an LED dot for "on", detents on sliders, a dial for navigation (an elevator dial in a hotel, for example).
- **Objects, not clip art.** A single radial gradient with a white highlight on a smooth outline reads as clip art. Render objects the way their material behaves: matte things (bread, clay, wood, paper) get soft, broken shading, texture and colour variation, with specular highlights only where the material shines. Silhouettes are irregular (a loaf is lopsided, a croissant uneven). Place objects in the scene's light, with contact shadows and the scene's colour temperature, not floating on a flat ground.

## 6. Light when useful

For a lit scene, keep the source, shadows and reflections coherent (`aesthetics.md` §2). Neutral and tinted shadows are both valid. A glow may communicate a real state or support a chosen atmosphere, but large color fields, flat graphics and plain controls do not need simulated light. No accent-area or light-count quota applies.

## 7. Texture when useful

Texture can support a material or photographic treatment. Choose its scale, contrast and color so it does not obscure content. Flat surfaces are equally valid, without declaring an exception. Avoid adding paper grain, cork, pinheads or wood merely to make an otherwise generic layout appear custom.

## 8. Palette

**Derive it from the business; do not default.** Before choosing any value, note up to five signals (a line each):
1. colours already on its sign, logo, vehicle, storefront or photographs (sample real pixels from any supplied asset);
2. the trade's materials and objects (leather and brass, flour, steel, turf, glass);
3. the place: region, local brick or stone, the light and season it works in;
4. the audience and mood (a children's class, a late-night shop, an emergency call-out);
5. the lettering on its signage (condensed gothic, slab, script, high-contrast serif, hand-painted, rounded).

Write each palette role with the signal it came from ("ground from the storefront brick, action from the sign's red"). A role with no signal was chosen by habit, so go back to the signals. Ground, accent, display face and headline treatment are four separate decisions. When the same ground, accent hue, serif display and single recoloured headline word turn up together without a signal behind them, that is the house look; change it by re-reading the signals, not by looking at other sites. Headline emphasis, if any, comes from scale, weight or line breaks. Recolouring one word is used only when the business's own lettering does it.

- **Choose palette roles for the business and imagery**, with exact values and clear token names. No color-count quota; semantic names such as surface, reading, action or category are valid.
- **Grounds:** white, black, grey, tinted or saturated surfaces are all available. Choose for content and contrast; no warm-paper or tinted-black default.
- **Proportions:** choose color areas for hierarchy, brand and imagery. State roles and verify contrast; no fixed percentage split applies.
- **Section grounds:** maintain coherence and useful rhythm. Continuous grounds, straight edges and changes of color are all options; no alternating-band or shaped-edge requirement.
- **Theme by state** when the concept has states (weather, day and night, zones): redefine the full set of colour tokens per state and fade between them. Keep meaning-bearing colours (scales, status, brand) fixed across states, and check each state's screenshot for colour that changed meaning.

## 9. Typography

Type carries much of a site's character. Choose a **treatment**, not just a family. Take the display voice from the signage lettering and the trade (signal 5 above): match its letter class and era to a family or system stack you have confirmed will actually render (`build-standards.md` first-pass check 1), and choose the text face for legibility at phone size.
- **Scale with purpose.** Big display type is for the one thing that matters on a screen, set against a real text size and a real middle size. Small tracked caps are for genuine metadata (a time, a unit, a status, a legend), at most 3–4 per page; they are not a decoration to put above every heading. A tiny tracked label over a giant headline over a grey paragraph, repeated section after section, is the most common AI tell (`human-copy.md` §3). The same goes for structure: each section takes its form from the concept's objects (`layout-cadence.md`).
- **Two or three voices at most:** a display voice, a text voice and, only when the content has real readings or metadata, a mono or small-caps label voice.
- **Book-level details in text:** a 60–66 character measure, line-height 1.5–1.7, old-style numerals in prose, tabular numerals in data, small caps for labels, indented paragraphs or generous paragraph spacing, `text-wrap: balance` on headings, hanging punctuation for pull quotes, a drop cap when the genre has one.
- **Draw the display type** as SVG when the look depends on a weight or shape system fonts can't guarantee (hairline numerals, stencil, Nouveau lettering, a wordmark). Keep the real text in the DOM for accessibility.
- **Lettering traditions are more than a font with effects.** When the concept names a lettering tradition (sign-painting, gold leaf, neon, engraving, stencil, chalk), reproduce its specific marks. A system font with a gradient, bevel and drop shadow reads as WordArt. Sign-painter gold leaf, for example, has a dark keyline outline, an offset shade in a second colour, gilded highlights that follow each stroke, slightly casual stroke ends, and lettering that sits *on* the glass (reflections pass over it and the interior shows through the gaps). Draw the letterforms as SVG paths when a font can't carry the tradition. Every piece of text inside the art (door signs, labels, tags) uses the world's lettering, never plain system type.
- **System stacks with character** (the offline single-file variant, or to avoid font loading):
  - Book serif: `"Iowan Old Style", "Palatino Linotype", Palatino, "P052", "URW Palladio L", Georgia, serif`
  - Didone display: `Didot, "Bodoni 72", "Bodoni MT", "Big Caslon", "C059", "Century Schoolbook L", serif`
  - Heavy grotesk: `"Helvetica Neue", "Arial Nova", "Nimbus Sans", Arial, sans-serif` at 800–900 with negative tracking
  - Geometric: `Futura, "Century Gothic", "URW Gothic", "Avenir Next", sans-serif`
  - Humanist: `"Avenir Next", "Segoe UI", Seravek, Candara, "Gill Sans", sans-serif`
  - Condensed poster: `"Bahnschrift Condensed", "Arial Narrow", "Roboto Condensed", Impact, sans-serif`
  - Inscriptional: `Optima, Candara, "Trajan Pro", "URW Classico", serif`
  - Soft display: `"Cooper Black", "Cooper Std", "Recoleta", Georgia, serif`
  - Instrument mono: `ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace`
  - Rounded: `ui-rounded, "SF Pro Rounded", "Nunito", "Varela Round", system-ui, sans-serif`
  Check how the stack falls back on Windows and Linux. If the fallback loses the character, draw the display type in SVG or load a web font.
- **Web fonts**, licensed for their actual delivery, are welcome in both build modes; offline files may embed them and offline projects may bundle them (`build-standards.md`). Choose contemporary families for this concept, not for popularity or habit, and not the same favourites on every project.

## 10. Give each section a useful form

Choose the form from its content: a quiet text passage, repeated list, comparison table, image sequence, card group or bespoke device. Repetition can help comparison and scanning. Paper props, meters, scenes and animated set pieces are optional techniques, not proof of custom design.

Inspect rhythm across the full scroll. Correct monotonous default sections or arbitrary changes that distract from the task, without a fixed cadence or full-bleed quota. Restyle sourced components coherently and polish ordinary controls as carefully as prominent artwork.

## 11. The idea survives the scroll

The governing idea must not stop at the hero. When section two becomes a generic web section (small tracked label, big serif headline with one italic accent word, a paragraph in the right column, three equal cards), the site has dropped its concept.

- **For a chosen spatial/story direction, sections can happen within its world:** further inside the shop, on the counter, at the oven, on the doorstep, up close on the glass. Plan the sequence of sections as a camera moving through one place or one story, and keep its light, material and palette.
- **Continuity test:** screenshot each section on its own, with the header hidden. Could you tell it belongs to the same world as the hero? If not, restage it.
- **Transitions:** a spatial story may continue through a camera or lighting change; a clean section boundary may better serve other content. Neither needs decoration.

## 12. Copy and world detail

- **Write copy as part of the conceit, the way a person talks.** A headline with a line break chosen on purpose and sentences in the voice the paragraph states. Genre kickers are optional and rare, not a label above every section. No em dashes, no stock AI phrases (`human-copy.md`).
- **Density of true detail:** add 5–10 small, specific, true-to-the-world details per page: an edition number, coordinates, a revision table, "complimentary engraving", "sheet 3 of 7", a footnote on what is approximate. Generic sites lack exactly this.
- **Real formulas and facts** where the subject has them (dew point, bake temperature, orbital period), accurate or hedged.
- **Honesty:** label fiction as fiction, hedge approximations, and never invent social proof.
- **Say each fact once per screen.** Repeating the hours on a sign, a panel and a door in the same viewport reads as filler. Choose the one best surface for each fact and let other surfaces carry something else.

## 13. Motion

Motion has four jobs. Give each one a style that fits the concept:

| Job | What it is | Guidance |
|---|---|---|
| **Idle life** | The world breathing before input | Slow, incommensurate loops (periods that don't line up), low amplitude, pre-rolled so the first frame is already in motion |
| **State change** | Mode, filter, day/night, selection | Parallel timelines: world cross-fade, token fade, content fade with slight blur, data morph, a physical indicator on a spring. Make it reversible mid-transition |
| **Scroll** | The story moving | Derived from one variable (`formats/scroll-journey.md`). Reveals with a reason (light, age, assembly) rather than a blanket fade-up |
| **Feedback** | Hover, press, focus | Fast (100–200ms), physical (press depth, LED glow, spring), in the material's language |

- **Easing vocabulary:** name 2–4 curves in the tokens, such as a long soft ease-out for reveals (`cubic-bezier(.18,.7,.16,1)` at 1.1–1.3s), a springy overshoot for playful feedback (`cubic-bezier(.3,1.6,.5,1)`), anticipation-and-overshoot for props (`cubic-bezier(.5,-.28,.25,1.22)`), and heavy slow ease-outs for weighty concepts. Match them to the material: paper flutters, brass settles, concrete is heavy.
- **Springs** for anything the user pushes: a title tag, a card tilt, a needle. Drive visual effects from the spring's output, not the raw pointer, so keyboard, idle and touch motion look right for free.
- **Rituals** for the main action: gather, hold, release. A reveal has anticipation, a break, emergence, one payoff and a settle.
- **One leading motion per viewport.** Everything else supports it. Equal-intensity animation everywhere becomes noise.
- **Reduced motion is a designed variant.** Freeze loops on a chosen beautiful frame, show assemblies in their finished state, swap movement for short fades, thin particles, and keep every interaction working.

## 14. Signature interactions and delight

- **Name interactions with the domain's verbs** ("Feed the starter", "Move the sun", "Release the pendulums", "Still the water"), and give each a visible, satisfying result.
- **When an interaction serves the task, it can teach something true** about the craft (first crack in a roast, lamination layers, a shadow at a given hour).
- **A selection changes the content.** Pick a pie and its photograph, price and description change; pick a service and its time, price and gallery change; hover a menu line and its picture appears (`techniques.md` §9). An interface whose picture does not respond to its choices feels dead.
- **For business sites, add tactile treatment only where useful.** No signature-object quota applies. Removing an optional effect must leave the page working.
- **Delight is small and specific:** a flour puff on the order button, a fox that blinks, a shooting star after a minute, a light that flickers when a sign is "broken".
- **Characters**, when a concept has one, follow the classic principles: anticipation, squash and stretch, arcs and idle life (blink, ear flick). They are focusable buttons with keyboard feedback.
- **Sound is seasoning:** off by default on business sites, with a visible toggle and a gesture to start. The page must feel complete when muted.

