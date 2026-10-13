# The Creative Direction Paragraph

**Load at:** Phase 3.

Every page in the benchmark gallery came from one dense paragraph of about 150 words, followed by a quality block that was identical for all 100 pages. The paragraph carries **all** the variation, and the fixed block carries the quality floor. This file teaches you to write both.

## Why a paragraph and not a form

A form of fields ("primary colour: ___") invites the model's defaults, one field at a time. A paragraph forces the decisions to fit together: the palette belongs to the material, the type belongs to the era, and the interactions belong to the craft. It is also exactly the kind of input that makes a strong model produce its best work. Write it as a creative director would brief a studio: specific, visual, confident.

## Slot order

Write one paragraph (not bullets) with these slots, roughly in this order. Palette and hero come early because they decide the first frame.

1. **Verb, name and tagline.** "Design 'Name — tagline', …". The tagline states the concept in a few words.
2. **Artefact type and subject.** What the site *is* ("a scroll journey following one loaf from starter to oven", "an Apple-style launch film for a speaker", "the customer dashboard of an invoicing app"), not just its topic. Mark fictional subjects as fictional.
3. **Register and style anchor.** State the register (world, product or interface; `registers.md`) and exactly one design language, movement, tradition or material ("Swiss-precise product film", "soft-industrial Scandinavian", "calm editorial data"). Choose for the subject and audience (`design-range.md`).
4. **Ground and palette.** Describe the ground as a material or surface, with its hex ("studio white #fbfbfd", "flour paper #f6f1e8", "graphite #121316"). Then add the colours the direction needs, each a *named thing* plus hex ("anodised sage #8fa89a, crust #9a5a2b, signal orange #ff6a2b"). Give each accent a stated job ("signal orange only for the primary action and focus").
5. **Hero.** One specific picture made for this site, and how it is made: a restyled component, a canvas or WebGL scene, CSS 3D, SVG, or photography art-directed by the concept (`photography.md`). Name its **hero type** from `hero.md` (a product you can touch, a full-bleed photograph with one line set into it, a working tool, a board that is the hero, a typographic poster…). A headline, explanation and actions beside an image is also a valid composition. Include its finished initial state and any useful optional motion, how it relates to the headline, and the **primary action** it carries for this kind of business (`primary-action.md`; the phone only where calling is how customers buy).
6. **Sections, each with a content-appropriate form.** "The design as a pinned turn of the speaker; battery life as one huge number that counts once; finishes as a live colour swap; specs as a clean compare table." State how content is organized; a quiet list, table or text section is valid. Custom devices are optional.
7. **Interactions named with domain verbs.** Only those the visitor needs, each with its visible result (a selection changes what you see: its photo, price and description): "Feed the starter (click the jar: bubbles rise and the level climbs)"; "Score the loaf (drag across the dough; the cut blooms open)". Style controls coherently for the chosen register; they need not become physical props.
8. **Delight.** An optional purposeful detail, such as a well-finished selected state; no surprise or animation quota.
9. **Key components.** Any components that carry the look, named by behaviour and source, and how each is restyled ("a spotlight card from Aceternity, relit as warm oven light"; "Magic UI number ticker for loaves left, in tabular Geist Mono"). The full surface-by-surface plan goes in the brief (`component-sourcing.md`).
10. **Typography treatment.** The character and the *treatment*: scale, case, tracking, numerals, drawn lettering. Name the fonts and loading/fallback plan. Licensed local or embedded web fonts, authorized hosted fonts and system stacks are all options within the delivery constraints; see `build-standards.md`.
11. **Mobile recomposition.** What changes and what stays prominent on a phone ("the speaker stays at 50% of the screen in every chapter; turns become four stills").
12. **Restraint.** One sentence that sets a ceiling: "Quiet and precise; nothing gaudy; legibility of the menu first."

For multi-page sites, write a short **site paragraph** (name, artefact, anchor, ground and palette, type, the governing idea, navigation device, global motion) and one **page paragraph** per page (hero, sections with devices, interactions, delight, mobile).

## Checklist

- [ ] One paragraph, about 150–250 words, starting with an imperative verb.
- [ ] A quoted name with a tagline that states the concept.
- [ ] An artefact type, not just "a website for X".
- [ ] Exactly one style anchor.
- [ ] Ground and palette deliberately specified; accent roles clear without a universal hue count or material requirement.
- [ ] A single hero picture made for this site, with a finished initial state, so the first frame works before any optional interaction.
- [ ] A composition chosen for the visitor task, with a business-fit check for salient resemblance to recent work (`better-every-time.md`); familiar arrangements remain eligible.
- [ ] A primary action taken from how this business's customers buy (`primary-action.md`), with the phone placed where it belongs.
- [ ] For a real business, the asset/medium decision is recorded (`photography.md` §0); photographs have verified rights, truthful identity and planned mobile crops. Masks, grading and full-bleed treatments are optional.
- [ ] Any selection or state change shows different content, not just a highlight (`techniques.md` §9).
- [ ] How the hero is made or sourced (component, scene, 3D, SVG, photography), why that medium fits, and which images are authentic, licensed stand-ins or generated illustrations.
- [ ] Any needed components named and styled consistently; no component-count quota.
- [ ] Style/register chosen for the business and audience; the full reference range remains available.
- [ ] Each section has a content-appropriate form; custom devices are optional.
- [ ] Any promised interactions have useful, visible results; no interaction-count quota. A static reading/contact page is valid.
- [ ] Any promised detail is purposeful and finished; no decorative quota.
- [ ] A typography *treatment*, not only a family name.
- [ ] A specific mobile recomposition sentence.
- [ ] A restraint sentence.
- [ ] Uses at least two of the business's particulars.
- [ ] Real facts, or fiction labelled as fiction; copy voice stated.
- [ ] Passes the house-look check in `concept.md`.
- [ ] Palette/contrast checked; intentional style findings recorded under `design-range.md`, with raw audit output preserved. No universal accent quota.

## Worked examples (original, illustrative)

**A speaker launch (product register, product film):**

> Design "Halden One — Quiet, Until It Isn't", an Apple-style launch film for a fictional compact wireless speaker, in a Swiss-precise product language. Ground: studio white #fbfbfd with a soft grey floor #eceef1; palette: graphite ink #111316, anodised sage #8fa89a (the speaker's own finish), cool grey #6b7178 for secondary text, and signal orange #ff6a2b used only for the Buy button and focus. Hero: the speaker, studio-lit from the upper left with a rim and a floor reflection, slowly turning as a 120-frame image sequence; "Quiet, until it isn't." in a tight neo-grotesk at 12vw sits behind it, and the speaker's shadow crosses the letters. Sections: the design as a pinned turn that ends side-on to show it's 38 mm thin; the sound as an explode that separates grille, driver and passive radiator; battery as one huge number, "30 h", that counts once with its test footnote; finishes as a live swap across three colours with swatch radios; specs as a clean compare table against last year's model. Key components: a GSAP-pinned scene for each chapter; a Magic UI number ticker restyled in tabular Inter Display; a shadcn sheet for the buy drawer. Interaction: "Turn it" (drag to rotate the speaker in the hero). Delight: the grille lights a single orange ring when you hover Buy. Typography: Inter Display 600 at 12vw with −0.045em tracking for headlines; Inter 400 at 21px for supporting lines; numbers in tabular figures. Mobile: the speaker holds 50% of each chapter, turns become four stills, and the buy bar sticks to the bottom. Calm, exact and confident; no scenery, no time of day, one claim per chapter.

**An invoicing app dashboard (interface register):**

> Design "Ledgerline — Know Where Every Invoice Stands", the customer dashboard of a fictional invoicing app, in a calm editorial-data language. Ground: paper white #fafaf9 (dark theme: ink #111214), surfaces #ffffff, hairlines #e7e5e4; palette: ink #1c1917, muted #78716c, accent iris #5b5bd6 for primary actions and selection, plus paid green #1f9d55, overdue red #d64545 and pending amber #c98a13, all checked for contrast on both themes. Hero: the one number, "£18,420 outstanding", at 48px with its change ("£2,100 less than last week, 3 invoices paid") beside a slim 12-week bar chart. Sections: a working list of invoices with status chips, right-aligned tabular amounts and sortable columns; an "overdue" lane that surfaces the three invoices to chase today; a detail drawer that slides in from the right with the timeline of each invoice. Key components: a shadcn table and sheet restyled to the tokens; a command palette (⌘K) for "new invoice", "find client" and "mark paid". Interaction: "Mark paid" (the row settles into the paid group with an undo toast). Delight: the outstanding number rolls down smoothly when an invoice is paid. Typography: Inter at 13–15px for UI, 48px for the hero number, tabular numerals throughout. Mobile: a bottom tab bar, the hero number first, and invoices as cards with client, amount and status. Calm and precise; demo data labelled; nothing bounces.

**An architecture studio (poster/type-led plus object):**

> Design "MASS — Studio for Heavy Architecture", a portfolio for a small concrete-and-timber architecture practice, made as a large-format exhibition poster crossed with a site model, in the spirit of Brutalist monographs. Ground: board-formed concrete #b9b6af with a procedural shutter-plank texture and tie-holes; palette: raw timber #c89b6d, graphite #1d1d1f, drafting blue #2f4a7a, and oxidised copper #4f7f73 used only as light and line: section cuts, the active project, focus rings. Hero: the word MASS in a heavy, tightly tracked grotesk at a quarter of the viewport height, cut through by an axonometric SVG model of the studio's best-known house; a sun slider sweeps its shadow across the letters. Sections: projects as a horizontal track of drawings that scroll sideways; each project opens from its exact tile into a full-screen case study; process as a drafting sheet whose lines draw themselves; contact as a title block with scale, sheet number and revision. Interaction: "Move the sun" (drag to change the hour and shadow angle); hover a project to lift its roof off the model. Typography: heavy grotesk (Helvetica Neue, Arial Nova, Arial, sans-serif) at weight 800 with −0.05em tracking against 10.5px mono captions tracked at 0.18em. Mobile: MASS stacks into two lines with the model behind; the project track becomes a vertical list. Weighty and exact; slow, heavy easing; no playful bounce.

**A florist (world register, product-led, fictional):**

> Design "Larkspur & Lane — Flowers Cut This Morning", the site of a fictional two-person flower shop that takes most of its orders online for next-day and same-day delivery, as a contemporary editorial market stall in a warm tactile modern language. Ground: unbleached linen #f2ece0 with a faint weave; palette: bucket zinc #8d979a, stem green #3f5a3a, ink plum #2c1f2e and one accent, poppy #e04a2f, used only for the order control and the selected stem. Hero (a working tool, not a headline block): a photograph of that morning's buckets, shot overhead in one soft window light, fills 70% of the frame; each stem variety is a tall arch-shaped cut-out you can tap to add to a bouquet laid across the lower third, and the bouquet's price and the delivery cutoff ("Order by noon for today") update beside it; the shop's name sits small in the corner, one line "Cut at six." is set into the photograph's quiet upper left, and the number lives in the footer. Sections: today's bouquets as four different-sized prints overlapping on the linen, each with a real photograph, a price and an "Add" control; delivery as the day's map of streets the van reaches before noon; weddings and sympathy as two photograph doors that open a short form; the shop as one full-bleed photograph of the cooler with the hours set into it. Interactions: "Fill the bucket" (tapping a stem adds it to the bouquet and swaps the bouquet photograph for the closest matching arrangement); "Choose the vase" (each vase changes the preview and the price). Delight: a petal drifts down once when a bouquet is ordered. Typography: a sharp high-contrast serif at 8vw for the one line, a plain grotesque at 17px for everything else, tabular prices. Mobile: the photograph fills the screen with the stems as a swipe row; the order bar is sticky. Warm, quick and unfussy; no ticket, no tag, no stamp.

## The Quality Contract

Append this block **unchanged** to every paragraph, in the brief and in any prompt you hand over. Its wording is deliberately fixed. The paragraph varies and the contract does not.

```text
QUALITY CONTRACT (applies to every page of this site)
1. Crafted, not assembled. The signature visuals are made for this site: premium components restyled
   to its tokens and concept, drawn or rendered scenes, or photography art-directed into the layout
   (chosen and composed for the business; cropping, masks and grading only where useful). Asset rights
   and authentic versus illustrative identity are recorded; stock/generated stand-ins are visibly labelled. No decorative icon packs, and no component left in its library demo styling.
2. One coherent direction. The idea is expressed across the relevant content, imagery, typography and
   controls; no quota of ornaments, systems or invented interactions.
3. A finished first frame. At 1440×900 and 390×844 the first viewport is complete and usable before
   interaction. Static and animated compositions are equally valid; essential content never waits for scroll.
   The composition and primary action fit this business's customers, whether image-led, typographic,
   conventional, editorial or a working interface.
4. Recomposed, not scaled. Phones get their own composition of the hero and sections, from 360px to large
   desktops, without unintended page overflow. Deliberate scoped horizontal experiences remain accessible
   by keyboard/touch and have a usable phone presentation.
5. Exact values. The palette, type treatments, spacing rhythm and easing come from the paragraph and are
   defined once as tokens; there are no unplanned colours or fonts; a deliberate system-font stack is valid.
6. Motion with manners. Prefer transform/opacity for DOM animation; canvas, WebGL and SVG techniques
   are valid when suited to the chosen experience. Pause work when hidden/off-screen, budget canvas
   resolution and render cost, and provide a usable calmer variant under prefers-reduced-motion.
7. Accessible. Semantic HTML, WCAG AA text contrast, visible :focus-visible styles in the site's own
   language, keyboard access to every interaction, pointer events for mouse and touch, touch equivalents
   for anything hover-driven, labels on controls, alt text or role="img" descriptions on meaningful art.
8. Honest content. Original copy in the paragraph's voice, written the way a person talks: no lorem ipsum,
   no em dashes, no stock AI phrases, and section openings that vary. Facts are accurate or hedged.
   Fictional brands, people and data are labelled as fictional. No invented testimonials, logos, metrics
   or reviews for a real business; missing content uses clearly marked placeholders.
9. Robust. No console errors; storage access is wrapped in try/catch; sound, if any, is synthesised or
   supplied, starts only after a user gesture and has a visible mute toggle.
10. Business-appropriate craft is a primary acceptance gate. The first impression and full desktop/mobile
    page must be impressive, coherent and polished in composition, typography, imagery and control states.
    Generic or unfinished work fails even when scripts pass; give concrete rendered evidence and fixes.
    Recent repetition is a diagnostic, not a forced-novelty rule.
    Any promised selection changes its relevant content; no bespoke interaction or animation quota.
11. Quality in context. Apply design-range.md: flat or dimensional, quiet or colorful, typographic,
    photographic or illustrated styles are all eligible. Audit palette/composition/layout patterns as
    diagnostics and preserve raw findings with reasons for deliberate choices. Real unreadability,
    mobile breakage, missing rights, false claims and nonworking promised controls remain blockers.
```

The build mode (`build-standards.md`) adds its own constraints: single-file or project, and the offline variant's no-external-requests rule.

## Prompt-only delivery

When the user wants a prompt to take elsewhere (another model, a design tool, a freelancer), deliver:

1. the paragraph (or the site paragraph and page paragraphs);
2. the Quality Contract;
3. the build-mode line ("Deliver one self-contained HTML file…" or the project's stack);
4. one line on review: "Before finishing, render at 1440×900 and 390×844, compare with this brief item by item, and review visual craft as a primary gate. Fix concrete defects; after two attempts at the same defect, escalate it as unresolved."

Put it in one fenced block so it can be copied cleanly.

