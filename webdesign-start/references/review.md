# Review: inspect the actual design

**Load at:** Phases 4 and 7, small visual changes and audit-only requests. `design-range.md` governs the full style range. This is a rendered craft review, not a numeric beauty certificate.

## Before the render: prompt preparation

New design routes complete the researched brief, transformed-reference synthesis and bounded prompt critique in `creative-direction.md` before the existing prebuild gate. Those judgments concern the build prompt, not an unseen website. They do not alter the preview final acceptance policy below or authorize additional renders. A compliant prompt may still yield a weak render; sample evaluations must report that separately.

## Preview mode: one objective pass

A preview is a speculative build with no client in the loop. It is built right (`build-standards.md` first-pass checklist, `craft.md` §8–9), then checked once: the six objective checks below, then one look beside the gallery pages this run studied. No comparison with the owner's other sites or earlier builds, no ranking, no second direction.

Capture 1440×900 and 390×844 first frames and the full scroll, then check:

1. **Facts:** every name, number, hour, price, policy and operational claim traces to the verified source facts; nothing invented or implied (`human-copy.md` §2b). Structured data matches visible copy.
2. **Rights and disclosure:** stand-ins and original art are labelled beside the image, readable at phone size, and agree with the assets note.
3. **Assets load:** every image, font and script reports loaded under the delivery constraints; no console errors; no fallback-font surprise.
4. **Layout:** no horizontal overflow, cut-off or overlapping text at 1440 and 390; the primary action sits fully inside the 390×844 first screen.
5. **Function:** every link resolves, every promised control changes what it promises, forms are inert or labelled as previews.
6. **Access:** text contrast, visible focus, keyboard reach, reduced motion.

Record each result with its evidence in `run.json` `objective_check.checks` under `facts`, `rights`, `assets`, `layout`, `function` and `access`, with the two screenshots in `objective_check.screenshots`. Fix each named failure in the same build with a targeted change, recheck only what changed, and stop after two attempts at one defect (escalate it as unresolved). Report evidence per check.

### Reference parity: as finished as the pages it learned from

The benchmark is the gallery, so the preview is held to the gallery pages it studied, once. Six objective checks passing does not make a page as good as those pages: three 2026-11 previews passed every check and still showed a font the owner called ugly, half-empty sections, a hero diagram blank at load and whole sections of bracketed placeholders.

Open each page from this run's gallery picks (`https://miaai-lab.github.io/Claude-Opus-5.5-100-HTML-Files/<NNN-slug>.html`) at 1440×900, save its first frame, and look at it beside the preview's first frame and full scroll. For each axis, write what the two screenshots show and a verdict, `level` or `gap`:

- `finished_at_load`: a capture taken at load shows the hero's subject, not an empty stage that draws itself in later.
- `crafted_detail`: the first frame holds as many made, specific things as the reference (a room with its fire, lamp and window, not one window on a bare wall).
- `type`: the display face has the reference's confidence of scale and weight, it is a real embedded face, not a system fallback, and it is the face the direction named.
- `below_fold`: later sections are composed as carefully as the first screen; no lone card beside an empty half, no repeated flat background standing in for a section's design.
- `depth`: light, shadow, layering and material where the reference has them.
- `content`: sections carry substance; unknown facts are designed as labelled samples or one compact line (`creative-direction.md`), never a wall of brackets.

A gap gets a targeted fix in this same build, within the paragraph's direction, and is rechecked from a new screenshot. The two-attempt rule applies: what is still a gap after two attempts is `unresolved`, and the run ends unresolved, not ready. This is finish, not taste: it does not license a new idea, a second direction, a different reference or another round. Record it in `objective_check.parity`: `references` (page, screenshot path, viewport) and `axes` (`verdict`, `evidence`, and for a gap `fix` and `result`). If the gallery cannot be reached, mark `objective_check` unverified with that reason.

### Fill: measured, not judged by eye

The parity look above is self-graded, and a builder grading its own page tends to call it level. `scripts/fill_audit.js` measures what eyes excuse. Paste it into the page at 1440×900 and again at 390×844. It scrolls the page and marks text, images, media and controls (not section backgrounds, faint overlays or empty cards). Save each result as JSON (`.webdesign-start/fill-1440.json`, `fill-390.json`) and list both in `objective_check.fill` by viewport. It reports:

- `FILL`: more than a third of the screens below the first carry under 20% content.
- `SPAN`: the median content row uses under 30% of the width at 1440 (40% on a phone).
- `VOID`: more than 480px of page with no content.

It was calibrated on 20 gallery pages and three sparse salon previews. It flagged all three previews at 1440, and three of the 40 gallery measurements were borderline. A finding is fixed in the layout (wider compositions, photographs, type set larger, sections merged), then the audit is rerun and the new JSON saved. Mark one deliberate quiet moment with `data-quiet` rather than arguing a finding away. Under the two-attempt rule, a finding still open leaves the run unresolved.

Preview mode stops here. The rest of this file is for full client sites.

## Primary acceptance gate: impressive custom design

The product is a beautiful, business-specific website. A compelling first impression and polished full-page/mobile experience are primary acceptance criteria, not optional polish after technical checks. Generic, incoherent or unfinished output fails this gate even if every script passes. Identify the concrete localized weakness and correct it within the focused revision budget. Hard factual, rights, accessibility and functional requirements remain necessary; neither gate substitutes for the other.

## One focused review

Build one preview in the chosen direction. Capture the actual desktop (1440×900) and mobile (390×844) first frames and the whole page, with overlapping scroll captures where needed. Inspect relevant intermediate widths when the layout changes or a defect appears. Inspect meaningful control states and reduced motion; do not manufacture every possible permutation. Reuse unchanged captures and test evidence.

Phase 4 is a builder checkpoint; carry its evidence into the full-site review. At Phase 7, use one focused independent reviewer when available, passing a compact brief, selected reference traits, current render links and visitor task, not duplicated full conversation/repository context. Reuse current screenshots until a relevant visual change invalidates them. The reviewer evaluates this design, not three alternatives, and does not run a popularity contest or recruit more rankers. Without an independent reviewer, perform a separate cold review and disclose that it was self-reviewed. If rendering is unavailable, report visual review as **unverified**, provide the code-based findings, and request the missing screenshots; source inspection never substitutes for seeing pixels.

For a small UI edit, review the changed surface and its surrounding composition. For audit-only requests, report findings without building. Prompt-only work specifies this future gate but does not claim it ran.

## 1. Hard checks

Verify the build ledger and promised content, facts, source rights, truthful placeholder identity, working navigation/actions, keyboard and touch use, visible focus, labels/dialog behavior, contrast/readability, load/error handling and agreed performance budget. Check the full scroll for collisions, unintended overflow, blank content and broken images. Test a deliberate horizontal experience for a discoverable, accessible navigation path rather than banning the format.

Keep detector output intact. Layout/palette/style findings are diagnostic under `design-range.md`; a clean script does not prove a beautiful site, and an intentional style choice is not a forged CLEAN result. Actual accessibility, factual, rights, safety or functional failures remain blockers regardless of aesthetic merit.

## 2. Visual craft rubric

For each dimension, give **strong / needs work / unverified**, with a screenshot/state reference and a specific observation. A terse row is sufficient. Do not invent problems to reach a quota, average away a defect or use star counts as a quality score.

| Dimension | Inspect in the actual render |
|---|---|
| Composition and hierarchy | Clear reading order and focal priorities suited to the visitor task. The offer and next step are understandable; density, quiet space and balance feel deliberate. Dense dashboards and quiet posters can both succeed. |
| Typography | Intentional type scale, weight, leading, measure, line breaks and readable body copy; display character supports the chosen reference traits. No accidental widows, illegible image overlays or fallback-font surprises. |
| Spacing and rhythm | Consistent relationships, alignments and optical balance; varied or repeated sections serve the content. No unexplained voids, cramped phone layouts or arbitrary padding. |
| Imagery and color | Appropriate medium, credible subjects, clean crop/resolution, purposeful palette and adequate contrast. Inspect stand-ins and nearby disclosure. Flat fills, photography, cartoons, black/white and many colors are all eligible. |
| Coherence and business fit | Reference traits, copy, components and media read as one business-specific design across the full page. Remove demo branding/content, mismatched radius/shadow/type systems, irrelevant effects and generic claims. |
| Detail and finish | Buttons, icons, borders, image edges, separators and small labels look deliberate at real size. No default demo leftovers, fuzzy enlarged art, clipped glyphs or carelessly assembled modules. |
| Interaction states | Relevant default, hover, focus, pressed/selected, disabled, loading, success, empty and error states are legible and consistent. Async feedback reflects real state; keyboard, touch and reduced motion work. Static sites need no invented interaction. |
| Mobile usefulness | Recompose priorities, crops and controls for the phone. Preserve the offer, readable content and useful next action without overcrowding or hiding essentials. |

### The intentionality test

Connect the compact business-fit direction to the actual render: visitor task, useful imagery, type character, palette roles and composition. Name any chosen reference traits and explain where they appear. Familiar choices need a concrete benefit here; “intentional” alone is not a rationale. Then identify the strongest craft decision and the most important remaining weakness, if any. “Looks modern,” “premium,” “no AI slop” or “all audits passed” alone are not evidence.

Look specifically for a pile of unrelated library demos; repeated stock sections with no content reason; competing effects; vague filler copy; generic images that do not explain the offer; inconsistent tokens; weak hierarchy; and a beautiful hero followed by unfinished sections. Familiar patterns are not inherently defects. Judge whether their execution is intentional, cohesive and appropriate here. Do not ban gradients, cards, grids, serif type, illustration or any other legitimate ingredient.

A genuine **needs work** finding requires a concrete fix before calling the design finished. A subjective owner preference may be recorded for a decision; do not disguise unresolved weaknesses as a pass. Aesthetics cannot compensate for failed hard checks.

## 3. Targeted correction, bounded cost

Fix the highest-impact defect first and re-render/recheck only affected surfaces and dependent behavior. No mandatory clean-loop count, alternative builds or three-ranker tournament. After at most **two correction attempts for the same defect**, stop cycling and escalate with the current screenshot, what was tried, remaining impact and a proposed next decision. It remains unresolved; escalation or exhausted budget is never acceptance. Additional rebuilds/exploration require a real blocker or explicit owner request.

In this same review, compare a few already available recent screenshots using `better-every-time.md` "Recent-work check", with no fresh comparator rendering, extra session or ranking. Inspect headline color/italic emphasis across the full scroll, including headings beyond the first viewport and content revealed by controls. Save a concise ledger entry and a generalizable lesson if one was learned, keeping private client data out of public guidance.

## 4. Review record

The run record's `review` entry holds the receipts: the screenshots and the eight rubric verdicts under `composition`, `typography`, `spacing`, `imagery_color`, `coherence`, `detail`, `interaction_states` and `mobile`. `run_check.py check` must pass before the report.

- Build/brief: scope, chosen direction/reference traits, primary visitor task.
- Evidence: desktop/mobile/full-scroll captures, meaningful states, actual viewport sizes, reviewer independence or disclosed fallback.
- Hard checks: passed, failed and unrun checks; raw diagnostic findings plus intentional design decisions.
- Craft: eight rubric verdicts with observable evidence; strongest decision and most important weakness.
- Components/assets: selected sources and license/version notes, placeholder identities and assets still needed.
- Corrections: defects fixed, affected checks rerun, attempt count for any recurring defect.
- Final status: ready, unresolved or visual review unverified; name every blocker and owner decision needed.

Never report an unresolved failure or an unperformed visual review as complete.
