# Changelog

## 6.1.0 — 2026-12-04

- New design directions specify the main action's visible treatment and how consecutive sections connect. Compare applicable library candidates and use their visible strengths in the action. Give each section a reading structure suited to its content.
- New `design_evidence_version: 2` records require these judgments in the bounded prompt critique. Preview and client builds also record screenshot-backed observations at the representative journey and final review. Version 1 keeps its original receipt requirements and both versions use the same fixed Business Quality Contract.

## 6.0.0 — 2026-12-04

New runs use adaptive discovery and a representative visitor journey. This is a major release because the updated Business Quality Contract and checker require fresh evidence for bundles prepared under 5.0.0. Keep historical runs with their original checker.

- **Adaptive discovery.** Preview, client and prompt-only routes read the brief first, ask zero to five consequential questions, and carry the resulting decisions into research and the prompt. Clear briefs proceed immediately.
- **A representative journey before the full build.** Preview and client builds render the opening, next section and result of the primary action in the same implementation before extending it. Client feedback waivers are separate from builder inspection. Visual findings need evidence addressing the concern, including any `HERO` warning still present in the final client audit.
- **Components by behavior.** Plain semantic links, readings and notes have a scoped native path. An explained composition can supply depth. New design records carry `design_evidence_version: 1`. The component handoff version remains 2.

A fresh salon build used library components for 12 of 13 surfaces and still came out sparse. Its direction read "a page at the size of the salon… the page's candour is the design", gave two services two empty plates, filled a section with what was not known, explained a decorative pattern in the hero, and used no photographs.

- **Size the page to the visitor, not the facts.** Facts limit claims, never scope or concept. The direction builds the sections a visitor of this business type expects and fills them under the unknowns rule. Honesty is the floor, never the idea.
- **Disclosures have one quiet home each:** the preview label once in the header or footer, the not-sent notice beside its submit button, sample labels on sample blocks, captions on stand-in photos, credits in the footer.
- **Contract clause 6 rewritten** (a deliberate change to the fixed contract bytes, as in 5.0.0): captions only for stand-ins that could be taken for this business's work, room or people. Decorative patterns, textures and backgrounds need none. Bundles holding the old clause fail the contract check and need a fresh bundle.
- **Two new prompt-critique checks, `content_scale` and `depth`,** fail a fact-sized or honesty-as-concept direction and a flat ground with no layers before anything is built.
- **Stand-in photos you can actually get.** `scripts/stand_in_photos.py` searches Wikimedia Commons for commercially usable photos (CC0 and public domain first, CC BY/BY-SA with credit) and fetches the chosen ones into the site's assets with a credit receipt. Finding code `PHOTOS` checks each photo is present, unchanged, openly licensed and credited.

The next salon build, with photographs and library components, still looked generated: Fraunces and Instrument Sans at regular weight, and sections whose content used about a quarter of the width.

- **Faces AI-built sites default to are refused.** `scripts/overused_fonts.json` lists them (Inter, Fraunces, Instrument Sans, Playfair Display, DM Sans, Space Grotesk and others). `run_check.py` fails a direction that names one and a build that embeds one (finding code `TYPEFACE`), unless the run record quotes the user asking for that face in `font_request`. The list says what not to default to; it is not a menu.
- **The direction sets type, not just names it:** family, weight, width, size at 1440 and 390, tracking and case, taken from the business's own signals, with a stated job for the display face. It also says what fills each section's width at 1440. Two new critique checks, `type` and `width`, enforce both before the build.
- **Contract clauses 3 and 10 extended** (a deliberate change to the fixed contract bytes): the builder sets the faces exactly as directed, and every section uses the width at 1440. Bundles holding the old clauses fail the contract check and need a fresh bundle.
- **`scripts/fill_audit.js` measures empty space** in the preview's objective check, at 1440×900 and 390×844 (finding code `FILL`; results saved in `objective_check.fill`). It scrolls the page and marks only text, images, media and controls. Empty cards, faint overlays and section backgrounds do not count, and sticky or pinned sections count where the visitor sees them. It reports thin screens (`FILL`), a narrow content band (`SPAN`) and long empty runs (`VOID`). The 5.0.0 coverage metric failed because it counted backgrounds and measured only at scroll zero. This one flags all three sparse salon previews at 1440; across 20 gallery pages at both sizes, 3 of 40 measurements were borderline. Open findings are fixed and rerun, or the run ends unresolved.

The salon build that followed had strong type and full-width photographs, but its sections were about its concept: "What the two chairs are for", "How the time goes", "The room". It had no prices, no stylists and no hours. Its research had named "two chairs" as the only differentiator and built the page on it, and it dropped every section whose facts were unknown.

- **Sections come from the industry.** Research now opens at least three real sites of the business's kind and records the sections each one shows (`industry_sites`). The page carries the recurring ones (`visitor_sections`) under the headings visitors look for. The governing idea shapes the look, voice and composition, never the section list or the headings. A differentiator shapes the look, not the structure. `AGENTS.md` principle 8 now limits "singularity" to the look.
- **An unknown fact never removes its section.** Prices become a labelled sample price list, stylists become sample profiles, hours become a sample week. Each `visitor_sections` entry says whether it is filled from facts, a sample or general trade knowledge.
- **Receipts:** finding code `SECTIONS` checks the industry sites (three distinct hosts, sections recorded, each planned section traced to them). It also checks that every planned heading is visible in the render: `fill_audit.js` now records `headingTexts`, and the 1440 output is compared with the plan. Finding code `SELFTALK` refuses explicit copy about what the page knows ("aren't settled yet", "not set for this preview", "there is no list"). It reads the site's own source and the built HTML, skipping comments and the compiled library bundle. It flags all three earlier salon builds; the required not-sent notice and labelled samples pass. Contract clause 10 adds that copy is about the business, never about what the page knows or leaves out.
- The agent evaluation may now use web search, since research needs it.

## 5.0.0 — 2026-11-01

Three previews built from loose spoken requests (a beach coffee bar, mountain cabins, a performance bike shop) passed every receipt and still fell short of the gallery: the installed skill had no component library, the cabin rendered in a system Palatino the owner called ugly, and nothing in preview mode looked at whether the page was as finished as the pages it learned from.

- **Real fonts by default.** Business Quality Contract clause 3 now asks for licensed web fonts embedded in the build (for example `@fontsource`), with a system stack only when the user asks for no font files. This is a deliberate change to the fixed contract bytes; `prompt_contract_version` stays 2, so bundles written with the old clause 3 fail the contract check and need a fresh bundle. `craft.md` §9 drops its menu of system stacks and explains what they render on Windows and Android; the `build-standards.md` token example no longer names a system stack, and first-pass check 1 fails a page that runs on system fonts unless the user asked for that.
- **Reference parity in preview mode.** After the six objective checks, the preview is compared once with the gallery pages the run studied, at the same size, on six fixed axes: finished at load, crafted detail, type, below the fold, depth and content. Gaps are fixed in the same build within the same direction, two attempts each, or the run ends unresolved. `objective_check.parity` holds the receipts (reference screenshots that must be this run's gallery picks, a verdict and observation per axis, a fix and result per gap); finding code `PARITY`. This replaces "no benchmark comparison" for previews; past-work comparison, ledgers, rankings and second directions remain client-site only or excluded.
- **Unknowns are designed, not left as holes.** The direction now decides how each section looks finished while most facts are unknown: labelled sample content in its real shape, research-backed general content, and unknown contact facts folded into one compact line instead of sections of bracketed fields.
- Calibration note: the client-site `layout_audit.js` was tried as the preview fix and rejected after it reported more "AI tells" on the gallery's own coffee page than on any of the three previews; a screen-coverage metric was also tried and did not separate the gallery from the previews.

### Also in 5.0.0 (component library)

- **Vendored component library.** `webdesign-start/components/` now holds about 2,300 components from 14 MIT libraries (React + Tailwind: shadcn/ui, BoardUI free, coss ui, Magic UI, Motion Primitives, Cult UI, Kokonut UI, Eldora UI, SmoothUI, Tailark, Kibo UI, UI Layouts; HTML: HyperUI, Pines), with licences, upstream commits and per-item digests, sorted into 18 categories of our own. `CATALOG.md` indexes one file per category. BoardUI is one library among them instead of the only source, because its catalog covers dashboards and agent interfaces but not most small-business surfaces.
- **Sites are built from the library.** Two unprompted salon test builds read the catalog and still hand-built every surface. Each excuse traced to the skill: the stack was fixed as hand-written HTML before looking, HTML snippets had no Tailwind in a single file, the direction was written custom first, and a line exempted hero mechanisms. Fixes:
  - **Site starter:** `components/starter/` (Vite + React + Tailwind v4, compiled to one self-contained `index.html`) is the default single-file build. `components scaffold` creates it, and `components add` installs items with rewritten imports, merged CSS and npm dependencies.
  - **Choose components in the direction:** they are picked while writing the direction, and the paragraph names each chosen catalog id.
  - **Native needs an objective `reason_code`:** `no-match`, `honesty`, `accessibility` or `licence`.
  - **React items must be considered,** and every page needs a depth-layer item unless the user's request for a plain page is quoted.
  - **The build must prove use:** site files import each item, tokens were replaced, and `site/dist/index.html` is self-contained.

  Verified with a real build: 13 components from 10 libraries compile into one 1 MB file that renders and works with no network requests. All 1,987 React items install offline; the 42 whose upstream never published imported files are flagged and hidden.
- **Components are looked up, not just permitted.** The `components` step lists the page's surfaces, the catalog items considered for each, and a choice per surface; going native needs its own reason per surface, and copied or empty reasons fail. Library sources must be byte-identical to the vendored files. Integrated files must differ from the upstream copies (no demo styling); React items need a compile receipt. New `run_check.py components find|add|appendix` commands copy items and their requirements with receipts and write the hash-bound appendix.
- `component_handoff_version: 2` for new preview/client run records; version 1 receipts (BoardUI-only) are refreshed with real evidence, never migrated. The fixed Business Quality Contract and prompt-contract version 2 are unchanged.
- Maintainer tool `tools/vendor_components.py` (`fetch` refreshes from upstream registries and repositories, `index` recategorizes offline).
- Tests write fixtures in binary-exact UTF-8, so the run-check suites pass on Windows (they failed on CRLF and cp1252 before).
- Permit multi-file React/Tailwind source and compiled static delivery without discarding the existing native/static path. No Pro activation, dependency-policy relaxation, merge or deployment is implied.

## 4.0.0 — 2026-10-26

- Separate prompt-only author execution limits from eventual builder instructions; render QA applies when implementing, never to a prompt artifact. Route-aware initialization directs prompt-only delivery to the final check, not the preview/client contract gate.

- Preserve the REA-inspired harness while requiring compact researched brief, transformed reference principles, one concrete direction and one bounded prebuild critique. Evidence hashes bind research, synthesis and final prompt; inferences and unknowns remain distinct from factual content.
- Remove creative word/color/interaction/device quotas. The fixed Business Quality Contract clause 10 now permits useful repeated patterns within a coherent direction instead of demanding a new device in every section. Other clauses are unchanged. Preview final review remains objective-only; no additional customer build or new live craft gate is enabled.
- Add cross-category prompt evaluation guidance, fixtures and explicit distinction between procedural passes, judged prompt quality and actual rendered fidelity.
- Design records require `prompt_contract_version: 2`; old records need real new evidence, not fabricated migration. This is a major release because the required receipt fields and canonical contract are incompatible with v3.1 consumers. Pinned consumers (including semantic broker adapters) require separately tested contract/checker integration; publishing the source does not verify installation or runtime adoption.

## 3.1.0 — 2026-10-22

Procedures leave receipts. Workflow addition, no gate removed: every request now opens a run record first, the build waits for a pre-build gate, and the work is finished only when the end gate is clean or honestly reported as unverified. Ideas adapted from the procedure harness in [morluto/rea](https://github.com/morluto/rea) (MIT); no code copied.

- New `scripts/run_check.py` (standard library). `init <route>` (preview, client, small-change, audit, prompt-only) writes `.webdesign-start/run.json` and prints that request's checklist. `check` verifies each step's receipt instead of trusting the model's memory: the updater's JSON output; every fact with a real source and unknowns listed; two or three gallery picks whose prompt text was really fetched and saved, with the real file's `=== PROMPT`, `=== DESCRIPTION ===` and `=== MAJOR VISUAL TECHNIQUES ===` sections (this catches the silent 14-byte "404: Not Found" that `curl -sL` saves for a wrong page number; a summary needs a stated reason); a 150-250 word paragraph with hex colours and a quoted name; the Business Quality Contract byte-identical in the builder bundle; screenshots whose actual image size is 1440×900 and 390×844 (retina multiples accepted); all nine first-pass and six preview checks with evidence; no third fix attempt; and no `ready` while anything is open, failed or unverified. `check --through contract` is the pre-build gate. Added to `REQUIRED_PATHS`.
- SKILL.md: the run record section and gates; three new standing rules (never fill in the business for the user; keep known, inferred and unknown apart, so a search that found nothing is an unknown; no blind retries of a failed step). The updater's output now goes into the record, so a skipped update is visible.
- Reference hooks: the step ids are named where each checklist lives (`build-standards.md`, `review.md`, `polish.md`, `creative-direction.md` prompt-only delivery). Adapters and the universal prompt open and close the run record.
- New tests: `tests/bundle_check.py` (copied-install integrity: referenced files exist in the bundle, required paths, VERSION and changelog agree, one contract, no tracked file names an ignored one), `tests/run_check_test.py` (25 cases: a complete run passes, each faked or skipped step fails with its own code), and `tests/agent-eval/` (five scenarios run by a fresh Claude Code agent in a disposable workspace with only the tracked skill, graded from observed files, procedure order and an independent re-run of the run-record check; grader self-tests on synthetic transcripts).


## 3.0.0 — 2026-10-15

Prompt-first restructure. Workflow change: the default path (and preview mode) is now facts, pick two or three gallery pages, one creative-direction paragraph, the fixed Business Quality Contract, one build from that bundle, one objective check. Client sites keep discovery, the paragraph approval gate, the first-frame checkpoint, polish and the full review; the old Phase 1–7 numbers survive only for client sites.

- New `references/gallery.md`: all 100 gallery pages with links to each prompt, our own one-line summaries, format, local-business fit, a shortlist by business type and a pick guide. Lookup order for the prompt text: a local mirror (`data/cache/gallery-prompts/` or `WEBDESIGN_GALLERY_DIR`), the raw GitHub link, then the summaries. No gallery text is copied into the skill (the gallery has no licence).
- `creative-direction.md` rewritten: how the gallery prompts are written, in our words; the paragraph slots; the builder bundle (paragraph, contract, verified facts, build line, handed to a fresh builder context); two original examples. **The fixed Quality Contract (11 clauses) is replaced by a shorter fixed Business Quality Contract (10 clauses)** for real local businesses: verified facts only, first screen at 390x844, fonts that load, no sideways scroll from 360px, legible text, honest art labels, usable controls, calm motion, self-contained file, beautiful and original.
- SKILL.md cut from about 5,100 to about 1,400 words. Discovery, concepts, registers, design-range, formats index and the portfolio ledger reduced to short client-site notes; the exploration spread, three-concept presentation, diversity grid and hypothesis board are removed.
- Removed `scripts/contact_sheet.py` (blind-ranking utility). Preview mode keeps the one objective pass; keeps the 2.10.0 first-pass checklist, palette and type from business signals, and verified-facts rule.
- Adapters, README and AGENTS.md updated. No `REQUIRED_PATHS` file was removed or renamed.


## 2.10.0 — 2026-10-15

- Add a first-pass checklist (`build-standards.md`) for the defects that most often fail a first build: declared fonts that never load under the delivery CSP or offline wrapper, horizontal overflow at phone widths (and why `overflow-x:hidden` on `html`/`body` is not a fix), unreadably small disclosures, unsupported claims, page/assets-note mismatches, drawn art that misreads, unverified outbound links.
- Derive palette and type from the business's own signals (sign colours, trade materials, place, audience, signage lettering) with each role traced to a signal (`craft.md` §8–9), instead of comparing with other sites. Add a drawn-scene readability test (`craft.md` §3) and an only-verified-facts rule covering payment, booking and response claims (`human-copy.md` §2b).
- Preview mode (speculative builds) no longer compares with recent work, other sites or a benchmark, reads or writes no ledger, and reviews once on six objective checks (facts, rights and disclosure, assets load, no overflow or cut text at 1440 and 390, links and controls, contrast and keyboard). Named defects get targeted fixes in the same build; taste and resemblance never trigger a redesign. Full client sites keep the ledger, recent-work check, craft rubric and approval checkpoints. Quality Contract and phase gates unchanged.


## 2.9.0 — 2026-10-13

- Replace mandatory palette, depth, texture and composition recipes with business-fit craft decisions; remove the warm-neutral/red/serif ledger default. All 100 references and familiar/two-tone designs remain eligible.
- Record one compact direction and assess resemblance using a few existing recent screenshots inside the same final review. No alternative builds, benchmark victories or extra review loops.
- Align brief, concept, craft and workflow instructions; support licensed local/embedded fonts and photographs without weakening rights, CSP or truthful-placeholder requirements. Approval sequence and fixed Quality Contract are unchanged.
- Extend HEADLINE2 to mounted visible headings across the document with locations and counts, preserving detection thresholds and contextual interpretation. Add rendered desktop/mobile regression coverage.


All notable changes to the webdesign-start skill. Versions follow semver: major = workflow-breaking restructure, minor = new rules/sections/capabilities, patch = fixes and wording.

## 2.8.0 — 2026-10-10

- Pair business-appropriate reference art direction with compatible, deliberately styled components. Add a researched GitHub source shortlist, source/license/stack checks, truthful loading feedback and progressive-enhancement/performance safeguards; no mandatory library or effect quota.
- Deliberately strengthen Quality Contract clause 10: make impressive business-specific rendered craft a primary acceptance gate, alongside factual, rights, accessibility and functional requirements. Generic or unfinished output cannot pass on technical checks alone.
- Replace contradictory fixed-style review checklists with an evidence-based rendered craft rubric across desktop/mobile/full scroll and relevant states. One focused independent review when available, disclosed self-review fallback, no ranking tournament or extra preview builds.
- Make reusable retros conditional on an actual lesson; no mandatory repository edits or release per preview.
- Bound repeated correction to two attempts per defect before unresolved escalation. Hard facts, rights, accessibility and functional failures remain blockers; subjective aesthetics are judged against the chosen direction rather than one template.

## 2.7.0 — 2026-10-10

- Restore the full 100-example reference range with `design-range.md`: style recipes and aesthetic audit codes are contextual diagnostics, not universal bans. Flat/graphic surfaces, grids, multiple accents, expressive type and conventional compositions remain available. Preserve real truthfulness, rights, accessibility, mobile, functional and agreed-performance blockers.
- Quality Contract clauses 2–3 and 10–11 deliberately become medium/layout/motion-neutral; no decorative-system, aesthetic-formula or bespoke-interaction quotas. Clauses 4 and 6 explicitly allow accessible scoped horizontal experiences and appropriate canvas/WebGL/SVG animation. All styles are possible inspiration, not universally suitable for every business.

- Default real-business/preview workflow chooses one fitting direction and builds one preview. No required three candidates, parallel alternatives, blind-ranker tournaments or minimum QA-loop count; wider exploration is explicit opt-in. Retain one focused factual/rights/accessibility/mobile/functional pass and targeted rechecks.
- Real-business concepts now begin with an asset/medium decision: customer visual needs, verified rights, authentic versus illustrative images and mobile crops. Photography guidance is loaded even when no photos have yet been supplied.
- Quality references do not impose their medium. Compare recent renders and record composition, section rhythm and visual medium; assess credibility and usefulness alongside finish.
- Remove mandatory photographic masks/full-bleed counts in favor of concept-driven choices. Clarify truthful, visibly disclosed stand-ins and prohibit fabricated business evidence.
- Quality Contract clause 1 deliberately changes: image treatment is concept-dependent, with asset rights and truthful identity recorded. Core phase sequence and user approval gates remain unchanged; comparison tournaments are replaced by contextual review. Release 2.7.0 updates the orchestrator, references, README and brief template consistently.

## 2.6.3 — 2026-10-08

- **`techniques.md` §7 wipe:** each side of a compare image shows its whole composition (fit the full frame over a blurred copy, captions in their own strip, phone screenshot on phones), never a clipped crop with cut-off UI. Rest the line where both sides read.
- **`polish.md` §3b:** never animate opacity on reading text; slide with `transform`, full colour at rest, only under `prefers-reduced-motion: no-preference`. New audit code `FADED` in `layout_audit.js` (6+ words of text at computed opacity 0.05 to 0.6 at load); `layout-cadence.md` table updated.

## 2.6.2 — 2026-10-08

Six notes from an owner review of a studio's own live site, written back as general rules. The site passed every audit and still had a hero picture that opened a dialog on any click, a white-screen hero frame, a wipe whose caption stayed whole under the line, an ultra-wide face on the headline and the price, and process copy that led with the studio's tooling.

- **`hero.md`: large areas are never click targets.** A hero picture or background never navigates or opens a dialog; only explicit, labelled controls and visible prints do. New audit code `BIGHIT` in `layout_audit.js` (a link or button covering more than half the first screen). `techniques.md` §7 repeats it for the hand of cards.
- **`polish.md` §4b + new `scripts/blank_check.py`:** art made from screenshots or generated is checked for near-blank frames (low variance or one tone over half the frame) before use, then looked at.
- **`techniques.md` §7: before and after wipe.** Captions belong to their side and are clipped with it (no z-index above the clipping layer); drags must survive native image drag (`-webkit-user-drag: none`, `preventDefault` on pointerdown); pick a sample the viewer wants to look at.
- **`polish.md` §3: wide and extended display faces** are not for multi-line headlines or giant numerals (readable serif or normal-width grotesk, lining figures, sensible numeral size); a headline over imagery passes a legibility check at 390 and 1440. New audit code `WIDEFACE` (measured letter width over 0.64em at display size) plus a review item for what cannot be detected.
- **`human-copy.md` §3b: do not advertise the tooling.** Marketing copy, headings, lane labels and meta descriptions do not lead with AI or automation unless the client asks; process copy is in the plural first person; stay truthful and brief when asked directly.
- `review.md` failure list, `layout-cadence.md` table, README, AGENTS.md and SKILL.md Phase 7 updated.

## 2.6.1 — 2026-10-08

Written back from rebuilding a studio's own site (a fan of the studio's sample sites as the hero), which ranked fourth of five in a blind first-frame review before it was fixed.

- **New `scripts/contact_sheet.py`:** a lettered contact sheet of first frames, optionally shuffled (`--blind`, key printed separately), for the side-by-side ranking in `better-every-time.md` §3. The section now says how to run the blind check and that ranking below an earlier site is a loss.
- **`better-every-time.md`: ledger hygiene** for workspaces where several agents or sessions build at once (append, never replace, never restore a shared ledger from git, merge blocks and say so).
- **`techniques.md` §7: a hand of cards you run a pointer along:** fixed slots mapped from the pointer's x position (never hit-test moving cards), cards built at popped size and scaled down at rest (crisp text), one spring per card, a form-holding card that freezes the scrub, a coverflow layout for phones, keyboard and touch rules (only `:focus-visible` may select), idle advance and reduced motion, a caption band over the card bottoms.
- **`hero.md`:** a "hand of the work" row in the catalogue, and a note on when `HERO` fires on a page that is not a formula hero (interactive diagrams made of buttons under a subline; a one-line headline of 40px or less with no subline passes by design).
- **`polish.md` §3:** wide display faces leave lone words at 390px; size phone headlines from the face and set the desktop measure in `em`; a non-breaking space does not satisfy `WIDOW`.
- **`primary-action.md`:** a web studio or agency selling on spec (free sample by email, the work first; no phone if the studio works by email only).
- README, AGENTS.md (repository map, lessons) and SKILL.md Phase 7 mention the script.

## 2.6.0 — 2026-10-08

Sites stop looking like each other, and each one has to beat the last. From an owner review of 16 sites that passed every copy, page and layout audit and still felt alike: "every single website has such a big and clearly AI written call to action at the top with the subtext underneath it", the phone number prioritised even for a flower shop that sells online, square generic stock bread that did not fit the flow, a pie list that never changed the picture, and the same ticket, stamp and tag devices across sites.

- **The formula hero is named and banned** (new `references/hero.md`): a big headline, a one-paragraph subline and one or two buttons beside an image is never the dominant composition of the first frame. A catalogue of twelve real hero types tied to concept and format (a product you can touch, a full-bleed photograph with one line, an editorial cover, a working tool, a scene, a board or menu that is the hero, video, a poster with no button, split doors, a live board, a route, a close-up), with the questions that find one. Each concept names its hero type.
- **New audit codes in `scripts/layout_audit.js`:** `HERO` (headline of 44px or more, a 6 to 70 word subline and one to four buttons in one column, with no poster-scale type, no tool, no larger type elsewhere; calibrated on 16 shipped sites, 13 fail, and on fixtures for each passing hero type), `HEADLINE2` (a two-tone, gradient or dimmed word in the headline) and `PAPERDEV` (two or more paper ticket, receipt, stamp or tag devices). Now 24 codes. These three are not exceptions to grant.
- **Primary action from how customers buy** (new `references/primary-action.md`; `strategic-loops.md`, `discovery.md`): a table from business type to primary action to where the phone belongs (florist, bakery, restaurant, scheduled and emergency trades, salon, gym, clinic, retail, venue and more). The phone is never the default; it stays correct and tappable and is primary only where calling really is how the business is bought.
- **Photography art direction** (new `references/photography.md`; `craft.md`, `polish.md`, `build-standards.md`): choosing photos as a matched set (light, angle, palette), finding sets by photographer or collection, concept-driven crops and masks, cut-outs, scale contrast, one grade, sequences, no uniform grid, photos that respond to the interface, a technical floor, and selection sets.
- **Interactions change the content** (`techniques.md` §9, `review.md`, `polish.md`): recipes for a selection that swaps photo, price and description (tested), hover and focus previews, service pickers, variants, shaped crops, cut-outs behind type, one grade across a set, and a scroll-driven crop; review clicks every selectable item.
- **Better every time** (new `references/better-every-time.md`; Phase 0, 2, 3 and 7): a portfolio ledger (`.webdesign-start/ledger.md` or a user-level path), a no-repeat rule (hero type against the last 4, a device in no more than 2 of the last 10), a mandatory side-by-side against the 2 or 3 best earlier sites that the new site must win on the first frame and one signature moment, and a retro that writes at least one concrete improvement back into the skill. The report gains Hero and action, Photography and interactions, Portfolio, Side-by-side and Retro lines.
- **Quality Contract (deliberate change, items 1, 3 and 10):** photography is art-directed and stock is a labelled stand-in (was "no stock imagery"); the first frame is an experience, never the formula, with the primary action the business's customers use; no repeated hero type or device, and selections change what is shown.
- **SKILL.md:** principles 10 to 14, Phase 0 reads the ledger, Phase 2 concepts carry a hero type, primary action and "where is the product?" (at least one photography-led or product-led concept for a real business), Phase 7 ends with the final step. `concept.md` adds hero type to the diversity grid and the house look; `brief-template.md` adds Hero, action and portfolio. Formats `product-showcase`, `collection-cabinet`, `maker-tool`, `heritage-brand`, `poster-type`, `living-scene` and `editorial-longread` gain pitfalls; README, AGENTS.md and all adapters updated.

## 2.5.0 — 2026-10-08

Sites stop reading as AI templates in structure, not only in words. v2.4.0 fixed em dashes and stock phrases, but redesigned sites still looked machine-made: every section opened with a tracked label, a giant headline and a grey subline, followed by three equal cards, a numbered step row, twin price cards, an accordion FAQ and a dark closing band, always in the order hero, services, about, process, call to action.

- **New `scripts/layout_audit.js`:** an in-page audit (same calling convention and output as `copy_audit.js`, computed styles only) with 21 finding codes: `EYEBROW`, `SUBLINE`, `OPENER`, `HEADINGS`, `TWOCOL`, `PILLS`, `TICKS`, `NUMROW`, `NUP`, `TWIN`, `FAQ`, `CTABAND`, `FOOTMARK`, `HMONO`, `SCALE`, `REVEAL`, `MOCKUP`, `ALTERNATE`, `TESTIMONIAL`, `ORDER`, `PADDING`. It is a separate script from `copy_audit.js` because it reads layout, not text. Run at 1440×900 with default motion and no prior scrolling (`REVEAL` needs to see what is hidden at load). Thresholds were tuned on ten AI-looking builds against the same ten redesigned.
- **New `references/layout-cadence.md`:** the principle (each section takes its form from the concept's objects; vary openings, scale and rhythm; order sections by the visitor's decision), a table of every tell and its fix, and how to treat remaining findings (name the reason in the report).
- **Gates:** Phase 6 and Phase 7 require `layout_audit.js` alongside `copy_audit.js` and `page_audit.js`. Review report names remaining findings. New sameness tell "Template structure". Core principle 8 and the Phase 5 copy bullet now cover structure.
- `human-copy.md`, `polish.md`, `craft.md`, README, AGENTS.md and all adapters point to the new file and script.

## 2.4.0 — 2026-10-08

Sites stop reading as AI-written. From a review of 13 real builds where the owner's verdict was "they still scream AI": em dashes everywhere, the same stock phrasing, and a tiny tracked label over a giant headline over a grey paragraph in every section.

- **New `references/human-copy.md`:** punctuation (no em dashes or dash-like hyphens in visible copy; ranges written as "9 to 5"), stock AI phrases to avoid and what to write instead, and layout cadence (the label → big heading → paragraph stack at most once, tracked uppercase labels only for real metadata and at most 3–4 per page, varied section openings).
- **New `scripts/copy_audit.js`:** in-page audit reporting DASH, RANGE, PHRASE, LABELS, STACK and SLOGAN findings. Required clean in Phase 6 and Phase 7.
- **Craft change:** "Extreme scale contrast" with 10–12px tracked labels is replaced by "Scale with purpose"; genre kickers are optional and rare. The label voice is used only for real metadata.
- **Review:** two new sameness tells, "AI copy" and "The eyebrow stack everywhere".
- **Quality Contract item 8** (deliberate change): honest content is also written the way a person talks, with no em dashes, no stock AI phrases and varied section openings.
- New core principle in SKILL.md: "Written by a person." Adapters updated.

## 2.3.0 — 2026-09-24

Discovery opens up, and sites are no longer all "worlds" themed on the time of day.

- **Registers** (`references/registers.md`): every site is settled early as **world** (a place, story or object), **product** (an Apple-style launch) or **interface** (a dashboard or app). Concept parts, craft rules, depth and motion adapt to the register, and all three concepts stay in the user's register.
- **New formats:** `product-film.md` (Apple-style launch: studio-lit product, one truth per pinned chapter, proof numbers, finishes, compare table) and `app-interface.md` (dashboards and product apps: a real design system, the one number first, designed states, command palette, honest demo data). Now 25 formats.
- **Exploration spread:** right after the fundamentals, discovery shows 8 very different ideas for the user's subject, each a different experience from the gallery. The gallery's pages are now grouped into 21 experiences (play, make, generate, flip, learn how it works, watch live data, a product launch and more), each with gallery examples. Picks steer the concepts, and every picked idea must appear in one.
- **Light and time are tools, not themes:** "when is it?" is no longer a default question. Time of day may theme at most one concept, and only when time is genuinely the subject. Unrequested time-of-day theming and a wrong register are new sameness tells. Examples throughout were rewritten without dawn, dusk or night themes, including new worked paragraphs for a product film and an app dashboard.
- **Discovery questions for each register:** product questions (the one thing it does best, what to see first, the product asset) and interface questions (who uses it, the one number, density, light or dark).

## 2.2.0 — 2026-09-24

The polish layer, from a critique of the second real build (a car-rental site that was strong but a notch below the gallery).

- **New Phase 6 — Polish** (`references/polish.md`); review moves to Phase 7. The pass covers:
  - chrome and layering, with clear zones and a lane for floating UI;
  - pause-anywhere frames: no half-rolled digits, overlapping sprites or layout shift;
  - typography finishing: balanced and pretty wrapping, no lone words or wrapping labels, real typographic characters, non-breaking unit spaces;
  - every control styled, and every state designed;
  - one scale per scene;
  - a rendering-detail pass for illustration: shading where surfaces meet, edge light, material variety, secondary detail, authored night states;
  - device fidelity;
  - section rhythm;
  - the last details.
- **New `scripts/page_audit.js`.** It scrolls the whole page and reports:
  - text passing under fixed chrome with no backing;
  - floating panels hiding content;
  - lone last words and cut-off text;
  - browser-default controls and placeholder filler;
  - four or more sections in a row built from the same block.

  Calibrated on gallery pages so their known-good choices (hidden native inputs with custom visuals, open scene zones) don't trip it.
- **Gates run through the whole page:**
  - screenshots every 50–75% of a viewport;
  - `palette_check.py` takes many screenshots;
  - `squint_check.py` runs on each set piece's opening frame;
  - gallery calibration scrolls the whole page side by side.
- **Loopholes closed:**
  - the squint check rejects focal areas over 40 of 160 cells;
  - check exceptions must be agreed with the user and recorded in the brief, never self-granted.
- **New rules:**
  - device fidelity: a named device must be that thing, not a card standing in for it; it has its own row in the slot audit;
  - section rhythm: vary every 2–3 sections, never four identical in a row, and a full-bleed set piece about every three screens.

## 2.1.0 — 2026-09-23

Lessons from the first real build (a bakery site that came out boxy, unfinished and partly generic), plus a shift to modern, component-rich sites.

- **Components are a core ingredient again.** `component-sourcing.md` now covers modern sources (shadcn/ui, Aceternity UI, Magic UI, React Bits, Motion Primitives, Origin UI, beUI, Uiverse, ThreeUI, GSAP, Motion). It covers choosing per surface, restyling every component to the site's tokens and concept, and a list of overused effects. The brief gets a component plan, and the paragraph names its key components. Quality Contract clause 1 is now "Crafted, not assembled".
- **Contemporary by default.** Sites use today's design language unless the user asks for a period, heritage or illustrated style. Discovery asks "period or modern?" when the user says vintage or classic. Style anchors, examples and world questions no longer lean vintage.
- **Build mode is asked each time:** a single file (online, or an offline variant with system fonts) or a full project. Web fonts and small CDN libraries are allowed in single-file mode.
- **Completeness gate:** a dead-link and empty-section check plus a build ledger of every promise in the paragraph, checked before any visual review. Nothing may be logged as done without being seen.
- **Cold critique:** each review loop includes an art-director critique made without reading the brief, by a separate reviewer where the environment allows.
- **New craft rules and review tests:**
  - scenes, not diagrams (the boxy trap), with silhouette and squint tests and no dead zones;
  - information lives inside the world, not in cards pasted over art;
  - the idea survives the scroll;
  - lettering traditions are more than a font with effects;
  - objects, not clip art;
  - say each fact once per screen.
- **The beauty floor** (`aesthetics.md`), measured on all 100 gallery pages and tested against the failed build:
  - **Colour:** one accent hue, families separated by value, tinted neutrals, ramps that lean yellow as they lighten, warm colours on dark grounds used as light, and 11 named clashes.
  - **Depth and light:** a depth family per surface, at least 5 depth cues in a hero, one key light declared as tokens, a five-level elevation scale, grounded objects, one projection and horizon, and no near-axis angles.
  - **Composition and geometry:** exact or clearly off-centre focal points, one gutter, no near-miss edges, a real type scale, 0–2 radii, declared rotation only, and curved text only on drawn circles.
  - **Calibration:** side by side with two same-format gallery pages.
- **Checking scripts:**
  - `scripts/palette_check.py`: tokens, plus an optional screenshot.
  - `scripts/squint_check.py`: the subject must be the strongest thing on screen. Its thresholds were calibrated so all tested gallery pages pass.
  - `scripts/composition_audit.js`: a DOM audit.

  The palette is checked before the brief is approved and shown to the user as swatches. The first frame and the final review must pass the gate.
- **Quality Contract clause 11, "Beautiful by measure".** Prompt-only deliveries carry the floor too.
- **New sameness tells:** the section template (tracked label, headline with one italic accent word, right-hand paragraph), three equal columns, pasted-on UI, WordArt and clip art, component demo styling, and an accidental dated look.

## 2.0.0 — 2026-09-23

Rebuilt the skill around how the [Claude Opus 5.5 · 100 HTML Files](https://miaai-lab.github.io/Claude-Opus-5.5-100-HTML-Files/) gallery gets 100 distinct, showcase-grade pages: one dense creative-direction paragraph per page, a fixed quality block, visuals made rather than sourced, and review from screenshots. Workflow-breaking.

- New workflow: Intake → Discovery → **Concepts** → **Creative direction** (approval gate) → **First frame** (render checkpoint) → Build → Screenshot review.
- Discovery is now a narrowing game. The user describes the project in their own words and never names a format. The skill keeps a private hypothesis board of candidate formats (plus a wildcard) and asks whichever plain-language question best splits them. It also collects the business's particulars (place, era, craft, signature thing, customers' words) and its world (the object the site would be, time of day, feeling), and stops as soon as it's confident.
- Added `formats/`: 23 build recipes covering every kind of page in the benchmark gallery (editorial long-read, scroll journey, book/page-flip, interactive story, living scene, ambient experience, single-screen art, instrument, product showcase, signature reveal, heritage brand, collection/cabinet, poster/type-led, themed interface, live bento, command console, living data hero, data reference, explainer/simulation, maker tool, generative studio, playable, everyday tool). Each has architecture, original code sketches, variation levers, pitfalls and user signals. `formats/index.md` maps signals to formats and all 100 gallery pages to their format.
- Added `concept.md`: three divergent concepts per project across a diversity grid (archetype, ground, type voice, hero technique, motion, palette temperature), with a named "house look" trap to avoid.
- Added `creative-direction.md`: the Creative Direction Paragraph template, checklist and worked examples, plus a fixed 10-clause Quality Contract. Also a prompt-only delivery mode that hands over the paragraph as a copyable prompt.
- Added `craft.md` and `techniques.md`: art direction (one idea in four systems, composed heroes with a camera, material, light, texture, palette proportions, type treatments, section devices, motion roles) and original code recipes. The scroll storytelling engine, driven by one continuous variable, lives in `formats/scroll-journey.md`.
- Added `review.md`: a render loop at 1440×900 and 390×844, the first-frame test, a slot-by-slot audit against the paragraph, a sameness check, and failure patterns the benchmark pages still had.
- Rewrote `build-standards.md` around a Showcase mode (one self-contained HTML file, no external requests, system fonts) and a Project mode (existing stacks, web fonts, treated real photography).
- Component catalogs are now optional and limited to ordinary controls, restyled into the site's material. Removed the mandatory every-invocation catalog inventory, catalog lineage for every surface, and the ThreeUI contract.
- Replaced the seven mandatory strategic loops, `CONVERSION-AUDIT.md` and `LAUNCH-PLAN.md` with short strategy essentials for business sites (`strategic-loops.md`, filename kept for updater compatibility).
- Replaced reference measurement (the Liked Trait Ledger, Reference Translation Matrix and Blend Contract) with a lighter rule: record what the user loves in their own words and translate each trait into the concept.
- Removed the style, palette, font-pairing, layout and industry menus (`styles.md`, `color.md`, `typography.md`, `layouts.md`, `industries.md`), the ban list and finishing recipes (`anti-slop.md`, `finishing.md`), and `threeui.md` and `ux-rules.md`. The accessibility floor now lives in `build-standards.md`.
- The updater now also requires `discovery.md`, `concept.md`, `creative-direction.md`, `review.md` and `formats/index.md` in downloaded releases.

## 1.12.0 — 2026-08-25

- Added a Liked Trait Ledger that records every reference trait the user praises in their own words. Compound reactions are split into separate obligations, and no dominant trait may be replaced by an easier nav, color, radius, or token detail.
- Added a Reference Blend Contract that assigns each primary reference explicit roles across silhouette, focal media, typography, density, color, chrome, and motion. Primary references must affect at least three macro dimensions, including silhouette, focal media, or motion; “mood only” now requires explicit user agreement.
- Added a blocking Asset Readiness Gate for P1 photography, product UI, game art, illustration, video, 3D, and large-motion requirements. Generic icons, abstract gradients, empty frames, and fabricated telemetry cannot substitute for dominant reference media.
- Clarified the component contract: live-catalog components remain mandatory where applicable, but they execute the locked reference-led composition instead of importing catalog-demo page layouts. Components preserve meaningful craft while their surrounding geometry and placement adapt to the approved direction.
- Added equal-viewport side-by-side macro checks and a blind gestalt test to the style-sample and delivery gates. Reference fidelity and component coverage are independent hard gates; neither can compensate for failure of the other.
- Strengthened evidence honesty: demo data must be visibly labeled in the rendered surface, and invented values may not use live dots, “today/now,” rolling telemetry, or other real-time language.

## 1.11.0 — 2026-08-22

- Added `references/strategic-loops.md`, adapting the owner-supplied Farhan prompt framework into seven mandatory analyze→decide→record→verify loops: creative direction, conversion-critical section, motion system, conversion copy, technical build plan, conversion audit, and thirty-day launch plan.
- Expanded discovery and `DESIGN-BRIEF.md` to persist first-three-second intent, competitor advantage, arrival context, one promise/evidence/action, three honest copy-test variants with a selected baseline, scroll-depth objections/copy, a motion/static-baseline/mobile-budget contract, and an implementation-ready technical plan.
- Added hard rendered-site checks for three-second direction, five-second comprehension, ten-second action, objection/evidence coverage, motion purpose/fallbacks, technical-plan drift, and truthful measurement.
- Made `CONVERSION-AUDIT.md` and `LAUNCH-PLAN.md` required full-site/redesign handoff artifacts with prioritized fixes, ordered experiments, metrics/events, guardrails, owners, a thirty-day cadence, and stopping rules.
- Explicitly prohibited fabricated evidence, customer language, metrics, competitor claims, uplift estimates, and test results throughout the new loops.

## 1.10.0 — 2026-08-21

- Added ThreeUI Community as a live component source with complete Community parent/route/variant inventory, package/source integration paths, and explicit WebGL lifecycle, accessibility, performance, fallback, asset, and licensing gates.
- Replaced the beUI-centered protocol with the neutral `component-sourcing.md`: beUI, ThreeUI, Uiverse, and MDC-web now form one equal-weight candidate pool with no default, primary, first-look, or fallback provider.
- Made every-invocation inventory exhaustive and persistent: exact reconciled per-source counts, every current component identifier/capability, resource links, provenance, and freshness are retained in `.webdesign-start/component-inventory.json` when file writes are available.
- Made premium component lineage a hard build and review contract. Every designed surface must compare the strongest viable finalist from every catalog and visibly use the winner directly, through a faithful native-stack adaptation, or in a composition; plain or unattributed custom UI fails review.

## 1.9.0 — 2026-08-20

- Expanded the component protocol from beUI-only to a multi-catalog sourcing protocol: beUI (first look, animated React), Uiverse via the machine-readable `uiverse-io/galaxy` repo (micro-element treatments: buttons, cards, checkboxes, loaders, switches...), and Material Components Web (Material-direction builds and behavior/accessibility reference). All fetched fresh every run; the Component Inventory now spans all three (beUI item-by-item, Uiverse as a category census browsed live at selection time, MDC as a package list); the covered-pattern FAIL applies across every catalog; every shipped component names its catalog of origin or is marked custom-built.
- Added live companions fetched fresh each engagement: the taste-skill (MIT) as a second anti-generic pass composed with anti-slop.md (design read, variance/motion/density dials, aesthetic variants — brief and accessibility still win on conflict), and the design-resources-for-developers index as the first stop for fonts, illustrations, photography, and icon sourcing.

## 1.8.0 — 2026-08-20

- Added the measured **Reference Teardown** to Phase 2: every user-approved site gets hard values captured from the live page (grounds, borders, accent census, display size/weight/tracking, third voice, nav spec, container, radius/shadows, hero anatomy, section rhythm, motion) via computed styles when a browser exists, estimates flagged otherwise; teardowns are pasted into the brief under the matrix. Root cause: qualitative notes ("big serif hero") let the build silently substitute model defaults for every unspecified value, which is exactly how approved references were getting ignored.
- Phase 4 must now **design from the teardowns**: core tokens, type spec, nav, container, and section rhythm each derive from a named teardown value (own hue/face, preserved relationship), with derivations recorded in the Foundation Gate table; inventing from priors is allowed only where no teardown speaks. Sections with matrix obligations are built with the reference region reopened in view.
- The owner's-eyes pass now requires a side-by-side loop (rendered page next to each approved reference) checking that measured relationships survived; matrix evidence must cite teardown values; P1 fidelity checks must be measurable; the Phase 5 audit judges verdicts against teardown numbers, not memory of the site.

## 1.7.0 — 2026-08-20

- Made catalog knowledge mandatory: Phase 0 now reads the entire live beUI registry (~117 items) into a grouped Component Inventory, and the Component Opportunity Map is built by sweeping every page and section against that full inventory — selection by recognition instead of per-feature keyword guesses.
- Made covered patterns binding: shipping a plain hand-rolled version of a pattern the catalog covers is now a pre-delivery FAIL unless a concrete constraint is recorded; added a covered-pattern sweep to verification.
- Added "Custom components at catalog grade": where no live component fits, custom builds must match the catalog's craft bar (token-driven anatomy, full state life, one motion idea with reduced-motion path, complete keyboard/touch), studying the nearest catalog item's source first; signature moments (hero demos, domain visualizations) are explicitly custom-built to this standard.

## 1.6.0 — 2026-08-20

- Added `references/finishing.md`: generative recipes with committed numeric ranges — tinted neutrals (no S=0 grays, tinted grounds, brand-named tokens), display type conviction (size/weight/tracking bands), a mandatory written accent-discipline sentence, the third type voice for labels/stats, tinted shadows, quiet designed chrome, evidence-based heroes, and deliberate density modulation. Prohibition catalogs audit slop after the fact; these recipes replace the timid defaults at generation time.
- Added the Foundation Gate to Phase 4: the token/theme file and type spec are written first, alone, and verified against a printed pass/fail table before any component consumes a token — foundation timidity propagated into components was the main way builds still ended up looking generated despite passing later audits.
- Added the "owner's-eyes pass" to Phase 4: at least two internal render-critique-fix loops at 375px/1440px before the user sees the style sample or delivery, replicating the manual tweaking loop that separates first generations from finished sites; loop count and findings go in the report.
- Brief now must carry a chosen value for every finishing-recipe parameter; added a token-ownership check to the slop audit (framework grayscale ramps with generic names = no color decision made); fixed duplicate step numbering in the audit protocol.

## 1.5.0 — 2026-08-20

- Replaced the update-only notice with automatic Phase 0 self-updating.
- Added `scripts/update_skill.py`: standard-library Python, canonical-version check, clean git fast-forward support, validated archive installation for copied skills, atomic replacement, and rollback on failure.
- Updated the workflow to re-read `SKILL.md` after an update and continue non-blockingly on unavailable network, runtime, or permissions.

## 1.4.0 — 2026-08-19

- Made the Step 2 reference-fidelity self-review a hard gate instead of a checklist: every Reference Translation Matrix row (P1/P2/Avoid) must be reprinted with a PASS/FAIL/PARTIAL verdict and page-level evidence, and shown to the user in the delivery report — not just reasoned about silently.
- Added an explicit re-check for rule-shaped matrix rows ("never," "only ever," "no X"): these must be re-scanned against every section built after the style-sample checkpoint, not just the component they were first implemented for. Root cause: an agent can correctly implement a constraint once (e.g. "accent color only as glow, never a flat fill") and then violate it in a later section (a CTA band) built without re-checking the rule, and nothing in the prior self-review flow caught that until the user did.
- Step 8 delivery report now opens with the pasted verdict table and Component Opportunity Map coverage as receipts, rather than a prose summary of them.

## 1.3.0 — 2026-08-16

- Added an every-invocation live refresh for the beUI registry, upstream agent skill, and repository state alongside the existing webdesign-start version check.
- Added `references/beui.md`: live component discovery, per-feature selection, stack adaptation, offline fallback, safe upstream merging, and accessibility/performance rules.
- Added a Component Opportunity Map to `DESIGN-BRIEF.md` so every meaningful feature is checked against current beUI components and receives an automatic selection before implementation.
- Made beUI the automatic default wherever a compatible live component fits; the style sample shows the implemented selection, and user critique triggers reselection or restyling instead of an up-front component picker.
- Added component provenance and coverage to pre-delivery verification while preserving motion hierarchy, reduced-motion support, and existing design systems.

## 1.2.0 — 2026-07-29

- Made the assistant reopen positively rated sites from its 4-6 Phase 2 examples and inspect them beyond the initial candidate search.
- Replaced loose "Reference DNA" summaries with a user-approved Reference Translation Matrix: observed evidence, user signal, original project adaptation, exact target, and fidelity check; rejected examples become explicit avoidances.
- Made user-provided example sites first-class inputs that are inspected before any broader reference search.
- Added an explicit reference-driven style-sample checkpoint before the full build.
- Added reference priority rules so approved examples outrank generic style/layout catalogs unless accessibility or project goals require a deviation.
- Added a rendered reference-fidelity audit and reference-coverage report to pre-delivery review.

## 1.1.0 — 2026-07-16

- Version + update-check system: `webdesign-start/VERSION`, Phase 0 freshness check, staleness rule for trend-sensitive content.
- Anti-slop: absorbed pols.dev Anti-Slop Design Law ideas (attributed, restated) — component micro-tells, execution-bug catalog + audit step, "clean is the floor," font-rotation tell.
- Integrated 8-agent research findings: structural AI tells (containerization, fabricated evidence, mobile stacking, shadcn silhouette), signature-element requirement, task-mode router, style-sample-first build, discovery upgrades (why-now, perception gap, 3-traits exercise, decision model), guided reference reading, modern CSS baseline, Core Web Vitals gates, role-based motion tokens, OKLCH/color-mix, variable fonts, zoom-safe clamp(), GOV.UK form patterns, empty-state taxonomy, EAA legal precision, conversion evidence, elite-site craft notes.

## 1.0.0 — 2026-07-10

- Initial release: six-phase workflow (Intake → Discovery → Research → Brief → Build → Review), ten reference catalogs, brief-approval gate, anti-slop rules, per-tool adapters (Claude Code, Cursor, Codex, Windsurf, universal prompt).

