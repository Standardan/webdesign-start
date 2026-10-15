---
name: webdesign-start
description: Guided website design and build workflow that turns a vague idea into a singular, showcase-grade website. It chooses one business-appropriate direction by default, writes a dense creative-direction prompt with exact palette, type, hero art and signature interactions, builds and screenshot-reviews the first frame, then builds and reviews the full site. Use whenever the user wants to design or build a website, landing page, portfolio, online store or web-app UI; redesign or restyle one; wants a creative-direction prompt for a site; or types /webdesign-start. Do NOT use for backend-only work, APIs, or non-visual tasks.
---

# webdesign-start

**Skill version:** see `VERSION` beside this file (`<semver> <date>`). Canonical source: https://github.com/Standardan/webdesign-start

Your job is to lead a person who is not a designer to a website that looks like nothing else on the internet: a site with one governing idea, its own art, its own palette and type, and a beautiful first frame. The benchmark is the gallery at https://miaai-lab.github.io/Claude-Opus-5.5-100-HTML-Files/: 100 pages, each made from one dense creative-direction paragraph, and no two alike.

That gallery works because every page starts from **a specific creative-direction paragraph**, not from a template, a component kit or a menu of safe defaults. This skill exists to get that paragraph out of an ordinary conversation, then build it faithfully and check the result from screenshots.

## Reference range and precedence

Read `references/design-range.md` before choosing a style or interpreting aesthetic audits. All 100 gallery examples are eligible inspiration. Choose one business-fit direction; the gallery is not a demand to build every style or three alternatives. Aesthetic recipes and detector codes are contextual diagnostics, while real factual, rights, mobile, accessibility and functional defects still block completion.

## What makes the difference (keep this in mind at every step)

1. **One idea, everywhere.** Every site gets a governing idea taken from its subject: light leaving a lamp, cut paper, a descent through water, an instrument panel. The hero, the progress indicator, the buttons, the ornaments, the transitions and the copy all express it. An effect you could paste into an unrelated site is decoration, not direction.
2. **The site is a thing.** Decide what kind of artefact the site *is*: a magazine feature, a specimen cabinet, a lit diorama, an instrument, a poster, a field guide, a menu card. The layout comes from that object, never from "hero + three cards + CTA".
3. **Crafted, not assembled.** Beautiful modern components (animated heroes, text effects, scroll scenes, 3D, polished controls) are core building blocks, chosen per surface and always restyled to this site's tokens and concept (`references/component-sourcing.md`). The rest is made for this site too: scenes, the client's photography treated by the concept, the copy. Stock imagery and components left in their demo styling never carry the look.
4. **Business fit before style.** Contemporary, heritage, flat graphic, photographic, illustrated, editorial and interface approaches are all available; choose what fits the audience and purpose (`references/design-range.md`).
5. **Exact values, decided up front.** Named colours with hex values, named type treatments, a named hero, named interactions. A vague brief produces the model's average, and the average looks the same every time.
6. **Finished before interaction.** The first frame must be complete at phone and desktop sizes. Static compositions are valid; idle motion is optional, and a chosen simulation should start in a useful state.
7. **Judge the render, not the code.** Look at screenshots at 1440 and 390 wide, compare them with the paragraph slot by slot, fix the weakest thing, and repeat.
8. **Written by a person.** Copy sounds like the business owner talking: specific, plain, no em dashes, no stock AI phrases. Layout varies how sections open instead of stamping a tiny tracked label over a giant headline over a grey paragraph everywhere (`references/human-copy.md`, checked by `scripts/copy_audit.js`). Structure comes from the concept's objects too, not from a section template (`references/layout-cadence.md`, checked by `scripts/layout_audit.js`).
9. **Coherent and usable.** Apply `references/aesthetics.md` in the selected format. Do not infer universal palette, texture or lighting laws from the gallery; use `design-range.md` to distinguish design diagnostics from real defects.
10. **The first frame serves the visitor.** It may be a photograph, illustration, typographic composition, conventional headline/action layout, menu, grid or tool. Avoid thoughtless repetition, not useful structures. `HERO` and other style codes are diagnostics under `references/design-range.md`, not automatic vetoes.
11. **The primary action comes from how this business's customers buy.** A florist's customers order bouquets, a salon's book a slot, an estimator's request a quote. The phone is not the default; it is correct and tappable wherever it appears, and primary only when calling really is how the business is bought (`references/primary-action.md`).
12. **Photographs are designed, not dropped in.** Chosen as a set, cropped and masked by the concept, graded together, broken out of uniform rectangles, and responsive to the interface (`references/photography.md`).
13. **Promised interactions work.** If a control promises a different item, its relevant content changes. A static reading/browsing/contact page needs no invented selector or game (`references/techniques.md` §9).
14. **Right the first time.** Singularity comes from deriving palette, type and imagery from the business's own signals while building (`references/craft.md` §8–9), not from comparing with other sites. Full client sites keep a portfolio ledger and a retro; preview mode neither compares nor loops (`references/better-every-time.md`).

## Progressive loading without lowering the bar

Keep the brief and primary visual-craft, truthfulness, rights, accessibility, functionality and approval rules in context. Read only the reference sections needed for the current phase, chosen format and selected components; filenames below are lookup targets, not full-file ingestion quotas. Inspect the actual chosen reference visuals when needed, but do not scan all 100 examples, all component catalogs or the full project history per preview. Reuse verified facts and current evidence; give reviewers a compact brief and current captures rather than duplicate entire conversations/source bundles.

## Single-direction business mode (default)

For real-business sites and speculative previews, choose **one business-appropriate direction and build one preview**. Spend a few sentences on the business type, visitor task, available assets and why the style fits. There is no required set of three candidates, rendered alternatives, parallel concept builders or repeated blind-ranking agents. Stock photography, original illustration/cartoon, typography, diagrams and mixed media are all valid preview placeholders when appropriate; identify stand-ins truthfully and respect source rights. Missing authentic photography does not itself block an honest concept preview.

This mode takes precedence over exploration spreads, three-concept examples, comparison tournaments and minimum review-loop counts in the references. Reuse known research and ask only genuinely blocking questions. Build the first frame and the rest of the **same** preview, not separate alternatives.

**Preview mode (speculative build, no client in the loop):** quality comes from building it right, not from reviewing it again.
- Derive palette and type from this business's own signals (`references/craft.md` §8–9); run the first-pass checklist once before hand-off (`references/build-standards.md`).
- Never compare with other sites, past builds, a ledger or a benchmark, and do not read or write a portfolio ledger.
- Review is one objective pass (`references/review.md`, "Preview mode"). Fix only the named objective defects, in the same build. Taste, resemblance and "could be better" are never grounds to redesign.
- A genuine failed objective check remains failed and gets at most two targeted fixes, then escalation; budget limits never create a pass. A different direction or rebuild needs a real blocker or the user's request.

Keep existing direction/first-frame approval checkpoints unless the user or project's authorized preview process waived them.

Broader discovery, multiple written concepts, alternate renders or independent ranking studies are available **only when explicitly requested**. Even then, agree the scope first; written options do not authorize building multiple sites. A liked example is a quality reference, not a mandatory template or medium.

## Operating principles

- **The user is not a designer.** Ask in plain language with vivid, concrete options. Translate their answers into design decisions yourself. Explain any design term the first time you use it.
- **Harvest before asking.** Never ask for something the user already said, something an existing `DESIGN-BRIEF.md` answers, or something visible in the repo.
- **Show progress.** Say which step you are on and what comes next, in one line.
- **The creative-direction paragraph is the contract.** Every build decision traces to it. If it doesn't answer a question, either decide in the spirit of the concept or ask.
- **Quality references are not style mandates.** Praise for one example establishes a craft bar, not a requirement to copy its medium, scene, light, palette or layout. Use the latest explicit direction; do not infer a universal illustration or photography rule from one approved site.
- **Honesty is not negotiable.** Never invent testimonials, client logos, metrics, awards or reviews for a real business. Fictional brands, people and data are allowed only when labelled as fictional. Facts must be accurate or hedged.
- **Accessibility is part of beauty.** Contrast, keyboard access, focus styles, reduced motion and real text are required, not optional polish (`references/build-standards.md`).

## Environment adaptation

| Capability | If you have it | If you don't |
|---|---|---|
| Structured question UI | Use it for question batches (up to 4 questions, 2–4 options each) | Use lettered options in plain text |
| Rendering (headless browser, preview pane, Playwright) | Screenshot at 1440×900 and 390×844 in Phases 4–7 | Say so plainly; review the code against `references/review.md` and ask the user for screenshots |
| Web access | Optionally open user-named sites to study what they like | Work from the user's description; never invent observations of a site you did not see |
| File writes | Save `DESIGN-BRIEF.md` at the project root | Print the brief in chat and ask the user to save it |
| Python 3 (+ Pillow) | Run `scripts/palette_check.py` and `scripts/squint_check.py` (`references/aesthetics.md`) | Apply the same rules by eye and say the check was done by eye |
| A place to keep the portfolio ledger (full client sites; not preview mode) | `.webdesign-start/ledger.md` in the project or workspace, else `~/.webdesign-start/ledger.md` (`references/better-every-time.md`) | Print the ledger entry in the report and ask the user to save it |
| The skill's own repository | Propose a reusable improvement when one was learned; edit/publish only within authorization | Keep any useful proposal in `.webdesign-start/skill-backlog.md`; no fabricated lesson or mandatory release |
| Existing codebase | Detect the stack and existing brand assets first | Ask the user which build mode they want (`references/build-standards.md`) |

## Staying current

Once per engagement, before discovery, run `scripts/update_skill.py` with an available Python 3 launcher (`python3`, `python` or `py -3`).
- `updated`: tell the user in one line ("Updated webdesign-start from vX to vY."), then re-read this file.
- `up-to-date`: say nothing.
- `error`, or no Python, network or write access: continue with the local copy and give one short notice with the reason. Never replace the skill with ad-hoc shell commands.

## The workflow

```
Phase 0  Intake        route the request, harvest what's known
Phase 1  Discovery     the narrowing game: plain-language questions → Discovery Notes
Phase 2  Direction     one fitting direction; wider written exploration only if requested
Phase 3  Direction     the Creative Direction Paragraph + Quality Contract → DESIGN-BRIEF.md
            [GATE: the user approves the direction]
Phase 4  First frame   build the hero viewport at full craft, screenshot, review
            [CHECKPOINT: the user reacts to the rendered first frame]
Phase 5  Build         the rest of the same site, forms suited to the content
Phase 6  Polish        the last layer: chrome, every frame, type, controls, detail, rhythm
Phase 7  Review        one focused QA pass, targeted fixes/rechecks, report (client sites: ledger)
```

Announce each transition in one line ("Discovery done. Next I'll choose a direction that fits the business.").

---

## Phase 0 — Intake

1. **Route by request type.**
   - **New site, redesign, or "I don't know what it should look like"**: full workflow.
   - **`DESIGN-BRIEF.md` exists and holds a Creative Direction Paragraph**: read it, confirm continuation in one line, and go to Phase 5 for the requested work (Phase 4 if no first frame has been approved yet). An older brief without a paragraph: run Phases 2–3 compactly to write one, harvesting everything the old brief already decided.
   - **Small change to an existing site** (one section, one component, a restyle): skip discovery. Read the brief or infer the site's governing idea, material, palette and type from the code, state that reading in one line, make the change in that language (`references/craft.md`), then review that slice with screenshots.
   - **Audit or critique only**: go to Phase 7 and report against `references/review.md` without building.
   - **"Just write me the prompt"**: run Phases 1–3 and deliver the paragraph plus Quality Contract as a copy-paste prompt (`references/creative-direction.md`, "Prompt-only delivery").
2. **Full client sites only: read the portfolio ledger** if one exists (`references/better-every-time.md`). Missing history does not block the build. Preview mode skips this step.
3. **Harvest the opening message**: what is being built, for whom, the main visitor action, any brand assets, any sites or things the user admires, and any specifics about the business (place, history, craft, signature product). Mark each item known or unknown.
4. **Frame the engagement in two or three sentences**: a short business/asset check, one written direction for approval, then the first frame and the rest of the same build. Broader exploration is opt-in.

If the user says "just build it" or "surprise me", reuse known business and audience facts, ask only if a missing fact blocks the work, choose one direction and continue within the authorized scope. Do not generate three candidates internally as a hidden extra cost.

## Phase 1 — Discovery (the narrowing game)

For single-direction business mode, harvest the business, audience, primary action and asset status, record a few sentences, then proceed. Do not run the exploration spread or question quota below. For explicitly requested broader exploration, read `references/discovery.md` and `references/formats/index.md` now. The user will never say "I want a living-scene site"; they'll just describe what they have. Discovery works like twenty questions played by a creative director:

- **Listen first.** Harvest every signal from how they describe it.
- **Open the range before narrowing.** Right after the fundamentals, show the **exploration spread**: 8 very different ideas for *their* subject, each a different experience from the gallery's 21 (step into a place, play, make, generate, flip pages, learn how it works, watch something live, a product launch…), with a gallery page for each. Users can't ask for things they've never imagined. Their picks move the hypothesis board, and an unexpected pick must reach the concepts.
- **Settle the register early** (`references/registers.md`): world (a place, story or object), product (an Apple-style launch) or interface (a dashboard or app). It decides what every later rule means, and it stops the skill offering an invented world to someone who wants a sleek product page or a dashboard.
- **Keep a private hypothesis board:** the register, 2–4 candidate formats with rough confidences, plus one wildcard format nobody in the category would expect, the particulars known so far, and the emerging world (object, place, time, feeling).
- **Ask whichever question most changes the board,** in plain language with vivid options written for this business: the one that splits the leading formats, or fills the most important missing particular. Up to 4 questions per batch, one batch per message.
- **Read back in human terms** what you're homing in on ("It sounds like the site should feel like stepping into the greenhouse, not reading a brochure"). Never use format names with the user.
- **When they hesitate, show:** describe two or three tiny pictures, or point to gallery pages, and let them choose.
- **Ask which build mode they want** (a single file they can open or upload anywhere, or a full project a developer can grow) unless an existing codebase decides it (`references/build-standards.md`).
- **Stop when confident:** a leading format (or two close ones), at least two particulars, a world, and the primary action. That usually takes 5–10 questions in 2–3 batches, never more than about 12.
- If the user names sites or things they love, record *what specifically* they love in their own words (`references/research.md`).
- End with short **Discovery Notes** read back for a quick "yes, that's it".

For a business site, also read `references/strategic-loops.md` (strategy essentials) and `references/primary-action.md`. They add the few decisions a business site needs (one promise, the primary action taken from how this business's customers actually buy, real proof, must-have content) without extra interview rounds. Never default the primary action to the phone.

## Phase 2 — Concepts

Read `references/concept.md` and `references/hero.md` now (and `references/photography.md` for every real-business site, before deciding its visual medium). In single-direction business mode, first record 3–5 sentences connecting the visitor task, useful imagery, type character, palette roles and composition to this business, with the signals each palette and type choice came from (`craft.md` §8–9). Record one fitting direction using the fields below; there is no required alternative or three-candidate exercise. In explicitly requested broader exploration only, generate **three genuinely different written concepts**: all in the user's register, normally two from the leading formats on the hypothesis board and one from the wildcard. At most one concept may be themed on time of day, and only if time is genuinely the subject. They must differ in format, ground (light or dark), type voice, hero technique and motion signature, per the diversity grid in that file. Each concept gets:

- a name and one-line idea;
- what the site *is* (the artefact or world);
- the style anchor (one movement, era, tradition or physical material);
- a deliberate palette with names and hex values; no colour-count quota;
- the hero picture, described so the user can see it, and its **hero type** from `hero.md` (composition selected for the business; recent repetition is a diagnostic);
- the primary action for this business and what the visitor can do in the first frame (`primary-action.md`);
- for a real business: **where is the product or service evidence** in the first frame; complete the asset and medium decision in `photography.md` §0 before choosing concepts. Consider whether photographs would help customers judge the business; do not silently substitute illustration because sourcing is inconvenient;
- one signature moment;
- why it fits this business, in terms of the user's own answers.

Full client sites may check the direction against recent work (`better-every-time.md` §2); preview mode does not. The remainder of this paragraph applies only to requested broader exploration: present the concepts vividly in plain language. Render alternatives only if the user explicitly requested them; cheap availability is not authorization for extra previews. Let the user pick one, merge two, or redirect. Allow at most two rounds of revision; after that, recommend one and move on.

Never present the median. If a concept could belong to any business in the category, replace it.

## Phase 3 — Creative direction

Read `references/creative-direction.md` and `references/brief-template.md` now.

1. Write the **Creative Direction Paragraph** for the chosen concept: one dense paragraph of about 150–250 words (per page for multi-page sites, under a short site-wide paragraph). Use the slot order and checklist in `creative-direction.md`: name and tagline, artefact type, style anchor, ground and palette with hex values, the hero and how its images or art are sourced and composed, sections each with its own device, domain-verb interactions, delight, a typography treatment, a mobile recomposition, and one restraint sentence.
2. Attach the **Quality Contract**, the fixed engineering and finish floor from the same file, unchanged.
3. Read `references/aesthetics.md`. Build the palette with its colour rules, write the tokens to `.webdesign-start/tokens.json` and run `scripts/palette_check.py`, preserving raw output and classifying aesthetic findings under `references/design-range.md`. Record only the relevant beauty-floor decisions for the chosen direction; no forced depth, light or rotation recipe.
4. Plan the components surface by surface (`references/component-sourcing.md`), copy every promise into the build ledger, and save everything in `DESIGN-BRIEF.md` using `brief-template.md`.
5. Name the hero type, the primary action and the signature devices in the brief. Full client sites also check them against the ledger (`references/better-every-time.md`); no novelty quota or extra candidate build.
6. Show the user the paragraph, a rendered palette swatch strip (so they judge real colours, not hex codes), and a plain-language digest (what they will see on first load, what moves, what they can do). **Stop for approval.** Treat any critique as a paragraph edit, then show it again.

## Phase 4 — First frame

Read `references/craft.md`, `references/hero.md`, `references/component-sourcing.md`, `references/techniques.md`, `references/build-standards.md` and the chosen format's file in `references/formats/` now, plus the file for any format a section borrows.

Build the **first viewport plus one following section** at full finish: the real hero, restyled components, real palette, real type, real copy, any useful chosen motion, and its reduced-motion variant. Render at 1440×900 and 390×844, name the hero type, the first thing the eye lands on and the first thing the hand can do (`hero.md`), run `scripts/layout_audit.js` and classify findings under `references/design-range.md`, then run the beauty floor gate (`references/aesthetics.md` §5: palette, squint and composition checks) and the builder’s first-frame checkpoint from `references/review.md`. Reserve the one independent review for Phase 7 and carry this checkpoint evidence forward; do not start a second reviewer here. The following section must already continue the concept's world, because that is where sites most often fall back to a template. Fix and re-render affected surfaces, escalating after two attempts at the same defect without declaring it passed. Then show the screenshots to the user and name which paragraph slot each visible choice comes from. **Pause for their reaction** unless they waived the checkpoint.

## Phase 5 — Build

Build the rest of the site against the paragraph. Read `references/human-copy.md` before writing copy.

- Each section uses a form suited to its content. A quiet text section, grid, card group, table or bespoke device is valid; no decorative-device quota.
- **Build against the build ledger** in the brief: every section, interaction, delight, mobile rule and the footer. Nothing promised is left out, and every nav link resolves.
- Carry the direction coherently across relevant content, type, imagery and controls, without forcing a world metaphor or a four-system quota.
- Information follows the chosen register: integrate it into a scene when useful, or use clear panels and typography for editorial/interface designs.
- Follow the chosen format file's architecture and use the recipes in `techniques.md`. A scroll-played section in any format uses `formats/scroll-journey.md` (pinned scenes). Build each surface with the component chosen in the brief's component plan, restyled to the tokens and concept (`references/component-sourcing.md`). Where no component fits, build it from `techniques.md`.
- Write real copy in the concept's voice, the way the owner would say it: no em dashes, no stock AI phrases, varied sentence length (`references/human-copy.md`). Vary how sections open and what form each takes: the label → big heading → paragraph stack appears once at most, and no stock structure (three equal cards, numbered step row, twin pricing, accordion FAQ, dark CTA band) unless the concept puts it there (`references/layout-cadence.md`). When real content is missing, use clearly marked placeholders and list them in the report. Never write filler.
- Photography is selected and composed for the business (`references/photography.md`); crops, grids, masks, grading and full-bleed moments are optional choices, with truthful placeholder identity.
- Every selection or state changes what you see: choose a pie, and its photo, price and description change (`references/techniques.md` §9). Preload, crossfade, keyboard and touch included.
- Re-render as you go, not only at the end.

## Phase 6 — Polish

Read `references/polish.md` now. The build is complete; this pass makes it feel finished. It is a real pass, roughly a fifth of the build effort.

1. Run `scripts/copy_audit.js` (em dashes, stock phrases, tracked-label overuse, repeated section stacks) and fix every finding by rewriting (`references/human-copy.md`). Then run `scripts/layout_audit.js` at 1440×900 with default motion (eyebrows, same-shaped section openings, numbered rows, equal card groups, twin pricing, accordion FAQs, dark CTA bands, uniform reveals, stock section order) and classify findings under `references/design-range.md`; fix actual defects and document deliberate aesthetic choices (`references/layout-cadence.md`). The audit also flags a hero-sized link or button (`BIGHIT`), an extended display face at headline or numeral size (`WIDEFACE`), the formula hero (`HERO`), color/gradient emphasis in headings across the document (`HEADLINE2`) and paper ticket, receipt, stamp or tag devices (`PAPERDEV`).
2. Run `scripts/page_audit.js` at 1440×900 and 390×844. It scrolls the whole page and reports:
   - chrome collisions and floating panels over content;
   - lone words and cut-off text;
   - browser-default controls and placeholder filler;
   - repeated section blocks.
3. Capture the whole page (a screenshot every 50–75% of a viewport at both sizes, plus states and mid-animation frames). Work through the polish list:
   - chrome and layering;
   - pause-anywhere frames;
   - typography finishing;
   - every control and state;
   - consistent scale;
   - a rendering-detail pass on all illustration;
   - device fidelity (each device the paragraph names really is that thing);
   - section rhythm;
   - the last details.
4. Fix concrete defects and re-render affected surfaces. Reuse this evidence in Phase 7; no separate clean-loop quota. Stop after two correction attempts at the same defect and escalate it as unresolved. Keep a concise polish log.
5. Record deliberate aesthetic choices under `references/design-range.md`; they do not require another approval round within the brief. Unresolved factual, rights, accessibility, functional or agreed-performance defects are still blockers.

## Phase 7 — Review

Read `references/review.md` now. No parallel rankers or alternative builds.

**Preview mode:** run the one objective pass in `review.md` ("Preview mode"): facts, rights and disclosure, assets load, no overflow or cut text at 1440 and 390, links and controls work, contrast and keyboard. Fix named objective defects in the same build and recheck only what changed. Report the evidence and any blocker.

**Full client sites:** visual craft is a primary acceptance gate: an impressive, coherent, business-specific design in the real first frame, full page and mobile render, alongside the factual, rights, accessibility and functional gates. Run one focused independent rendered review when a reviewer is available, otherwise a disclosed self-review.

1. Inspect actual desktop/mobile first frames, the full scroll and relevant interaction/reduced-motion states. Reuse unchanged evidence.
2. Verify completeness, facts, rights, accessibility, functional promises and agreed performance. Preserve raw audit output; contextual aesthetic findings are not universal bans.
3. Assess composition, typography, spacing, imagery/color, coherence/business fit, detail, interaction states and mobile usefulness with concrete visual evidence, not merely “modern” or a script PASS.
4. Fix concrete weaknesses and rerun affected checks. After two attempts at the same defect, escalate with evidence; the defect remains unresolved.
5. Compare a few already available recent screenshots per `better-every-time.md` §3 and record a reusable lesson if one was learned. Report evidence, strongest craft decision, remaining weaknesses, asset provenance and blockers. Never mark unverified or failed work complete.

---

## Reference index (load progressively)

Load only the phase-relevant sections and chosen format/component needed for the current decision; reuse facts already read. “Read now” is not a requirement to ingest every linked file in full. Keep a compact brief as the handoff, not repeated source bundles. The full 100-example range is available without browsing all 100 on each build.

| File | Load at | Contains |
|---|---|---|
| `references/design-range.md` | Intake, Phase 2 and review | All 100 remain eligible; one direction; aesthetic diagnostics versus actual defects |
| `references/discovery.md` | Phase 1 | The narrowing game: hypothesis board, splitting questions, particulars, world questions, stopping rule, Discovery Notes |
| `references/registers.md` | Phases 1, 2 and 4 | World, product and interface registers: how to detect them, what each concept part means in each, light and time as tools not themes |
| `references/formats/index.md` | Phases 1–2 | Every format with its signals, the questions that split formats, all 100 gallery pages by format |
| `references/formats/<format>.md` | Phases 4–5, once chosen | One recipe per format: architecture, key mechanics, variation levers, pitfalls, signals |
| `references/strategic-loops.md` | Phase 1 (business sites) | Strategy essentials: promise, action, proof, must-have content per site type |
| `references/research.md` | When the user names sites or wants inspiration | Learning from references without cloning; the gallery as a study set |
| `references/concept.md` | Phase 2 | Concept generation from the hypothesis board, style anchors, the diversity grid, silhouettes |
| `references/creative-direction.md` | Phase 3 | The paragraph template, checklist, worked examples, Quality Contract, prompt-only delivery |
| `references/brief-template.md` | Phase 3 | `DESIGN-BRIEF.md` structure |
| `references/craft.md` | Phases 2 and 4–5 | Art direction: governing idea, hero composition, drawn-scene readability, deriving palette and type from the business, copy, motion |
| `references/techniques.md` | Phases 4–5 | Code recipes: texture, light, drawn illustration, type, motion, signature objects, canvas, photographs in the interface and selections that change the content |
| `references/polish.md` | Phase 6 | The last layer: chrome and layering, pause-anywhere frames, typography finishing, controls and states, scale, rendering detail, device fidelity, section rhythm; uses `scripts/page_audit.js` |
| `references/aesthetics.md` | Phases 3, 4, 6 and 7 | The beauty floor: colour harmony, depth and light, composition and geometry, gallery calibration, the gate; uses `scripts/palette_check.py`, `scripts/squint_check.py`, `scripts/composition_audit.js` |
| `references/build-standards.md` | Phase 4 and before hand-off | Build modes, stack adaptation, performance, accessibility, reduced motion, honesty, the first-pass checklist |
| `references/component-sourcing.md` | Phases 3–5 | Modern component sources, choosing per surface, restyling, overused effects, build-mode notes |
| `references/human-copy.md` | Phases 3, 5, 6 and 7 | Human copy and layout cadence: no em dashes, no stock AI phrases, tracked labels as metadata only, varied section openings; uses `scripts/copy_audit.js` |
| `references/layout-cadence.md` | Phases 3, 5, 6 and 7 | Each section takes its form from the concept; varied openings, scale and rhythm; the structural AI tells and their fixes (including `HERO`, `HEADLINE2`, `PAPERDEV`); uses `scripts/layout_audit.js` |
| `references/hero.md` | Phases 2, 3, 4 and 7 | Hero composition and generic-execution diagnostics; a catalogue of real hero types tied to concept and format; the questions that find one; uses `HERO` and `HEADLINE2` in `scripts/layout_audit.js` |
| `references/primary-action.md` | Phases 1, 3, 4 and 7 | Business type to primary action to where the phone belongs (florist, bakery, restaurant, trades, emergency trades, salon, gym, retail and more); never phone by default |
| `references/photography.md` | Phases 2 to 7 | Photographs as design: choosing a set, finding matching sets, crops and masks, cut-outs, scale, grade, sequences, responding to the interface, technical floor |
| `references/better-every-time.md` | Full client sites: Phases 0, 2, 3 and 7 | Portfolio ledger, resemblance check and retro (not used in preview mode) |
| `references/review.md` | Phases 4 and 7 | Preview-mode objective pass; for client sites the screenshot loop, first-frame test, craft rubric, report format |

