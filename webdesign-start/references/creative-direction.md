# The Creative Direction Paragraph

**Load at:** Phase 2, when you write the paragraph. This file holds the method, the slots, two examples and the fixed Business Quality Contract.

Every page in the benchmark gallery came from one dense paragraph, followed by a quality block that was identical for all 100 pages (`gallery.md`). The paragraph carries all the variation; the fixed block carries the floor. This skill works the same way: get one paragraph about this business, attach the fixed contract, and build once.

## How the gallery prompts work (read the ones you picked, then write in the same shape)

Described in our own words; the prompts themselves are linked from `gallery.md` and are never copied into this skill or a client site.

- **One paragraph of 130 to 180 words, no fields, no bullets.** It opens with an imperative verb ("Design", "Build", "Create"), a quoted name, what kind of thing the page is, and one style anchor. The page is an artefact (a feature article, a specimen cabinet, a product film, a console), never "a website for X".
- **The look is pinned with numbers.** A ground colour with its hex and what it is made of; two to five more colours, each a named thing with a hex and a job; type given as real font stacks that end in a generic family. Nothing is left for the model to average.
- **The hero is a picture with parts.** It lists what is in the frame, how it is made (canvas, SVG, CSS, photographs) and what moves, in that order. It is never "a hero section".
- **Sections are named by their device and what they show,** separated by semicolons: "a 24-hour line chart with a gradient fill and a hover tooltip". The word "features" never appears.
- **Interactions are verbs with visible results,** usually two to four, written as what the visitor does and what changes ("click the orb to start a one-minute session with a progress ring"). One extra touch is named as the delight.
- **The last sentence is the phone** (what stacks, what stays central) and often a restraint ("quiet, nothing gaudy").
- **Voice:** imperative, concrete nouns, numbers and units, and every adjective attached to an object ("1px inner highlight", "soft drop shadow") instead of a mood ("beautiful, premium"). Mood words live in the shared block, not the paragraph.
- **Real parameters make a page faithful.** The prompts for factual subjects carry the actual figures and conventions. For a business, that means its real name, services, place and offer, and nothing else.
- **The shared block is the floor, not the idea.** The gallery's ten rules cover valid markup, system fonts, no horizontal scroll from 360px, no console errors, motion manners and reduced motion, pointer and keyboard input, honest sound, original copy and a high bar. Because it never changes, every word of the paragraph can go to what is unique. Our Business Quality Contract below does the same job for real businesses.

What does not transfer: the gallery's subjects are fictional and its scope is free. A business paragraph must carry the content a customer needs: what the business does, proof that is verified, where and when, how to contact or book. Take the craft of the prompts, not their subject or their art-piece rules.

## Write the business paragraph (150 to 250 words)

Inputs: the verified facts, the two or three gallery prompts you fetched, the primary action (`primary-action.md`) and the palette and type signals (`craft.md` §8–9). One paragraph, in this order:

1. **Verb, quoted name and tagline,** the artefact (what the page *is*), and exactly one style anchor chosen for this audience.
2. **Ground and palette:** the ground as a material with a hex; each colour a named thing with a hex and a stated job, each traced to a signal from the business (its sign, trade materials, place, audience). Say what the accent is *only* used for.
3. **Type:** display and text stacks that will actually render (system stacks, or a face you embed; `build-standards.md` check 1) and the treatment: scale, case, tracking, numerals.
4. **Hero:** one specific picture and how it is made, what the headline says, and the **primary action** sitting fully inside the first 390×844 screen. Name its hero type from `hero.md` only if that helps.
5. **Sections, each named by a different device (a work-order card, a menu board, a before/after slider, a map strip) and carrying real content:** what they do (services), verified proof (or none), where and when, how to book or contact. Write the form each content type takes; a plain list or table is a valid form.
6. **Interactions as verbs with visible results,** two to four that make the page feel alive and serve the visitor. A selection changes what is shown, not just a highlight.
7. **One delight,** optional and finished.
8. **Phone sentence:** how the composition recomposes for a phone, keeping the hero idea intact.

For a multi-page site write a short site paragraph (name, artefact, anchor, palette, type, navigation) and one paragraph per page.

Checklist before you build:

- [ ] One paragraph, about 150 to 250 words, imperative voice, no field labels.
- [ ] Quoted name and tagline; an artefact, not "a website"; one style anchor.
- [ ] Every colour is a named thing with a hex and a job, traced to a business signal.
- [ ] A hero that is a picture, with the primary action inside the first phone screen.
- [ ] Each section named by a device plus the real content it holds. Nothing that needs a fact you do not have.
- [ ] Two to four interactions as verbs with visible results; one delight; a phone sentence; every section a different device.
- [ ] No claim the verified facts do not support (phone, hours, prices, reviews, years, awards, booking or payment methods).

## The builder bundle

The gallery was made by giving a fresh model exactly a paragraph plus the shared block. Do the same: hand a **fresh builder context** (a subagent, or a new session) only:

1. the paragraph;
2. the Business Quality Contract below, unchanged;
3. the verified facts, labelled as the only facts available;
4. one build line: "Deliver one self-contained index.html" (or the project's stack, `build-standards.md`), and the asset and disclosure notes you decided.

Do not load the skill's other references into the builder; they dilute the paragraph. Without a way to start a fresh context, build from the same bundle yourself and keep to it. Then run the one objective check (`review.md` "Preview mode").

## Worked examples (original, fictional)

**A roofing contractor (trades, quote-by-photo):**

> Design "Northline Roofing — Straight Lines, Dry Houses", a fictional two-crew roofing company's site, made as a job-site estimate sheet in a plain, blueprint-adjacent graphic language. Ground: drafting-paper white #f4f1ea; palette: slate shingle #2f3a42 for type and the hero band, galvanized grey #9aa3a8 for rules, safety orange #e8590c used only for the quote button and focus rings, and ridge-cap copper #a65b34 for small marks. Type: a heavy grotesque (Helvetica Neue, Arial Nova, Arial, sans-serif) at 800 with tight tracking for the headline, 17px system sans for text, tabular numerals. Hero: the roof of a gabled house drawn in SVG as a clean elevation with dimension lines; the headline "Roofs that stay put." sits left, and a three-field quote strip (address, photo upload, send) sits under it, fully inside the first phone screen; the phone number is a plain tappable link in the header. Sections: what we do as four labelled drawings of a roof section (repair, re-roof, flashing, gutters) each with one honest line; service area as a simple list of towns on a ruled sheet; how a quote works as three numbered lines on the sheet; a contact block with the address and hours as supplied. Interactions: "Pick the roof" (tapping a drawing swaps the description and a typical-job note beside it); "Send photos" (the upload field previews thumbnails). Delight: the dimension lines draw in once on load. Mobile: the elevation fills the width above the quote strip, sections become a single ruled column. Plain and exact; no stock photos, no invented reviews.

**A florist (online orders, fictional):**

> Design "Larkspur & Lane — Flowers Cut This Morning", the site of a fictional two-person flower shop that takes most orders online for next-day and same-day delivery, as a contemporary editorial market stall in a warm tactile language. Ground: unbleached linen #f2ece0 with a faint weave; palette: bucket zinc #8d979a, stem green #3f5a3a, ink plum #2c1f2e and one accent, poppy #e04a2f, used only for the order control and the selected stem. Hero (a working tool): a photograph of that morning's buckets, shot overhead in soft window light, fills 70% of the frame; each stem variety is an arch-shaped cut-out you tap to add to a bouquet laid across the lower third, and the bouquet's price and the delivery cutoff ("Order by noon for today") update beside it; one line, "Cut at six.", sits in the quiet upper left of the photograph and the number lives in the footer. Sections: today's bouquets as four different-sized prints, each with a photograph, a price and an Add control; delivery as the day's map of streets the van reaches before noon; weddings and sympathy as two photograph doors that open a short form; the shop as one full-bleed photograph of the cooler with the hours set into it. Interactions: "Fill the bucket" (a tapped stem swaps the bouquet photograph for the closest arrangement); "Choose the vase" (changes the preview and the price). Type: a sharp high-contrast serif at 8vw for the one line, a plain grotesque at 17px elsewhere, tabular prices. Mobile: the photograph fills the screen with the stems as a swipe row and a sticky order bar. Warm, quick and unfussy.

## The Business Quality Contract

Append this block **unchanged** to every paragraph, in the brief and in any prompt you hand over. Its wording is deliberately fixed and short; the paragraph varies and the contract does not. Change it only here, and record the change in the changelog.

```text
BUSINESS QUALITY CONTRACT (applies to every page of this site)
1. Facts. Use only the facts supplied. Anything not supplied (phone, hours, prices, reviews, years in
   business, awards, staff, licences, payment or booking methods, response times) is left out or shown
   as a clearly marked placeholder. No invented testimonials, logos, numbers or guarantees.
2. First screen. At 390x844 and 1440x900 the first screen is finished: the business name, what it does
   and where, and the primary action, fully visible with nothing cut off.
3. Fonts that load. Every font declared actually renders: a system stack, or a face embedded in the
   file. Check document.fonts and drop any face that does not report loaded.
4. No sideways scroll from 360px up (check 360, 390, 768, 1440). Never hide overflow on html or body.
5. Legible. Body text at least 16px, nothing under 12px on a phone, WCAG AA contrast.
6. Honest art. Every stand-in photo, illustration or placeholder is labelled in words beside it at
   13px or larger. No copied photos or logos.
7. Usable. Semantic HTML, working links (tel: and map links only for supplied facts), labelled
   controls with tap targets of 44px or more, visible :focus-visible, keyboard access, alt text.
8. Smooth motion. requestAnimationFrame with transform and opacity; prefers-reduced-motion gives a
   calmer version; nothing essential waits for animation or scroll.
9. Self-contained. One index.html with inline CSS and JS and no external request that can fail, unless
   the project says otherwise. No console errors; storage access inside try/catch.
10. Showcase grade. Premium finish: a deliberate palette and spacing, polished micro-interactions, a
    beautiful first frame before any interaction, and delightful details throughout. Every section
    is its own device; never repeat a small label over a big heading over cards down the page.
    Visually impressive and bookmark-worthy: the best-looking site of any business in its town.
    Copy written the way the owner talks (no lorem ipsum, no em dashes, no stock AI phrases); every
    control does what it says.
```

The build mode (`build-standards.md`) may add constraints. Full client sites add the approval checkpoints, component plan and polish pass described in `SKILL.md`.

## Prompt-only delivery

When the user wants a prompt to take elsewhere, deliver the paragraph (or site and page paragraphs), the contract, the build line, and this review line: "Before finishing, render at 1440×900 and 390×844 and check every contract item against the page. Fix named defects; after two attempts at one defect, report it as unresolved." Put it in one fenced block so it copies cleanly, and save the same block to `.webdesign-start/prompt.md` for the run record.
