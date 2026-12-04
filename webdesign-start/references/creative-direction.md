# From researched intent to a builder prompt

**Load at:** the prompt-authoring stage for preview, client and prompt-only routes. Read `research.md` first. This file holds creative synthesis, bounded critique, builder handoff and the fixed Business Quality Contract.

The gallery is a benchmark for decisions, not a word-count target. A strong prompt gives the builder a coherent idea with visible implementation consequences. Use `prompt-evidence.md` for the receipt field names. A completed record is evidence of a process, not proof of originality or beauty.

## Study the mechanism, not the surface

Read the complete selected gallery prompts (`gallery.md`). Ask how their subject determines the composition, materials, information order and useful interactions. A sketchbook's binding can explain navigation; a coffee selection can explain product controls. These are observations, not mandated metaphors. An ordinary, exceptionally composed photograph-led site is equally valid.

For each reference, record a short **principle / business fit / transformation / rejection** in the synthesis receipt. Explain what changes for this audience and content. Reject an attractive device if its information model, assets or interaction would not work here. Do not splice a hero from one reference onto another reference's palette and a third's animation. The result must have a reason to belong together. Source text stays in research evidence, never copied into the skill or builder prompt.

## Choose one direction

Use the researched brief to make the decisions the builder would otherwise average:

- **Governing idea:** what shapes this site's look, voice and composition, and why it helps this visitor make the primary decision. A clear information hierarchy can be the idea; no novelty object, metaphor or signature animation is compulsory.
- **Sections come from the industry, not from the idea.** The page carries the `visitor_sections` from research, under the headings visitors look for ("Services & prices", "Our stylists", "Hours & location", "Book"), in the order those sites use unless the primary action argues otherwise. The idea decides how each section looks; it never renames, merges or replaces one with a section about the concept ("What the two chairs are for", "How the time goes"). A real owner advertises what they do, what it costs, who does it, when they are open and how to book.
- **First frame:** describe the actual composition, focal subject, scale and spatial relationships. Specify the business identification and primary action, including the first phone screen. “Premium hero” is not a composition.
- **Image strategy:** actual available assets or an honest feasible stand-in; subject, crop, role and fallback. Do not quietly turn missing photographs into procedural illustrations. Avoid claiming an image, font or license was verified when it was not.
- **Type and palette:** identify roles and intentional relationships appropriate to the business. Specify values where they remove ambiguity. Monochrome, restrained or vivid designs are all eligible; there is no color count or mandatory font pairing.
- **Type is chosen, not defaulted.** Take the display face from this business's own signals (its trade's lettering, its sign, its era, its materials) and name the exact family, weight, width, size at 1440 and at 390, tracking and case. A soft serif and a neutral sans, both at regular weight and moderate size, is the generated-site look whatever the families are; give the display face a job (very large, very heavy, very condensed, set in caps across the width, or one face carrying the whole page) and say what it is. `scripts/overused_fonts.json` lists faces AI-built sites reach for by default; the checker refuses them unless the user asked for one. That file is what not to default to, never a menu.
- **Use the width.** Say what fills each section at 1440: a photograph, a price board across several columns, large type, a working control. A narrow text column centred or pushed left beside empty space reads as unfinished, and a card with three lines in it is still empty. One deliberate quiet moment per page is allowed; mark it `data-quiet`. `scripts/fill_audit.js` measures this in the render.
- **Compose the scroll.** Keep the expected headings and decide what the visitor sees first in each substantial section, where the heading belongs, and how the section follows the previous one on desktop and phone. Let the content lead. For example, a care instruction can sit against the actual detail it describes, with its heading the size of a caption. Save display scale for the moments that earn it. Repeat a visual structure when the visitor is comparing like things. If unrelated sections can trade their heading, columns and graphic without changing layout, recompose them around what they explain. A fabricated chart, icon tile or tab set does not give thin content a job. Use a diagram when the reader can learn a real relationship from it.
- **Visitor journey:** name what a visitor needs to accomplish. Describe the first substantial section's content and visual hierarchy, then say what happens when the visitor follows the primary action. For example, “Show activities in immersive cards” leaves the job open. “Let a new member choose a pictured workshop, then show its verified prerequisites and registration option” gives both sections a job.
- **Behavior and mobile:** specify reading order, crop or scale changes, and the meaningful control or data states. For motion, name the trigger, what changes, what stays anchored, and the reduced-motion result. A pending indicator follows actual work. A static route or an external handoff can be the result.
- **Components:** choose library items for their behavior and their visible contribution (`component-sourcing.md` §1). Name their catalog IDs. Specify how the main action sits in its surroundings and reads at rest, on focus and after activation. Say what creates depth, whether it is a reused part or the composition itself.

- **Size the page to the visitor, not to the facts.** Facts limit what the page *claims*; they never set its scope or its idea. Build the sections real sites of this industry carry (`visitor_sections`), then fill each one under the unknowns rule below. "Two services, so two plates", "five facts, so a short page", "the page's candour is the design" and a section listing what is not known are failures: honesty is the floor every page stands on, never the concept.
- **Disclosures have one quiet home each.** The fictional or preview label sits once in the header or footer. The not-sent notice for an unconnected form sits beside its submit button in body size, not in the hero. Sample blocks carry their one label; stand-in photos carry a short caption on or under the image; credits and the assets note live in the footer. Nothing else on the page talks about itself. Decorative patterns, textures and backgrounds depict nothing and need no label (contract clause 6).
- **Unknowns are designed, not left as holes.** A loose request supplies a name and a mood, so most of the page's facts are unknown. The gallery's pages look rich because their content is invented; ours cannot invent, so the direction decides how every section still looks finished. An unknown fact never removes its section: prices become a sample price list, stylists become sample profiles with stand-in portraits, hours become a sample week. Show sample content in its real shape under one clear label per block ("Sample menu: drinks and prices are placeholders", 13px or larger), fill sections with what research makes true in general (the coastline, the ridges in winter, what a fork service involves), and fold the unknown contact facts into one compact line. A section made mostly of bracketed fields ("[street address to come]", "price soon" on every row) is an unfinished page, not an honest one.

Keep alternatives as brief private reasoning only if a real ambiguity calls for them. Deliver one direction and build one preview. Missing facts do not license invented proof, prices, response times, booking systems or interactive data.

## Write the final prompt

Write original, direct prose: concrete nouns, relationships and behaviors rather than a list of mood adjectives. A dense paragraph often works; use a few short paragraphs when complexity needs them. There is no mandatory opening, quoted brand name, word range, section count, palette count, interaction count or delight. Include enough detail to make the important decisions non-optional, then remove repeated or low-value instructions. The schema retains the name `paragraph` for compatibility with existing artifact names, not to enforce one literal paragraph.

The final direction must be usable without its research notes. It carries the selected idea, decisive composition, type/image strategy, content progression, primary action, mobile behavior and limitations. Verified factual content is supplied separately in the builder bundle. Distinguish a creative choice from a claim about the business. Facts and user constraints always win over a reference.

## One bounded prompt critique, before spending on a build

Read the draft as a skeptical builder. Record specific evidence for these questions, not just ticks:

- **Specificity:** after swapping the name, could this describe a different business without meaningful changes? Identify the decisions actually grounded in this brief; a name and hex codes alone are not specificity.
- **Coherence:** do the first frame, later sections, imagery, type and behavior express one direction, rather than a collection of fashionable components?
- **Primary action:** quote the part that gives the prominent control its appearance and relationship to the surrounding content. Record the two applicable library candidates and the useful visible detail the chosen one supplies. For a quiet semantic link, explain its role in the line or reading order. Reject a recolored primitive whose styling could be pasted into any hero.
- **Section flow:** quote a decision covering at least two neighboring content sections (or the opening and the sole section on a short page). Explain the change in reading order, focal material or type scale that follows the visitor's next question. Reject a stack of repeated billboard headings, text/media splits and decorative graphics where the content serves different jobs. Preserve deliberate repetition for comparable content.
- **Reference transformation:** what did the references teach, and how was that lesson changed rather than copied?
- **Feasibility:** can the selected assets, fonts, controls and data be delivered within the actual mode and budget? Are unknowns and fallbacks explicit? Does the proposed interaction name a usable path and result, with proven components where the behavior warrants them?
- **Fact fidelity:** do all business claims trace to supplied or checked sources, with inferences separated?
- **Mobile:** is the important composition and primary decision specified for a phone, not merely stacked or shrunk?
- **Content scale:** does the page carry every `visitor_sections` entry under its plain heading, with no section about the concept or the facts, each with substance (real facts, labelled samples, or research that is true in general)? Fail a direction sized to the supplied facts, one that makes honesty or "what is not known" its idea, or one with disclosures in the hero.
- **Type:** does the paragraph name the display and text families with weight, width, size at both widths and tracking, traced to this business's signals, with a stated job for the display face? Fail a face from `scripts/overused_fonts.json` (unless the user named it) or a regular-weight serif-and-sans pair at moderate size.
- **Width:** does each section say what fills it at 1440? Fail a direction whose sections are a text column or a few cards beside empty space.
- **Depth:** name the visual relationships that organize the opening and subsequent content. Ground them in scale, contrast, type, imagery, material, light, or a library layer where it helps. A builder should be able to show the intended relationship in the render.

One critique pass may produce one targeted prompt revision. Preserve the original prompt and describe what changed. If a blocking issue remains, mark it unresolved rather than claim ready; do not run a tournament or iterate indefinitely. A new user requirement is a new decision, not a reason to conceal a failed critique. The final critique receipt is bound to the final prompt's SHA-256; editing the prompt invalidates it. A machine can verify evidence shape and freshness, not the truth of the critic's judgment. Independent sample evaluations must inspect the actual prompts and renders.

## The builder bundle

Hand a fresh builder context only:

1. the final creative direction;
2. the Business Quality Contract below, unchanged;
3. verified facts labelled as the only business facts available;
4. one build line for the real stack and delivery mode, plus selected asset/disclosure notes and necessary unknowns/fallbacks;
5. for preview/client builds, the exact short implementation appendix from `component-sourcing.md`: the surfaces with their chosen library items or native reasons, source and licence paths, dependency/theme wiring, compile command and output directory. The default build line reads: "Build in `site/` (the scaffolded component starter) with the installed library components, set the tokens in `src/index.css`, and run `npm run build`; the deliverable is `site/dist/index.html`, one self-contained file (clause 9)." The fixed contract stays unchanged.

Keep raw searches, reference text, discarded concepts and critique deliberation outside this bundle. Save the exact bundle to `.webdesign-start/bundle.md` and record whether a fresh context actually received it. If the environment cannot isolate the builder, use the same bundle but report `self`; do not claim fresh-context equivalence. Respect the receiving tool's size limit by removing repetition, never silently truncating the contract or necessary facts.

For multi-page work, keep one shared direction and concise page-specific instructions. Specify the first journey to implement and inspect in the same build (`review.md`). Client approval checkpoints remain.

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
   for no font files. Check document.fonts: every declared face reports loaded. Set them exactly as
   the direction says; never swap in a default face.
4. No sideways scroll from 360px up (check 360, 390, 768, 1440). Never hide overflow on html or body.
5. Legible. Body text at least 16px, nothing under 12px on a phone, WCAG AA contrast.
6. Honest art. A stand-in photo or illustration that could be taken for this business's work, room or
   people carries a short caption on or under it at 13px or larger; credits go in the footer.
   Decorative patterns, textures and backgrounds need no label. Only images whose licence allows this
   use; no photos or logos taken from other businesses.
7. Usable. Semantic HTML, working links (tel: and map links only for supplied facts), labelled
   controls with tap targets of 44px or more, visible :focus-visible, keyboard access, alt text.
8. Smooth motion. requestAnimationFrame with transform and opacity; prefers-reduced-motion gives a
   calmer version; nothing essential waits for animation or scroll.
9. Self-contained. One index.html with inline CSS and JS and no external request that can fail, unless
   the project says otherwise. No console errors; storage access inside try/catch.
10. Showcase grade. Premium finish: a deliberate palette and spacing, polished micro-interactions, a
    finished first frame before any interaction, and coherent details throughout. Every section uses
    the width at 1440: no narrow column or sparse cards beside empty space. Composition,
    imagery and typography serve this business and its visitors. Repeat useful patterns where they
    aid understanding; do not substitute a generic section template or decorative effects for the idea.
    Copy written the way the owner talks (no lorem ipsum, no em dashes, no stock AI phrases), about
    the business, never about what the page knows or leaves out; every control does what it says.
```

The build mode (`build-standards.md`) may add constraints. Full client sites add the approval checkpoints, component plan and polish pass described in `SKILL.md`.

## Prompt-only delivery

When the user wants a prompt to take elsewhere, the **current author stops after prompt preparation**: no implementation, screenshots or claimed render verification. This is an execution boundary for the author, not an instruction to put in the eventual builder's prompt. Keep process notes (including “do not build now,” updater limitations and research receipts) outside the copyable bundle.

Deliver one build-ready bundle containing the creative direction (or site and page directions), contract, verified facts and necessary asset/fallback notes, and one build line addressed to the **eventual builder**. Include this conditional review line: "When implementing this prompt, before completing the build, render at 1440×900 and 390×844 and check every contract item against the page. Fix named defects; after two attempts at one defect, report it as unresolved. If rendering is unavailable, report that verification as unverified; do not claim it passed."

Put the bundle in one fenced block so it copies cleanly, and save the same block to `.webdesign-start/prompt.md` for the run record. After saving delivery, run `run_check.py check` (no `--through contract`: prompt-only has no contract step). Outside that block, state that only a prompt was produced and no site was built or rendered. Report the actual final status: checker `clean` can describe an honestly recorded `unverified` run, not build permission or a verified render. A future builder must still respect the user's authorization and applicable prebuild/approval gates; delivery of a prompt is not permission for this author to start a build.
