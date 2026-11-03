# webdesign-start — A Guided Web Design Skill for AI Coding Assistants

**The problem this solves:** a model given one specific paragraph can build a distinct, finished site, as the [Claude Opus 5.5 · 100 HTML Files](https://miaai-lab.github.io/Claude-Opus-5.5-100-HTML-Files/) gallery shows: 100 pages, each made from one dense prompt and no skill. Given a loose request ("a site for my tire shop") the same model produces the average. This skill closes the gap. It researches audience, decisions and feasible assets; transforms principles from two or three complete reference prompts; writes and critiques **one concrete creative direction**, appends a short fixed **Business Quality Contract**, and builds once from exactly that bundle, ideally in a fresh builder context. A single check at desktop and phone size catches the usual first-build defects (unloaded fonts, mobile overflow, unsupported claims), then compares the render once with the gallery pages it studied and closes named gaps in finish. No alternative builds, past-work comparisons or redesign rounds for previews.

Works with **Claude Code, Cursor, Codex, Windsurf, Grok, and any assistant that can read files**. The workflow is Markdown. Automatic updates use one bundled Python 3 standard-library script.

## The workflow

```
/webdesign-start  (a loose request is enough)
   ↓
Record     run_check.py init <route> prints the checklist; every step leaves a receipt in run.json
Research   verified facts plus audience, decision, differentiation and assets; label inferences and unknowns
Study      read two or three complete gallery prompts; record principle, fit, transformation and rejection
Direction  one coherent original builder prompt, no word/color/interaction/device quota
Critique   one bounded evidence-backed prompt critique, at most one targeted revision, hash-bound receipts
Components list the page's surfaces, look each up in the vendored MIT library, copy real source or go native with a reason per surface
Bundle     final direction + fixed Business Quality Contract + verified facts + implementation appendix
   -- gate: run_check.py check --through contract is clean --
Build      once, from paragraph + contract + facts, ideally in a fresh builder context
Check      one pass at 1440x900 and 390x844 plus reference parity; fix named defects and gaps only
   -- gate: run_check.py check is clean, or the run is honestly reported as unverified --
```

The run record is how the steps are kept: a script, not the model's memory, decides whether each one happened. It checks that the gallery prompts were really fetched, research and critique receipts are current and the entire final prompt reaches the builder, the contract is unchanged byte for byte, the screenshots are really 1440×900 and 390×844, every fact has a source, no defect got a third attempt, and nothing is called ready while a step is open.

Mechanical checks establish evidence completeness, not aesthetic quality. The prebuild critique is a recorded judgment, tested by independent prompt evaluation and sample renders rather than automatic beauty scoring. That is the whole preview path. **Full client sites** add the checkpoints below, and keep the old phase numbers in the references:

```
Phase 1  Discovery     a short interview; never re-asks
Phases 2-3  Paragraph  paragraph + contract -> DESIGN-BRIEF.md
   -- gate: you approve the direction --
Phase 4  First frame   the hero screen at full finish, rendered at desktop and phone size
   -- checkpoint: you react to the real render --
Phase 5  Build         the rest of the same site
Phase 6  Polish        human copy, chrome, every frame, type, controls, detail, rhythm
Phase 7  Review        screenshots through the whole page, rubric, targeted fixes, short ledger entry
```

Just want the prompt? Ask for it: the skill hands you the paragraph plus Business Quality Contract as one copyable block, for any model or designer.

## What's inside

```
webdesign-start/
├── SKILL.md                     # the orchestrator: the default flow, client-site checkpoints, fallbacks
├── scripts/run_check.py         # the run record: prints each request's checklist, then checks every receipt
├── scripts/update_skill.py      # safe Phase 0 updater: validates, swaps, rolls back on failure
├── scripts/palette_check.py     # colour harmony check (tokens + optional screenshot)
├── scripts/squint_check.py      # is the subject the strongest thing on screen?
├── scripts/composition_audit.js # alignment, type scale, radii, rotation, focal overlap, measure
├── scripts/fill_audit.js        # measured empty space: thin screens, narrow content band, long voids
├── scripts/overused_fonts.json  # faces AI-built sites default to; refused unless the user asks
├── scripts/page_audit.js        # whole-page polish: chrome collisions, lone words, cut-off text,
│                                #   native controls, filler, repeated sections
├── scripts/copy_audit.js        # copy that sounds human: em dashes, stock AI phrases,
│                                #   tracked-label overuse, repeated label/heading/paragraph stacks
├── scripts/blank_check.py       # near-blank frame check for generated or screenshot-derived art
├── scripts/layout_audit.js      # structure that doesn't read as a template: the formula hero, two-tone
│                                #   headlines, paper ticket/receipt/stamp/tag devices, eyebrows, same-shaped
│                                #   openings, numbered rows, card groups, twin pricing, FAQ accordions,
│                                #   CTA bands, uniform reveals, stock section order
├── components/                  # vendored MIT component library (see "The component library")
│   ├── CATALOG.md               #   category index; catalog/<category>.md lists the items
│   ├── catalog.json             #   machine index the checker reads
│   ├── sources.json             #   libraries, licences, exclusions; categories.json is our taxonomy
│   └── vendor/<library>/        #   upstream source per item, LICENSE, fetch provenance
└── references/                  # loaded progressively, only when a phase needs them
    ├── gallery.md               # the 100 gallery pages: prompt links, summaries, local-business fit, how to pick
    ├── design-range.md          # style diagnostics versus real defects (client sites)
    ├── discovery.md             # short client-site interview
    ├── registers.md             # world, product (Apple-style) or interface (dashboards): what changes
    ├── strategic-loops.md       # strategy essentials for business sites: promise, action, proof,
    │                            #   must-have content per site type
    ├── research.md              # compact researched brief and reference transformation
    ├── prompt-evidence.md       # research/synthesis/critique fields and hash lineage
    ├── concept.md               # one fitting direction; optional requested exploration
    ├── creative-direction.md    # how the gallery prompts work, the paragraph, examples, Business Quality Contract
    ├── brief-template.md        # the short DESIGN-BRIEF.md template
    ├── craft.md                 # art direction: one idea in four systems, hero composition,
    │                            #   material, light, texture, palette, type, copy, motion
    ├── techniques.md            # code recipes: grain, glass, glow, drawn scenes, lit headlines,
    │                            #   springs, foil, reveal rituals, canvas performance
    ├── build-standards.md       # Showcase vs Project mode, performance, accessibility, honesty
    ├── component-sourcing.md    # surfaces, the vendored component library, source receipts,
    │                            #   build evidence and fresh-builder handoff
    ├── review.md                # completeness gate, cold critique, screenshot loop, first-frame
    │                            #   and sameness checks, report
    ├── polish.md                # the last layer: chrome, pause-anywhere frames, type finishing,
    │                            #   controls and states, rendering detail, device fidelity, rhythm
    ├── human-copy.md            # no AI tells: punctuation, stock phrases, section cadence
    ├── layout-cadence.md        # no template structure: forms from the concept, varied openings/scale/rhythm
    ├── hero.md                  # hero composition choices; diagnostics for generic execution
    ├── primary-action.md        # business type to primary action to where the phone belongs (never phone-first)
    ├── photography.md           # photographs as design: matched sets, masks, cut-outs, grade, selection swaps
    ├── better-every-time.md     # portfolio memory, business-fit resemblance check and useful lessons
    ├── aesthetics.md            # the beauty floor: colour harmony, depth and light, composition,
    │                            #   gallery calibration; measured on all 100 gallery pages
    └── formats/                 # 25 build recipes, one per kind of site, loaded only when chosen
        ├── index.md             #   the format map: signals, splitting questions, all 100 gallery pages
        ├── editorial-longread.md   scroll-journey.md    book-flip.md        interactive-story.md
        ├── living-scene.md         ambient-experience.md  single-screen-art.md  instrument.md
        ├── product-showcase.md     signature-reveal.md  heritage-brand.md   collection-cabinet.md
        ├── poster-type.md          themed-interface.md  live-bento.md       command-console.md
        ├── living-data-hero.md     data-reference.md    explainer-simulation.md  maker-tool.md
        ├── generative-studio.md    playable.md          everyday-tool.md
        └── product-film.md (Apple-style launch)         app-interface.md (dashboards and apps)
adapters/                        # thin per-tool command shims (see install below)
```

## Install

### Claude Code
Copy the skill folder into your project (or globally):
```powershell
# per-project
Copy-Item -Recurse webdesign-start <your-project>\.claude\skills\webdesign-start
# or global (all projects)
Copy-Item -Recurse webdesign-start $HOME\.claude\skills\webdesign-start
```
Then run **`/webdesign-start`** (it also auto-triggers on requests like "build me a landing page").

### Cursor
```powershell
Copy-Item -Recurse webdesign-start <your-project>\webdesign-start
Copy-Item adapters\cursor\webdesign-start.md <your-project>\.cursor\commands\webdesign-start.md
```
Then run **`/webdesign-start`** in Cursor's chat.

### Codex (OpenAI)
```powershell
Copy-Item -Recurse webdesign-start <your-project>\webdesign-start
Copy-Item adapters\codex\webdesign-start.md $HOME\.codex\prompts\webdesign-start.md
```
Then run **`/webdesign-start`**.

### Windsurf
```powershell
Copy-Item -Recurse webdesign-start <your-project>\webdesign-start
Copy-Item adapters\windsurf\webdesign-start.md <your-project>\.windsurf\workflows\webdesign-start.md
```
Then run **`/webdesign-start`**.

### Anything else (Grok, ChatGPT, aider, …)
Put the `webdesign-start` folder where the assistant can read it, then paste the bootstrap prompt from [`adapters/universal-prompt.md`](adapters/universal-prompt.md).

## Design lineage

Version 2 rebuilds the skill around the benchmark gallery [Claude Opus 5.5 · 100 HTML Files](https://github.com/MiaAI-Lab/Claude-Opus-5.5-100-HTML-Files). Close teardowns of its strongest pages and an analysis of all 100 prompts showed where the variety and finish come from. Each page starts from a dense creative-direction paragraph plus an identical quality block. The signature visuals are deliberately composed, whether original art or responsibly sourced photography, and every page was reviewed from screenshots before acceptance. The skill turns that method into a guided workflow. It links to the gallery as a study set and does not copy its code or prompts.

Earlier versions (1.x) centred on reference-site measurement, style and palette menus, mandatory component catalogs and a seven-loop strategy process. They produced dependable but similar-looking sites. The useful parts survive in lighter form: plain-language discovery, honesty rules, strategy essentials for business sites, the accessibility floor and the render-and-fix loop. The original design-principles layer was inspired by [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), and the strategy essentials descend from the seven-loop framework adapted from prompts attributed to Farhan (`@Farhan_Ai3`).

## Updating

The skill updates itself at the start of an engagement when Python 3, network access and write permission are available. A clean canonical checkout fast-forwards with Git. Copied installs download the canonical archive, validate it, replace the skill atomically, and restore the previous copy if installation fails. If automatic updating is unavailable, the engagement continues with the local version and says why.

`webdesign-start/VERSION` travels with every copy. See [CHANGELOG.md](CHANGELOG.md) for release history.

Each update now leaves a receipt in the run record, so a skipped update shows up as an open item instead of a silently stale install.

## Testing the skill

Three layers, from free to real:

```bash
python tests/bundle_check.py
```

Checks that a copied install is self-consistent: every file the skill names exists inside `webdesign-start/`, the updater's required files are present, `VERSION` matches the newest changelog entry, the fixed contract appears exactly once, and no tracked file names a private (git-ignored) file.

```bash
python tests/run_check_test.py
python tests/component_handoff_test.py
```

Proves the run-record checker: a complete run passes, and each skipped or faked step (no updater output, a fact without a source, a gallery summary passed off as a fetched prompt, a changed contract, a wrong-size screenshot, a third fix attempt, "ready" with an open item) fails with its own code.

```bash
node --test tests/agent-eval/grade.test.mjs
node tests/agent-eval/run.mjs
```

The first proves the grader on synthetic transcripts. The second runs a fresh Claude Code agent per scenario in a disposable workspace with only the tracked skill installed (no user settings, no other copy of the skill), then grades what it actually did: the order of the procedure, the files it created or left alone, and an independent re-run of the run-record check. Scenarios cover a request with no business named, prompt-only delivery, a small change, an audit, and (with `--all`) a full preview build. It spends real tokens, capped per scenario by `--budget`, and needs a signed-in `claude` CLI. The agent can run shell commands inside its throwaway workspace, the same trust as an ordinary session.

## Every kind of site in the gallery

The skill carries a build recipe for each kind of experience in the benchmark gallery. You don't pick one; discovery works out which fits:

product film (Apple-style launch) · app interface (dashboards) · editorial long-read · scroll journey · book / page-flip · interactive story · living scene · ambient experience · single-screen art piece · instrument · product showcase · signature object and reveal · heritage brand · collection or cabinet · poster or type-led · themed interface · live bento · command console · living data hero · data reference · explainer / simulation · maker tool · generative studio · playable · everyday tool

A site can combine them: a product showcase with one scroll-journey section, or a heritage brand with a small maker tool.

## The whole reference collection remains available

All 100 pages are indexed in `references/gallery.md` (and mapped to formats there); none is excluded by its palette, flatness, typography, grid or medium. `references/design-range.md` governs how audits are read: flat colors, pure black/white, multiple accents, conventional headline/action layouts, cards and expressive type are valid choices when appropriate. Style-audit codes are diagnostics; misleading content, missing rights, unreadable/mobile-broken layouts and nonworking promised controls remain real failures. The offline gallery is inspiration, not a ban on photography or a source of assets to copy.

## One preview, appropriate to the business

For real-business work and speculative previews, the default is one direction and one build. A few sentences about the business, its customers and available assets are enough to choose the style. No mandatory three candidates, parallel preview builds, blind-ranking agents or repeated clean QA loops. One focused desktop/mobile/full-scroll pass still checks facts, rights, accessibility and interactions; fix real defects and rerun affected checks. Broader written concepts or alternate renders are opt-in. Stock photos, cartoons and other media are all valid clearly identified preview placeholders. A favourite site is a quality reference, not a template for every business.

## Business imagery and variety

For real-business sites, choose the visual medium after an asset and rights check, before concepts. Photography, illustration, typography and mixed media are all legitimate; a favourite example establishes craft, not a house style. Record authentic versus illustrative assets, visibly disclose stand-ins, and keep the page and assets note in agreement. Never invent realistic business premises, staff or work to fill a photo gap. There is no universal image quota, mask, full-bleed hero or photo-versus-illustration recipe.

## Tips for best results

- **Just describe it.** You don't need design words or a clear idea. The skill asks what it needs.
- **Tell it what's true only of you.** "A two-chair barbershop in a 1920s bank vault in Austin, booked out for weeks" gives the concept far more to work with than "a barbershop website".
- **Supply what matters.** Audience, real content and usable assets matter more than choosing a visual metaphor. The skill does the research and synthesis.
- **Name things you love, including things that aren't websites.** Say what exactly you love about each. The skill records the trait and translates it; it won't clone the source.
- **React to the chosen direction.** Say which specific decisions work or miss the goal; alternatives are optional, not a required tournament.
- **Judge the first-frame render, not the description.** That checkpoint exists so you can redirect before the full build.
- **Keep `DESIGN-BRIEF.md` in the repo.** Future requests like "add a pricing page" read it and stay in the same world.


### Reference-led components and rendered craft review

Choose one business-fit direction from the full reference range, then use compatible elegant components where they help. `webdesign-start/references/component-sourcing.md` replaces the old library shortlist with BoardUI's official skill plus MCP/registry source workflow. Its selected source paths, dependencies and build instructions now reach preview builders in the bundle, with checked receipts. No catalog-sized context dump or component quota. Review actual desktop/mobile/full-page renders for composition, typography, spacing, imagery, coherence, finish and interaction states. One focused independent reviewer when available; disclose self-review otherwise. Fix concrete defects, rerun affected checks and escalate unresolved defects after two correction attempts. No extra concept previews or ranking tournament.

For full client sites, impressive, business-specific visual craft is a primary acceptance gate. Speculative previews add one reference-parity look (v5.0.0) beside the gallery pages they studied, on six fixed axes; it fixes finish gaps in the same build and never opens a new direction. Weak rendered craft remains an honest reported limitation, not proof that receipt checks establish beauty.

## Version 4: prompt-contract compatibility

Version 4.0.0 introduces `prompt_contract_version: 2` for new design routes. The outer run-record schema remains 1, but old design records lack required research, synthesis and critique evidence and are not silently migrated. The fixed Business Quality Contract's creative clause now permits useful repetition instead of requiring a different device per section; factual, accessibility and technical clauses are unchanged.

Do not replace a pinned production skill with these files piecemeal. Consumers must test the new checker, contract bytes, receipt fields and authorized artifact operations together. A consumer pinned to a reviewed v3.1 semantic contract remains on that contract until separately integrated. Publishing version 4 does not itself update production pins, verify deployed adoption, activate a new preview craft gate or release any hold. Installed copies using the updater may fetch main; pinned integrations require their own compatible update.

Prompt quality validation: see `tests/prompt-quality/README.md`. It separates deterministic procedure checks from blind judgments of specificity, coherence, relevance, feasibility, differentiation and factual fidelity. Rendered fidelity remains unverified until actual screenshots are reviewed.

### Sections visitors expect

Before writing a direction, the skill opens at least three real sites of the business's industry and records the sections they show. The page carries the recurring ones under the headings visitors look for, such as prices, stylists, hours and booking. Where a fact is unknown, the section is filled with a labelled sample instead of being dropped. The creative idea shapes how the site looks, never what its sections are, and the run record checks that each planned heading appears in the render.

### The component library

`webdesign-start/components/` vendors about 2,300 components from 14 MIT libraries, so a site does not reinvent date pickers, dialogs, carousels, forms, charts or marketing sections. React + Tailwind: shadcn/ui, BoardUI (free), coss ui (Origin UI's successor), Magic UI, Motion Primitives, Cult UI, Kokonut UI, Eldora UI, SmoothUI, Tailark, Kibo UI and UI Layouts. Plain HTML for single-file pages: HyperUI and Pines (Alpine). Our own taxonomy sorts them into 18 categories (booking and time, forms, overlays, navigation, charts and dashboards, marketing sections, text effects and more). `components/CATALOG.md` is the index, with one file per category, so an agent opens only what a page needs.

**Sites are built from the library, not from scratch.** The direction is written with components chosen and named by catalog id. Every interactive surface and at least one depth layer (background, text effect, motion or media) comes from the library. Hand-building is allowed only for an objective blocker (`no-match`, `honesty`, `accessibility`, `licence`), never for taste or effort.

The site starter (`components/starter/`: Vite + React + Tailwind v4 + `vite-plugin-singlefile`) compiles everything into one self-contained `index.html`, so even single-file previews use React components. The workflow:
- `run_check.py components scaffold` creates `site/`.
- `components add <id>` installs an item and everything it requires into `site/src/vendor/`. It rewrites imports so they compile, merges CSS and npm dependencies, and records source receipts with the MIT licence.
- `npm run build` writes `site/dist/index.html`.

The checker verifies all of it:
- the source is byte-identical to the vendored files;
- the paragraph names every chosen item;
- the site's own files import each one;
- the starter tokens were replaced;
- the output is one self-contained file.

These are completeness checks, not proof that a page looks good; render review stays separate. The maintainer index installs every React item into a scratch starter and hides the ~2% whose upstream never published files they import.

New preview/client records use `component_handoff_version: 2`; older receipts are refreshed with real evidence, never migrated. Maintainers refresh the library with `python tools/vendor_components.py fetch` and recategorize offline with `index`. Licences and commits are recorded in `components/sources.json` and each `vendor/<library>/_library.json`. Libraries that are not MIT (React Bits' Commons Clause, Preline, Tremor and HeroUI's Apache-2.0, BoardUI Pro) are listed there as excluded.
