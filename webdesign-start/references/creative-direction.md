# From researched intent to a builder prompt

**Load at:** the prompt-authoring stage for preview, client and prompt-only routes. Read `research.md` first. This file holds creative synthesis, bounded critique, builder handoff and the fixed Business Quality Contract.

The gallery is a benchmark for decisions, not a word-count target. A strong prompt gives the builder a coherent idea with visible implementation consequences. Use `prompt-evidence.md` for the receipt field names. A completed record is evidence of a process, not proof of originality or beauty.

## Study the mechanism, not the surface

Read the complete selected gallery prompts (`gallery.md`). Ask how their subject determines the composition, materials, information order and useful interactions. A sketchbook's binding can explain navigation; a coffee selection can explain product controls. These are observations, not mandated metaphors. An ordinary, exceptionally composed photograph-led site is equally valid.

For each reference, record a short **principle / business fit / transformation / rejection** in the synthesis receipt. Explain what changes for this audience and content. Reject an attractive device if its information model, assets or interaction would not work here. Do not splice a hero from one reference onto another reference's palette and a third's animation. The result must have a reason to belong together. Source text stays in research evidence, never copied into the skill or builder prompt.

## Choose one direction

Use the researched brief to make the decisions the builder would otherwise average:

- **Governing idea:** what organizes this site's content and visual language, and why it helps this visitor make the primary decision. A clear information hierarchy can be the idea; no novelty object, metaphor or signature animation is compulsory.
- **First frame:** describe the actual composition, focal subject, scale and spatial relationships. Specify the business identification and primary action, including the first phone screen. “Premium hero” is not a composition.
- **Image strategy:** actual available assets or an honest feasible stand-in; subject, crop, role and fallback. Do not quietly turn missing photographs into procedural illustrations. Avoid claiming an image, font or license was verified when it was not.
- **Type and palette:** identify roles and intentional relationships appropriate to the business. Specify values and deployable stacks where they remove ambiguity. Monochrome, restrained or vivid designs are all eligible; there is no color count or mandatory font pairing.
- **Page progression:** what the visitor learns or does, and how the governing idea persists below the hero. Repetition can clarify a collection, price comparison or process; variation must serve content rather than a device quota.
- **Behavior and mobile:** concrete actions and visible results only where useful, with feasible data and controls. Static is valid. Explain mobile recomposition, reading order, and the treatment of any nonessential motion, not merely “responsive.”
- **Components:** compose the direction from the vendored library (`component-sourcing.md` §1). Every interactive surface and at least one depth layer (background, text effect, motion or media) is a library item, named in the prompt by its catalog id with how it is configured and coloured. The idea decides how the parts are staged; it is not a reason to hand-build parts the library already has.

- **Unknowns are designed, not left as holes.** A loose request supplies a name and a mood, so most of the page's facts are unknown. The gallery's pages look rich because their content is invented; ours cannot invent, so the direction decides how every section still looks finished. Show sample content in its real shape under one clear label per block ("Sample menu: drinks and prices are placeholders", 13px or larger), fill sections with what research makes true in general (the coastline, the ridges in winter, what a fork service involves), and fold the unknown contact facts into one compact line. A section made mostly of bracketed fields ("[street address to come]", "price soon" on every row) is an unfinished page, not an honest one.

Keep alternatives as brief private reasoning only if a real ambiguity calls for them. Deliver one direction and build one preview. Missing facts do not license invented proof, prices, response times, booking systems or interactive data.

## Write the final prompt

Write original, direct prose: concrete nouns, relationships and behaviors rather than a list of mood adjectives. A dense paragraph often works; use a few short paragraphs when complexity needs them. There is no mandatory opening, quoted brand name, word range, section count, palette count, interaction count or delight. Include enough detail to make the important decisions non-optional, then remove repeated or low-value instructions. The schema retains the name `paragraph` for compatibility with existing artifact names, not to enforce one literal paragraph.

The final direction must be usable without its research notes. It carries the selected idea, decisive composition, type/image strategy, content progression, primary action, mobile behavior and limitations. Verified factual content is supplied separately in the builder bundle. Distinguish a creative choice from a claim about the business. Facts and user constraints always win over a reference.

## One bounded prompt critique, before spending on a build

Read the draft as a skeptical builder. Record specific evidence for these questions, not just ticks:

- **Specificity:** after swapping the name, could this describe a different business without meaningful changes? Identify the decisions actually grounded in this brief; a name and hex codes alone are not specificity.
- **Coherence:** do the first frame, later sections, imagery, type and behavior express one direction, rather than a collection of fashionable components?
- **Reference transformation:** what did the references teach, and how was that lesson changed rather than copied?
- **Feasibility:** can the selected assets, fonts, controls and data be delivered within the actual mode and budget? Are unknowns and fallbacks explicit? Does the handoff distinguish the current prompt author from the eventual builder, without contradictory build/render instructions? Are the interactive surfaces and the depth layer named library items rather than parts the builder would hand-build?
- **Fact fidelity:** do all business claims trace to supplied or checked sources, with inferences separated?
- **Mobile:** is the important composition and primary decision specified for a phone, not merely stacked or shrunk?

One critique pass may produce one targeted prompt revision. Preserve the original prompt and describe what changed. If a blocking issue remains, mark it unresolved rather than claim ready; do not run a tournament or iterate indefinitely. A new user requirement is a new decision, not a reason to conceal a failed critique. The final critique receipt is bound to the final prompt's SHA-256; editing the prompt invalidates it. A machine can verify evidence shape and freshness, not the truth of the critic's judgment. Independent sample evaluations must inspect the actual prompts and renders.

## The builder bundle

Hand a fresh builder context only:

1. the final creative direction;
2. the Business Quality Contract below, unchanged;
3. verified facts labelled as the only business facts available;
4. one build line for the real stack and delivery mode, plus selected asset/disclosure notes and necessary unknowns/fallbacks;
5. for preview/client builds, the exact short implementation appendix from `component-sourcing.md`: the surfaces with their chosen library items or native reasons, source and licence paths, dependency/theme wiring, compile command and output directory. The default build line reads: "Build in `site/` (the scaffolded component starter) with the installed library components, set the tokens in `src/index.css`, and run `npm run build`; the deliverable is `site/dist/index.html`, one self-contained file (clause 9)." The fixed contract stays unchanged.

Keep raw searches, reference text, discarded concepts and critique deliberation outside this bundle. Save the exact bundle to `.webdesign-start/bundle.md` and record whether a fresh context actually received it. If the environment cannot isolate the builder, use the same bundle but report `self`; do not claim fresh-context equivalence. Respect the receiving tool's size limit by removing repetition, never silently truncating the contract or necessary facts.

For multi-page work, keep one shared direction and concise page-specific instructions. Client approval checkpoints remain. Preview final review remains the objective pass in `review.md`; this prebuild critique does not authorize extra customer builds or change live craft-acceptance policy.

## The Business Quality Contract

Append this block **unchanged** to every paragraph, in the brief and in any prompt you hand over. Its wording is deliberately fixed and short; the paragraph varies and the contract does not. Change it only here, and record the change in the changelog.

```text
BUSINESS QUALITY CONTRACT (applies to every page of this site)
1. Facts. Use only the facts supplied. Anything not supplied (phone, hours, prices, reviews, years in
   business, awards, staff, licences, payment or booking methods, response times) is left out or shown
   as a clearly marked placeholder. No invented testimonials, logos, numbers or guarantees.
2. First screen. At 390x844 and 1440x900 the first screen is finished: the business name, what it does
   and where, and the primary action, fully visible with nothing cut off.
3. Real fonts. Display and text faces are licensed web fonts embedded in the build (for example an
   @fontsource package), so every visitor sees the same faces. A system stack only when the user asks
   for no font files. Check document.fonts: every declared face reports loaded.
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
    finished first frame before any interaction, and coherent details throughout. Composition,
    imagery and typography serve this business and its visitors. Repeat useful patterns where they
    aid understanding; do not substitute a generic section template or decorative effects for the idea.
    Copy written the way the owner talks (no lorem ipsum, no em dashes, no stock AI phrases); every
    control does what it says.
```

The build mode (`build-standards.md`) may add constraints. Full client sites add the approval checkpoints, component plan and polish pass described in `SKILL.md`.

## Prompt-only delivery

When the user wants a prompt to take elsewhere, the **current author stops after prompt preparation**: no implementation, screenshots or claimed render verification. This is an execution boundary for the author, not an instruction to put in the eventual builder's prompt. Keep process notes (including “do not build now,” updater limitations and research receipts) outside the copyable bundle.

Deliver one build-ready bundle containing the creative direction (or site and page directions), contract, verified facts and necessary asset/fallback notes, and one build line addressed to the **eventual builder**. Include this conditional review line: "When implementing this prompt, before completing the build, render at 1440×900 and 390×844 and check every contract item against the page. Fix named defects; after two attempts at one defect, report it as unresolved. If rendering is unavailable, report that verification as unverified; do not claim it passed."

Put the bundle in one fenced block so it copies cleanly, and save the same block to `.webdesign-start/prompt.md` for the run record. After saving delivery, run `run_check.py check` (no `--through contract`: prompt-only has no contract step). Outside that block, state that only a prompt was produced and no site was built or rendered. Report the actual final status: checker `clean` can describe an honestly recorded `unverified` run, not build permission or a verified render. A future builder must still respect the user's authorization and applicable prebuild/approval gates; delivery of a prompt is not permission for this author to start a build.
