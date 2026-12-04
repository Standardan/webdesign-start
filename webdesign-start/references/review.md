# Review: inspect the actual design

**Load at:** Phases 4 and 7, small visual changes and audit-only requests. `design-range.md` governs the full style range. This is a rendered craft review, not a numeric beauty certificate.

## Before the render: prompt preparation

New design routes finish discovery, research, reference synthesis and the bounded prompt critique before the prebuild gate. Prompt-only work specifies the visitor journey and its eventual acceptance checks in the delivery.

## Representative journey

Before extending a preview or client design, use the deliverable's actual stack and assets to build the opening, one substantial section and the first useful result of an action. That result can be an inner route, an expanded state, the answer the visitor came for, or the handoff to a real external destination. A simple page can be its own slice. Use honest local or preview states when a backend or public launch is pending.

Render at 1440×900 and 390×844. Inspect the opening and next substantial section at both widths, then do the task from the ordinary entry point and confirm the result. Choose an adverse state that matters to the journey, such as keyboard focus in a short phone viewport, no search results, or a service unavailable state. For motion, follow the actual trigger through to its settled state and check reduced motion. Look at the pixels around a focused control as well as exercising it. Inspect the changed scope again in the finished site.

In `steps.first_frame`, record:

- `screenshots`: the two opening captures as `{path, viewport}`.
- `visitor_task` and `outcome`: what you tried from entry through the result and what happened. Set `result` to `pass` or `fail` based on that attempt.
- `observations`: `opening`, `below_fold`, `destination` and, when applicable, `adverse`, each with `path`, `viewport` and `evidence`. Reuse an image if it shows both observations. If no revealing adverse state applies, explain in `adverse_not_applicable`. Describe the composition at both widths and how the depth mechanism from the direction reads, including any composition supplied without a library effect.
- `findings`: an array, empty if there are none. For each substantial issue, give `id` (use the audit code for a detector finding), `evidence` (observation, impact and reason), `status` (`fixed`, `accepted` or `unresolved`), and `before` as `{path, viewport}`. A fix also needs an `after` capture. An accepted finding needs an observation about the same concern. For a formulaic hero warning, button behavior and legibility alone do not address composition. Keep correction attempts in the run's existing `defects` log, two per defect across the slice and the full build.
- For a client, store the feedback `quote` or explicit `waived: true`. The waiver covers the feedback pause. Run the same builder inspection. If rendering is unavailable, record the inspection as `unverified` with a reason.

For version 2 records, include the [rendered craft evidence](#rendered-craft) here. Check this step before extending the design. For a small preview that already fits in the slice, reuse unchanged evidence in the final check.

## Rendered craft

Use the same inspection pass and screenshot set. At the representative journey and final review, inspect the main action and the handoff between sections at both required sizes. Review using the actual content and interface, without relying on the paragraph, a component name, a working click or a density score as a visual verdict.

- **Primary action.** Inspect the resting control in context and check focus. Identify the visible detail that communicates the action, its state or its relationship to adjacent information. A stretched rectangle with an arrow and token color is a finding when it reads as a generic insert. A pill with the same treatment has the same problem. Check legibility, prominence and touch area after changing the treatment.
- **Section flow.** At the slice, inspect the opening into the next substantial section. For a single uninterrupted tool, compare neighboring areas or the opening and result instead. At the end, scan the full scroll, then capture the weakest handoff between neighboring sections. Name what leads into what, where the eye goes next, and why the shared structure or change fits the content. A stack of giant headings, equal text/media arrangements and stock graphics can look templated even when it uses the full width. Use [layout-cadence.md](layout-cadence.md) when a sequence feels generic. Apply its diagnostics to the observed concern at hand. A clear schedule or side-by-side comparison may earn repetition. Decorative charts, tabs or animation still need a reading purpose.

In version 2, set `craft.primary_action` and `craft.section_flow` on `first_frame` and on the final `objective_check` (preview) or `review` (client). Each entry has `result` (`pass` or `fail`), `evidence` naming the control or handoff and the visible observations at both sizes, and `screenshots` as `{path, viewport}` entries at 1440×900 and 390×844. Existing captures may be reused when they show the concern. Record defects in the existing findings or defects log with before/after evidence and stay within the same two attempts per defect. If rendering is unavailable, mark the enclosing step `unverified` with the reason. The checker verifies the receipt and screenshot dimensions. The reviewer judges the pixels.

## Preview mode: one objective pass

A preview uses the first-pass checklist (`build-standards.md`, `craft.md` §8–9). After the representative journey and any extension, run the six objective checks below and look once beside the gallery pages this run studied. No comparison with the owner's other sites or earlier builds, no ranking, no second direction.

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
- `below_fold`: compare how adjacent sections change reading order, scale or focal material as the subject changes. Use the final `craft.section_flow` observation. Width and fill alone cannot establish this verdict.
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

Phase 4 is a builder checkpoint. Carry its evidence into the full-site review. At Phase 7, use one focused independent reviewer when available, passing the compact brief, reference traits, captures and visitor task. Without one, perform a separate cold review and disclose self-review. Reuse current screenshots until a relevant change invalidates them. If rendering is unavailable, report visual review as **unverified** and provide the code-based findings.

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

The run record's `review` entry holds the screenshots, the eight rubric verdicts under `composition`, `typography`, `spacing`, `imagery_color`, `coherence`, `detail`, `interaction_states` and `mobile`, and a `findings` array in the representative journey format above. Include a disposition for every consequential warning, including any `HERO` still in the saved layout audit. Keep the raw audit evidence. Run the final check before reporting.

- Build/brief: scope, chosen direction/reference traits, primary visitor task.
- Evidence: desktop/mobile/full-scroll captures, meaningful states, actual viewport sizes, reviewer independence or disclosed fallback.
- Hard checks: passed, failed and unrun checks; raw diagnostic findings plus intentional design decisions.
- Craft: eight rubric verdicts with observable evidence; strongest decision and most important weakness.
- Components/assets: selected sources and license/version notes, placeholder identities and assets still needed.
- Corrections: defects fixed, affected checks rerun, attempt count for any recurring defect.
- Final status: ready, unresolved or visual review unverified; name every blocker and owner decision needed.

Never report an unresolved failure or an unperformed visual review as complete.
