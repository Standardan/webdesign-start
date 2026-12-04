# AGENTS.md

## Purpose and status

This repository maintains `webdesign-start`, a portable Markdown skill for guiding AI coding assistants from web-design discovery through implementation review.

This file is a living contributor guide. Update it whenever the repository structure, workflow, validation approach, or recurring maintenance lessons change. Do not preserve stale instructions for compatibility with old habits.

## Repository map

- `webdesign-start/SKILL.md`: canonical workflow and orchestration rules.
- `webdesign-start/references/`: progressively loaded guidance for each workflow phase.
- `webdesign-start/references/creative-direction.md` and `gallery.md` (v3.0.0): the core of the skill. `gallery.md` indexes the 100 benchmark pages (prompt links, our own one-line summaries, format, local-business fit; no prompt text is copied) and the pick guide. `creative-direction.md` explains in our words how the gallery prompts are written, explains research synthesis and bounded critique, and holds the fixed Business Quality Contract. `concept.md` is a short note for client sites.
- `webdesign-start/references/craft.md`, `techniques.md`: art direction and code recipes shared by every format.
- `webdesign-start/references/discovery.md` (short client-site interview) and `formats/index.md` (the 25 build recipes, for client sites on demand; the 100-page mapping lives in `gallery.md`).
- `webdesign-start/references/registers.md`: world, product and interface registers, and the rule that light and time are tools, not themes.
- `webdesign-start/references/formats/*.md`: one build recipe per kind of site (25 formats). Each follows the same sections: Load when, Study, What makes it work, Architecture, Key mechanics, Variation levers, Business uses, Pitfalls, Signals.
- `webdesign-start/references/human-copy.md` and `webdesign-start/scripts/copy_audit.js`: human copy and layout cadence (no em dashes, no stock AI phrases, tracked labels as metadata only, varied section openings) with an in-page audit.
- `webdesign-start/references/layout-cadence.md` and `webdesign-start/scripts/layout_audit.js`: structural AI tells (eyebrows, same-shaped openings, numbered rows, equal card groups, twin pricing, accordion FAQs, dark CTA bands, uniform reveals, stock section order, uniform padding). It is a separate script from `copy_audit.js` because it reads computed layout rather than text. `HERO`, `HEADLINE2` and `PAPERDEV` (v2.6.0) were calibrated on 16 shipped small-business sites (13 fail `HERO`, which is the point) and on fixtures for the passing hero types (photograph with one line, working tool, poster, small-type product, sign); re-run both kinds after changing them. Thresholds were tuned on rendered AI-looking pages (many findings) against redesigned human-looking ones (clean or one or two); re-run both sets after changing one.
- `webdesign-start/references/hero.md`, `primary-action.md`, `photography.md`, `better-every-time.md` (v2.6.0): hero composition diagnostics and a catalogue of possible hero types (checked by `HERO`, `HEADLINE2`, `PAPERDEV` in `layout_audit.js`); primary action by business type (never phone by default); photographs as design; the portfolio ledger, side-by-side critique and retro that make every site better than the last. `techniques.md` §9 holds the recipes for selections that change the content.
- `webdesign-start/scripts/fill_audit.js` and `overused_fonts.json` (v6.0.0): the preview's measured empty-space check (`FILL`, `SPAN`, `VOID`) and the faces `run_check.py` refuses unless the user named one (`TYPEFACE`). The fill thresholds were calibrated on 20 gallery pages (both sizes) against three sparse salon previews. After changing them, rerun both sets: every failed preview must still be flagged at 1440, and gallery false positives must stay rare. The font list is a deny list, never a menu.
- `webdesign-start/scripts/blank_check.py` (v2.6.2): fails any plate, hero image or thumbnail with almost no luminance variance (Pillow only). Run it on all generated or screenshot-derived art before it goes into a hero or strip.
- `webdesign-start/references/review.md`: screenshot loop, first-frame test, sameness check, slot audit and the final "better every time" gate.
- `webdesign-start/references/polish.md` and `webdesign-start/scripts/page_audit.js`: the Phase 6 polish pass and its whole-page audit (chrome collisions, lone words, cut-off text, native controls, filler, repeated sections).
- `webdesign-start/references/aesthetics.md` and `webdesign-start/scripts/palette_check.py`, `squint_check.py`, `composition_audit.js`: the beauty floor (colour, depth and light, composition and geometry) with deterministic checks. Heuristics are contextual and do not establish laws across all 100 examples. Keep thresholds stable unless separately validated; document style dispositions without erasing raw output.
- `webdesign-start/references/strategic-loops.md`, `research.md`, `brief-template.md`, `build-standards.md`: strategy essentials, reference handling, the brief template and the engineering floor. **These four filenames must not be renamed or removed**: the updater bundled with older installs refuses any download that lacks them (see `REQUIRED_PATHS` in `scripts/update_skill.py`).
- `webdesign-start/components/` (v5.0.0): the vendored MIT component library. `sources.json` (hand-edited: libraries, licences, exclusions) and `categories.json` (our taxonomy: ordered rules plus overrides) are the inputs; `vendor/`, `catalog.json`, `CATALOG.md` and `catalog/` are generated by `tools/vendor_components.py` and never edited by hand. `starter/` is the Vite + React + Tailwind site template that compiles to one self-contained `index.html`; `scripts/component_install.py` installs items into it (placement, import rewriting, CSS and npm merge). `run_check.py components find|scaffold|add|appendix` is how a run uses it. After changing the installer or refetching, run the index (it install-checks every React item) and a real `npm run build` of a few items from different libraries.
- `webdesign-start/scripts/update_skill.py`: the self-updater. Its `REQUIRED_PATHS` lists files every future release must contain.
- `webdesign-start/scripts/run_check.py` (v3.1.0): the run record. `init <route>` writes `.webdesign-start/run.json` in the user's project and prints that route's checklist; `check` verifies every step's receipt (updater output, sourced facts, saved gallery prompt text, hash-bound research/synthesis/critique and complete final prompt, byte-identical contract, real screenshot sizes, check results with evidence, the two-attempt rule, an honest final status). Its step ids are named in `build-standards.md` (first pass), `review.md` (preview checks and rubric) and `polish.md` (audits); keep them aligned.
- `tests/bundle_check.py`, `tests/run_check_test.py`, `tests/agent-eval/` (v3.1.0): bundle integrity, the run-record checker's tests, and the agent evaluation (scenarios, a pure grader with its own tests, and a runner that drives a fresh Claude Code agent in a disposable workspace).
- `webdesign-start/VERSION`: release version and date in `<semver> <YYYY-MM-DD>` format.
- `adapters/`: thin entry points for specific assistants plus the universal prompt.
- `README.md`: public overview, installation instructions and workflow summary.
- `CHANGELOG.md`: user-visible release history.

## Working principles

1. Read this file and the files directly relevant to the requested change before editing.
2. Preserve the core sequence. New design work starts with adaptive discovery, sourced facts, compact research, transformed gallery principles, one direction with bounded critique and the fixed contract. Preview and client builds inspect one representative journey before extending the same implementation, then run final checks. Client sites add paragraph approval, a feedback pause, polish and full review. Document gate changes in the README and changelog.
3. Keep the skill tool-agnostic. Tool-specific behavior belongs in environment-adaptation rules or an adapter, not in the canonical workflow unless every supported assistant can follow it.
4. Prefer precise, testable instructions over aspirational language. Do not add hype, filler, or unsupported claims.
5. Avoid duplicating detailed guidance across files. Keep orchestration in `SKILL.md`; keep phase-specific detail in the relevant reference file; link between them clearly.
6. Preserve progressive disclosure. A change should not force the assistant to load every reference file up front. Keep the pre-build reading small so the model's effort goes into the concept and the craft, not the process.
7. Treat user approval gates, accessibility requirements, honest content and honest placeholder reporting as behavioral contracts.
8. **Singularity over safety, in the look.** The skill exists to produce sites that look unlike other sites. Do not add fixed menus (style, palette, font or layout lists) that the model picks from by default, or rules whose safe zone becomes a house look. Structure is the exception: the sections and their headings come from real sites of the business's industry (`visitor_sections`), because a visitor looks for prices, people, hours and booking, not for the concept. Vocabulary lists are allowed only as inspiration, labelled as such, beside a rule that the concept decides.
9. **Crafted, not assembled; modern by default.** Premium modern components are a core ingredient, chosen per surface and always restyled to the site's tokens and concept (`component-sourcing.md`). A component left in its demo styling is a failure. Sites use a contemporary design language unless the user asks for a period, heritage or illustrated style. Never reintroduce mandatory catalog inventories or catalog lineage for every surface.
10. **The Creative Direction Paragraph is the contract** and the Business Quality Contract block is fixed text. Change it only deliberately, in one place (`creative-direction.md`), and note it in the changelog.
11. **Judge the render, completely.** Visual claims require screenshots at 1440×900 and 390×844 when rendering is available. If it isn't, the skill must say so and never claim a visual check it didn't do. Every promise in the brief is checked against the render (the build ledger) before any beauty review, and nothing is logged as done without being seen.
12. **Procedures leave receipts.** A step the skill requires must produce evidence `run_check.py` can verify (a file, a command's output, a quoted user decision), not a promise to remember. When adding a required step, add its id, its receipt rule and a failing test in `tests/run_check_test.py`; when adding a route or changing what a request should do, add or update an agent-eval scenario. A check that has never been seen to fail on a broken input is not trusted.
13. **References are ingredients.** Record what the user loves in their own words and translate each trait into the concept; never clone a reference's layout, copy or imagery. The benchmark gallery has no published licence: link to it and cite page numbers, but don't copy its code or prompts into the skill.

## Editing conventions

- Use Markdown with short sections, descriptive headings, and readable tables or lists where they improve scanning.
- Use plain language for user-facing prompts. Explain design terminology rather than assuming the user knows it.
- Keep examples concrete and label examples as examples rather than requirements.
- Maintain consistent phase names and numbering across `SKILL.md`, `README.md`, adapters, and references.
- Use relative repository links in documentation.
- Keep comments or rationale near non-obvious rules so future contributors understand the constraint, not just the wording.
- Do not introduce scripts, dependencies, generated files, or a build system unless the task clearly requires them.

## Cross-file change checklist

When changing the workflow, check all of the following for drift:

- `README.md` workflow diagram, "What's inside" tree, and feature description.
- `webdesign-start/SKILL.md` phase summary, detailed phase, and reference index.
- The affected file under `webdesign-start/references/`.
- `concept.md`, `creative-direction.md` and `review.md` together when changing what a concept or paragraph must contain. The slot list, checklist and slot audit must stay aligned.
- `formats/index.md` whenever a format is added, renamed or removed: its table, splitting-signal table and page mapping must match the files in `formats/`, and every gallery page must stay mapped. A new format file must include every standard section, including Signals.
- `scripts/update_skill.py` `REQUIRED_PATHS` when adding or removing core files. Never remove a path that older updaters require.
- Tool-specific adapters under `adapters/`.
- `CHANGELOG.md` and `webdesign-start/VERSION` when preparing a release.

When changing install paths or supported tools, update both the README and the corresponding adapter in the same change.

## Validation

Run these on every change (no network, no packages, seconds):

- `python tests/bundle_check.py`: every file the skill names exists inside the bundle, `REQUIRED_PATHS` are present, `VERSION` matches the newest changelog entry, the contract appears once, nothing tracked names an ignored file.
- `python tests/run_check_test.py`: the run-record checker passes a complete run and fails each skipped or faked step with its own code.
- `python tests/component_handoff_test.py`: BoardUI/native receipt shape, hashes, appendix transfer and malformed/missing evidence regressions. Synthetic fixtures do not establish actual compiler execution or visual quality.
- `node --test tests/agent-eval/grade.test.mjs`: the evaluation grader passes a compliant transcript and fails each procedure violation.

For behavioral changes, run the agent evaluation: `node tests/agent-eval/run.mjs` (cheap scenarios) or `--all` (adds a full preview build). It needs a signed-in `claude` CLI, spends real tokens (capped by `--budget`) and grades from evidence the runner observes itself, never from the agent's report. Report which scenarios ran, their cost and every failed check. If the CLI is unavailable, say the evaluation did not run, then walk the same scenarios by hand and label that review as unexecuted reasoning.

The focused rendered audit regression is `tests/headline-audit.cjs`. Run with an existing Playwright install: `NODE_PATH=/path/to/node_modules node tests/headline-audit.cjs`. Optional `CHROMIUM_EXECUTABLE` selects an existing browser; `BASELINE_LAYOUT_AUDIT` compares all unrelated findings with the prior script. No package/browser download is required. Also:

1. Search for stale terminology, phase numbers, filenames, version strings, and install paths with `rg`.
2. Compare the README workflow with `webdesign-start/SKILL.md` and the relevant reference files.
3. When a change affects output quality, test it on a real request and compare the rendered first frame with the benchmark gallery at the same size.
4. Inspect `git diff --check` and `git diff` before handoff.

If repeatable validation becomes substantial, add a small deterministic checker and document its command here.

Beauty-floor and polish scripts: after changing `palette_check.py`, `squint_check.py` or `page_audit.js`, run them on a known failure and on gallery thumbnails. A known failure must still fail and the gallery must still pass. For example, `python3 webdesign-start/scripts/palette_check.py <tokens.json> <screenshot.png>` and `python3 webdesign-start/scripts/squint_check.py <screenshot.png> C0,R0,C1,R1`. `layout_audit.js` is calibrated the same way: run it on a page built from the stock template (it must flag nearly every code) and on a hand-composed page (it must be clean or nearly). Do not claim a check passed unless it was actually run.

## Lessons from real builds

- **Hermosa Baking (2026-09, v2.0.0):** the build shipped without two promised sections, with a dead nav link, a flat façade of rectangles, a web card pasted over the hero, a generic second section (kicker plus italic-accent headline), WordArt-style lettering and clip-art bread. The v2.0 skill also pushed toward vintage pastiche. Fixes: the completeness gate and build ledger, cold critique, the silhouette and squint tests, "information lives inside the world", "the idea survives the scroll", "contemporary by default", and components as a core ingredient. The colours also clashed (navy and brown at the same darkness, twin gold/orange accents) and the scene mixed three projections. That led to the beauty floor (`aesthetics.md`) with measured thresholds and checking scripts.

- **Dack car rental (2026-09, v2.1.0):** a strong concept that still felt a notch below the gallery. Causes:
  - checks ran only on the first frame, so mid-page chrome collisions, colour mud and repeated layouts were never tested;
  - the gates were loosened by a focal area covering most of the screen and self-granted exceptions;
  - brief devices ("painted on lots") became cards;
  - the illustration stopped at flat vector;
  - native form controls and lone words were left in.

  Fixes: the Phase 6 polish pass and `page_audit.js`; checks at every scroll depth; focal areas capped at 25% of the grid; exceptions need the user's agreement; device fidelity and section rhythm rules.

- **Time-of-day bias (2026-09, v2.2.0):** both test builds themed themselves on the hour (blue hour, golden hour to night). The skill's discovery asked "when is it?" by default, its examples leaned on dawn and night, and every site was treated as a world. Users wanting a dashboard or an Apple-style showcase had no path, and discovery never showed the range of the gallery. Fixes: registers (world, product, interface), product-film and app-interface formats, the exploration spread, and time of day as an opt-in idea capped at one concept.

- **Sixteen sites that all felt alike (2026-10, v2.6.0):** every site passed the copy, page and layout audits and the owner still said "everything feels so similar". The sameness was the first frame: a big headline, a paragraph and a phone button beside an image, with the phone prioritised even for a florist and a bakery that sell online; square generic stock photos beside a flow they did not match; a pie list that never changed the picture; and the same ticket, stamp and tag devices across sites. Fixes: the formula hero named and banned with a catalogue of alternatives (`HERO`), primary action by business type, photography art direction, selection recipes, `HEADLINE2` and `PAPERDEV`, and the portfolio ledger, side-by-side critique and retro as a mandatory last step so each site must beat the last. Lesson for the repository: page-level audits cannot see portfolio-level sameness, so the skill now keeps a memory of what it has built.
- **A studio's own site (2026-10, v2.6.1):** the first draft had a real new idea (a fan of the studio's sample sites you run a pointer along) and still ranked fourth of five in a blind first-frame review, behind the older sites and ahead only of the site it replaced. Causes: the chosen object was small in the frame, the ground was the purple-indigo gradient reviewers read as a stock AI look, and the headline competed with it. Fixes written back: the hand-of-cards recipe with its three traps (hit-testing moving cards, upscaled text, tap that selects and opens), the `HERO` note on interactive diagrams, wide display faces and lone words, a web-studio row in `primary-action.md`, ledger hygiene for parallel agents, and `contact_sheet.py` so the blind ranking is a routine step rather than a one-off.

- **A stale install nobody noticed (2026-10, v3.1.0):** the copy Claude Code actually loaded was still v2.3.0 three weeks and six releases later, although every version since 1.5.0 told the model to run the self-updater at the start of each engagement. The instruction existed; nothing checked that it ran, so it was skipped silently and every later improvement never reached real builds. The same gap explained the owner's broader complaint that steps "just don't happen". Fix, after studying the procedure harness in [morluto/rea](https://github.com/morluto/rea): the run record and `run_check.py` (every step leaves a receipt a script verifies, a pre-build gate, an end gate, honest `unverified`), rules for known/inferred/unknown facts, asking when no business is named, and no blind retries, plus `bundle_check.py` and an agent evaluation that runs a fresh agent against scenarios instead of mentally walking them. Lesson for the repository: an instruction without a receipt is a suggestion.

- **A library nobody used (2026-11, v5.0.0):** with 2,300 vendored components and a surface gate, two unprompted salon builds still hand-built every surface, and the owner judged both sites flat and embarrassing. Each refusal quoted the skill back: "no build step", HTML snippets "render unstyled" without Tailwind in one file, "nothing would remain after restyling" a direction already written custom, "drawn hero mechanisms stay hand-made". Every escape a rule leaves open will be taken, articulately. Fixes:
  - a site starter that compiles React components into the single file;
  - components chosen while writing the paragraph, which names them;
  - native only for an objective `reason_code`;
  - React candidates and a depth-layer item required;
  - build evidence that the site's own files import each item.

  Lesson: when a capability is meant to be the default, remove the friction and the escape hatches together, and test with an agent that was not told about it.

- **Real photos, still generated-looking (2026-11, v6.0.0):** the fourth salon build had stand-in photos, library components and quiet disclosures. Its owner still called the type "AI slop" and the page empty. The builder had chosen Fraunces and Instrument Sans at weight 400, because the bundle never told it how to choose a face. Its sections used about a quarter of the width. Its own parity record called both axes level. Fixes: the `TYPEFACE` deny list, direction slots for type treatment and width, and `fill_audit.js` measuring empty space. The audit was calibrated only after a first version, which counted a 7%-opacity grain overlay as content, scored the sparse page fuller than the gallery. Lesson: a builder grading its own page will call it level, so pair each self-graded axis with a measurement, and calibrate the measurement on the failure that prompted it before trusting it.

- **Three previews that passed and still fell short (2026-11, v5.0.0):** a beach coffee bar, mountain cabins and a performance bike shop, each from a loose spoken request. Every receipt was clean and the owner still found the cabin's font ugly, its spacing loose and its surfaces flat, and saw no components in the coffee site. Causes:
  - the installed copy was 4.0.0, which has no component library: unreleased work never reaches a build;
  - the skill itself offered system stacks (contract clause 3, the `craft.md` menu, the token example), and on Windows `"Iowan Old Style", "Palatino Linotype"` renders as Palatino Linotype;
  - preview mode was forbidden to look at quality, so a lone card beside an empty half, a hero diagram blank at load and sections of bracketed placeholders all passed;
  - the gallery's pages look rich partly because their content is invented, and nothing told the direction how to look finished with almost no facts.

  We tried the client-site audits as the fix and measured first: `layout_audit.js` reported nine "AI tells" on the gallery's own coffee page (more than on any of the three previews) and missed the cabin's empty half-columns; a screen-coverage metric did not separate the gallery from the previews either. Neither was adopted. Fixes: embedded web fonts by default (contract clause 3), "unknowns are designed" in `creative-direction.md`, and a bounded reference-parity look on six fixed axes in `review.md` with receipts in `run_check.py`. Lesson: calibrate a check against the benchmark before adopting it; a detector tuned against "AI-looking" pages can push away from the very pages the skill is meant to match.

## Skill evolution

Create a new reference file or companion skill when a reusable body of instructions has a distinct trigger, can be loaded independently, and would otherwise make the canonical skill harder to navigate. Extend an existing reference when the new guidance belongs to an established phase.

Any new or changed skill must include:

- A specific trigger and clear non-trigger cases.
- An explicit workflow with observable outputs or checkpoints.
- Environment fallbacks where required capabilities may be absent.
- Safety, accessibility, and honesty constraints appropriate to its scope.
- A progressive-loading plan for large reference material.
- Documentation and validation instructions that can improve as real usage exposes gaps.

Record recurring failures and successful fixes in the most relevant instruction file. Improve this guide when the lesson applies repository-wide.

## Versioning and releases

- Do not bump `webdesign-start/VERSION` for incidental local edits unless a release is requested.
- For a release, use semantic versioning, set the release date, and add a concise entry to `CHANGELOG.md` describing user-visible behavior changes.
- Verify the version and date mentioned by update instructions remain compatible with the format parsed by the skill.

## Git hygiene

- Preserve unrelated user changes in a dirty worktree.
- Keep commits focused and describe behavioral changes rather than merely listing files.
- Never rewrite history, discard changes, or delete material without explicit authorization.
- Before handoff, report what changed, what was validated, and any known uncertainty.


## Image-led business design maintenance

When changing medium or image guidance, keep the §0 decision in photography.md, Phase 2 in SKILL.md, concept and paragraph checklists, review and portfolio ledger fields aligned. Validate an authentic-photo business, a no-asset preview using disclosed generic imagery, and a deliberately illustrated business without imposing a universal recipe. Public changes must use generic or fictional examples and exclude customer names, preview URLs and private operational records.

## Single-direction business preview contract

The default for real-business sites/previews is one direction and one build after brief business/visitor/asset reasoning. Optional exploration examples never impose candidate counts or extra rendered builds. Review once across desktop/mobile/full scroll, retain factual/rights/accessibility/functional failures, and rerun affected checks after fixes. Keep SKILL, README, discovery, concept, brief-template, aesthetics, review and portfolio guidance aligned; no default ranker tournaments.

## Reference-range precedence

`webdesign-start/references/design-range.md` governs style choices and audit interpretation. Keep all 100 mapped examples eligible inspiration without copying their code/prompts/assets. Numeric palette/composition and layout-style codes are contextual diagnostics, never substitutes for real accessibility, rights, factual or functional checks. Do not alter detector thresholds without their separate validation; preserve raw output and document intentional choices.

## Component and rendered-craft maintenance

The vendored library in `webdesign-start/components/` is the component source (14 MIT libraries; BoardUI is one of them). The preview reading path includes implementation preparation; every surface names the catalog items considered, and the fresh builder gets a concise, hash-bound appendix rather than an absent reference or a whole catalog. Preserve upstream snapshots separately from adapted imports. Preview/client receipts use `component_handoff_version: 2`; `tests/component_handoff_test.py` asserts the specific finding for each missing surface, copied reason, non-vendored source, unrestyled file and absent build evidence. Only MIT libraries are vendored: verify the licence on GitHub before adding one to `components/sources.json`, refetch with `tools/vendor_components.py fetch`, and fix categories with overrides in `categories.json` until nothing lands in `other`. Brand-logo components are dependencies, never social proof. Do not silently migrate older receipts, change fixed contract bytes or update consumer pins. Multiple source files and compiled static output are valid; existing native previews remain valid under their pinned workflow.

Keep component sourcing and review evidence aligned with the one-preview/full-range policy. Verify repository popularity claims with a date; licenses and selected code versions matter more than stars. Preserve functional loading states, reduced motion, progressive enhancement and budget checks. Review rules must assess rendered composition and coherence without reintroducing a house aesthetic, effect quota or ranker loop. Two failed correction attempts trigger unresolved escalation, never acceptance.

## Business-fit range maintenance

Keep detailed recipes consistent in place, rather than retaining mandatory house-look prescriptions beneath an override. Compact direction records visitor task, imagery, type, palette roles and composition. Client-site final reviews use a few available recent screenshots; preview mode (speculative builds) keeps no ledger and reviews once: objective checks plus one reference-parity look beside the gallery pages it studied. Neither requires fresh comparator renders, variants or tournaments. A quality reference establishes care and finish, not a template. Support licensed local/embedded photos and fonts under delivery/CSP constraints without changing permissions. Headline diagnostics cover mounted, visible document headings; lazy or revealed content needs affected inspection. Preserve the fixed Quality Contract and user approval boundaries.

## One-pass previews (2.10.0)

Repeated preview failures came from objective first-build defects, not from missing review loops: declared fonts that never loaded under a blocking CSP, phone overflow and clipped controls, unreadably small art disclosures, copy that went past the verified facts (payment, booking, response claims), page and assets-note mismatches, drawn objects that misread, and a recurring house look. Prevention lives at build time: `build-standards.md` first-pass checklist, `craft.md` §3 and §8–9 (readability test, palette and type traced to the business's own signals), `human-copy.md` §2b. Keep preview mode free of past-work comparison, ledger, ranking and redesign language (reference parity, v5.0.0, compares only with the studied gallery pages, on fixed finish axes); when adding review steps, ask whether the step finds an objective defect or only invites a taste loop. Full client sites keep their ledger, recent-work check and approval checkpoints.

## Prompt-first (3.0.0)

The gallery's 100 pages came from one specific paragraph plus a fixed block, with no skill. v3 copies that shape: the preview path is facts, two or three picked gallery prompts, one paragraph, the fixed Business Quality Contract, one build from that bundle (a fresh builder context when possible) and one objective check. Do not load unrelated design references into the builder; selected BoardUI source/usage paths and build instructions belong in its concise implementation appendix. Gallery prompts are read at build time (local mirror `data/cache/gallery-prompts/` or `WEBDESIGN_GALLERY_DIR`, then the raw GitHub link) and never copied into this repository; the gallery has no licence. `gallery.md` summaries are our own words. Keep the preview reading path small: when adding guidance, put implementation requirements in the component appendix and keep unrelated guidance in the paragraph method or a client-site-only file.

## Version 4 prompt-contract 2

Preserve the REA-inspired receipt/checkpoint harness; improve the judgments it records rather than adding a rigid creative recipe. New design routes require research, synthesis and one bounded critique, documented in `references/prompt-evidence.md`. Mechanical validators check lineage/completeness, never claim creative quality. Do not apply these requirements to small-change or audit routes. Cross-category prompt evaluations and actual rendered fidelity are separate evidence; fixture tests or sample text alone do not establish visual improvement. Fixed-contract changes and pinned-consumer incompatibility must be explicit; do not update production pins automatically.

## Component craft and section flow

A fictional supplement storefront passed the component import, density and reference-parity checks with a recolored square button, repeated display-scale headings and an illustrative chart that did little to explain the product. A component import proves reuse, while the visitor sees the treatment around it. Width measures space use, and the section sequence determines what the visitor reads next. Keep the critique and rendered craft receipts aligned with `component-sourcing.md`, `creative-direction.md` and `review.md`. Use evidence from the same build at both sizes. Do not replace these judgments with a button-radius threshold, a visual-effect quota or a fixed section recipe.

## Adaptive discovery and representative journeys

Clear briefs need zero questions. For an incomplete brief, ask up to five consequential questions and bind the decisions to research before prebuild. Version 1 design records retain their discovery and journey requirements. New version 2 records add the primary-action and section-flow checks to the existing critique and render receipts. Preserve historical route requirements and never backfill evidence. In a build, check the opening, below-fold section and action result in the same implementation. Client feedback waivers do not waive the builder's inspection. Review visual warnings with evidence about their actual concern. Keep the scope of a small change narrow. Run an ambiguous and a clear brief in the agent evaluation when changing discovery, and use the comparative procedure in `tests/prompt-quality/README.md` for rendered quality.
