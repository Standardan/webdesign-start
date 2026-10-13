# Better every time: the portfolio ledger, the side-by-side and the retro

**Load at:** Phase 2 (read the ledger before concepts), Phase 7 (the final step), and whenever a site is finished.

A skill that produces fine sites produces similar sites. The way out is a memory and a bar. Every site this skill builds is recorded; every new concept is checked against what was built recently; every new site is checked for business fit and avoidable sameness; and reusable lessons are recorded when learned, without mandatory skill edits or releases. Each site should meet the craft bar on its own business terms. This is not optional polish. It is the last step of Phase 7 and part of the report.

## 1. The portfolio ledger

A plain text file listing every site built with this skill, newest last. Keep it where the next build will find it:

1. `.webdesign-start/ledger.md` in the project, if the project keeps its sites in one workspace (a multi-site repo: put it at the workspace root);
2. otherwise a user-level file: `~/.webdesign-start/ledger.md` (create the folder if needed). Say which you used in the report.

Never put client or customer data in the ledger if the ledger lives in a public repository. Use the project's own private workspace. The ledger records *design* facts, not business facts.

**Entry format** (one block per site, appended at the end of Phase 7):

```markdown
## [date] · [project identifier safe for this ledger]
- **Visitor/task:** [what this visitor needs to judge or do]
- **Direction and reason:** [composition, image medium and type character tied to that task]
- **Hero/action:** [reading order and useful next action]
- **Imagery:** [actual/stand-in status, sourcing and crop approach]
- **Palette/type:** [roles, chosen values/faces and treatment; no default pairing]
- **Components/devices:** [only those actually used and what they help visitors do]
- **Recent-work observation:** [existing evidence, specific overlap and business-fit reason or correction]
- **Review/lesson:** [revision and evidence; concise reusable lesson if learned]
```

Use short, consistent values so entries compare. Read only recent relevant entries. If the file does not exist, create it with a one-line header and seed only design metadata already available; do not reopen or render an entire prior portfolio. Missing history is not a build blocker.

**Ledger hygiene when more than one agent or session builds in the same workspace.** Read the file before you write; add your block at the end and never replace the file or paste a fresh draft over it; do not run `git checkout -- .webdesign-start/ledger.md` or any other restore on a shared ledger (it throws away other sessions' uncommitted entries). If you must reconcile two versions, merge their blocks, keep every block, and say so in the report. One block per site and one per rebuild; a rebuilt site gets a new block, the old one stays as history.

## 2. Check resemblance before building

Read recent relevant ledger entries; do not reopen the whole portfolio. Briefly check composition, palette roles, type treatment, image medium and recurring devices. Judge combinations: changing an illustration while retaining the same cream ground, accent phrase and split hero may leave the overall design effectively unchanged.

There is no required number of distinct fonts, colors or layouts and no ban on a recently used ingredient. Keep a familiar choice when the business and visitor benefit; state that concrete benefit. Avoid arbitrary novelty, color rotation and hidden alternative builds. A new name for the concept is not evidence of a new composition.

## 3. Recent-work check inside the existing review

When available, pass two or three already available recent screenshots with their business/revision labels into the one final review. Use fewer if that is all that exists. Include first frames and relevant lower-page/mobile views already on hand; do not regenerate comparators or run ranking agents. If no images exist, use ledger notes and disclose that the visual comparison is unavailable; missing portfolio history is not a build blocker.

Name the strongest repeated combination and ask: does it help this visitor judge the offer or act, or is it our familiar styling with a different noun? Check headline accents below the fold, type treatment, image framing, section sequence and controls as well as palette. Record a short finding with the actual screenshot references. “Deliberate,” “premium” and “different business” alone do not justify resemblance.

A liked reference sets a quality benchmark: clarity, finish, coherent imagery and useful interaction. Its colors, fonts, materials and layout are not a house template. Correct a concrete generic or weak choice in the same preview when needed; do not require a comparison win, alternate preview or random redesign. Preserve the two-attempt escalation limit and all hard checks in `review.md`.

## 4. The retro (only a useful lesson)

Record a concise reusable lesson if the build exposed one. Do not invent a lesson or force a skill edit/release after every preview. A specific proposed recipe, check or correction may go into the project backlog. Editing or publishing the skill requires applicable authorization and its repository's validation/release process, never an installed-copy workaround. Keep private client/lead data out of public examples. State “no new reusable lesson” when appropriate.

## 5. In the report

Add to the review report (`review.md`):

```markdown
**Portfolio:** ledger at [path]; hero type [x] (last four: …); devices [x, y] not repeated; palette family [x]; type pairing [x].
**Side-by-side:** [site A] first frame: [what wins]; [site B] signature moment: [what wins]. Loops: [n].
**Retro:** [useful lesson/proposal if any; authorized change if actually made].
```


## Medium and business-fit evidence

Add **Visual medium / asset status** (authentic photography, disclosed stock stand-ins, generated illustration, drawing, typography or a purposeful mix), **Composition / section rhythm**, and **Business-fit evidence** to each new ledger entry. These are observations, not a menu to rotate through. Before concepts compare the most recent five screenshots when available. Different concept names do not establish diversity. Record why any repeated treatment is warranted by the customer task. A single favourite establishes finish, not mandatory materials or imagery. Apply the medium-neutral business review in `review.md` to side-by-side critiques.
