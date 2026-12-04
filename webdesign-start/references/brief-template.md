# DESIGN-BRIEF.md template

**Load at:** Phase 3.

The brief is the project's memory. It is short on purpose: the Creative Direction Paragraph carries the design, and the rest records facts the build needs. Save it at the project root. Future requests ("add a pricing page") read it first and speak the same language.

```markdown
# Design Brief: [project name]

_Status: [draft | approved YYYY-MM-DD] · webdesign-start [version]_

## Scope and business fit

- **Mode:** single-direction business preview unless wider exploration explicitly requested.
- **Reference, if useful:** [any gallery number/link and the trait adapted, not copied].
- **Why this direction:** [in 3–5 sentences: visitor task; what imagery helps them judge; type character, palette roles and composition; why the combination fits this business; any salient resemblance to recent work and its reason].
- **Build count:** one preview; no required candidate set or alternative renders.
- **QA:** one focused desktop/mobile/full-scroll pass; targeted fixes and affected-check reruns.

## Creative Direction

[The Creative Direction Paragraph, or the site paragraph followed by one paragraph per page.]

## Business Quality Contract

[The Business Quality Contract block from creative-direction.md, unchanged.]

## Hero, action and portfolio

- **Hero type** (`hero.md`): [type]. First thing the eye lands on: […]. First thing the hand can do: […]. Composition chosen for the task; conventional is allowed.
- **Primary action** (`primary-action.md`): [verb + object] · what the visitor can do in the first frame: […] · where the phone appears: […]
- **Representative journey** (`review.md`): […] through the first substantial section to the action's useful result. Include a meaningful control or failure state if applicable.
- **Signature devices, if useful:** […] (recent repetition is a fit check, not an automatic veto)
- **Imagery** (`photography.md`): [authorized actual / licensed stock / cartoon or other illustrative placeholder / mix] · source/rights: […] · truthful disclosure: […] · phone crop: […] · missing launch assets: […]
- **Functional promises:** [navigation/contact/browsing or useful custom controls; no gimmick quota]
- **Palette and type signals** (`craft.md` §8–9): [each palette role and the type voice, with the business signal it came from]. Full client sites add a **recent-work check** (`better-every-time.md`); preview mode omits it.

## Build mode

[Single file (online | offline) | Project: framework, styling, where it deploys], as the user chose, per build-standards.md. External requests: [fonts, CDNs, APIs].

## Tokens

The paragraph's values, defined once. Copy this into the build.

| Token | Value | Job |
|---|---|---|
| --ground | #… | [material] |
| --ink | #… | text |
| --accent | #… | [its one job] |
| … | | |
| Display type | [stack or font] · [treatment] | |
| Text type | [stack or font] · [size/measure] | |
| Label type | [stack] · [size, case, tracking] | |
| Easing | [named curves] | [what each is for] |
| Light, only if used | [scene lighting tokens] | [why this scene needs them] |

Palette check: `python3 scripts/palette_check.py .webdesign-start/tokens.json` → [raw result; actual defects and corrections, or screenshot-backed style dispositions].

## Beauty floor declarations

Per `aesthetics.md`. The review checks the render against these.

- **Relevant craft decisions:** [type scale/measure, spacing, imagery/crops, palette roles and component detail].
- **Depth/light, only if used:** [why it helps; projection and lighting for a spatial scene, or flat/photographic/typographic treatment]. No depth-cue quota.
- **Focal/reading order:** [desktop and phone priorities; honest focal region if using the squint diagnostic].
- **Mobile recomposition:** [what changes to keep the task, imagery and controls useful].
- **Reference traits, if useful:** [selected traits and where they appear; no required comparator count].

## Component plan

Surface by surface, per `component-sourcing.md`. Every component is restyled to the tokens above.

| Surface | Component | Source | Restyle (tokens, material, motion, content) |
|---|---|---|---|
| Hero | … | … | … |
| Headline treatment | … | … | … |
| [Section] device | … | … | … |
| Primary action | … | … | … |
| Navigation / menu | … | … | … |

## Diagnostic decisions and unresolved defects

Preserve raw findings. For an intentional aesthetic choice within the approved brief, record the screenshot, code and concrete business/design reason; this needs no extra approval round. Actual factual, rights, access and functional defects remain blockers. Record separately any change that requires owner approval under the existing scope.

- [finding] · [revision/screenshot] · [reason or targeted correction; unresolved if still failing]

## Build ledger

Every promise in the paragraph, copied out as a checklist. Phase 5 builds against it; the review's completeness gate ticks it from the render.

- [ ] Hero: [what it must show and do]
- [ ] Section: [name] with [content-appropriate form]
- [ ] Interaction: [verb] → [visible result: the selection's photo, price and description change]
- [ ] Optional detail, if promised: [detail]
- [ ] Mobile: [recomposition]
- [ ] Ending: footer with [facts], [sample/fiction note if any]

## Business essentials

- **Visitor:** … **Primary action (from how customers buy):** … **Promise:** …
- **Proof we actually have:** … (none invented)
- **Must-have content:** hours, address, prices, … (per strategic-loops.md)

## Content inventory

| Section / page | Content status | Source |
|---|---|---|
| … | real / placeholder / needed | … |

## Assets

- Real photography: [what exists, quality, how the concept treats it]
- Logo / wordmark: [authorized asset / plain typesetting / original concept; never imply copied branding]
- Still needed from the client: …

## Decisions log

- [date] [decision and why, e.g. "Chose a browsable image index because visitors compare finished work"]
```

Keep the brief under about 150 lines. If it grows, the paragraph is probably missing a decision that the rest is trying to make up for.

