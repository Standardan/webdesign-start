# Better every time: the portfolio ledger, the side-by-side and the retro

**Load at:** full client sites and the owner's own sites only: Phase 2 (read the ledger before concepts) and Phase 7 (the final step). **Preview mode never loads this file**: no ledger, no resemblance check, no side-by-side. A preview avoids sameness by deriving palette and type from the business's own signals while building (`craft.md` §8–9).

A skill that produces fine sites can produce similar sites. For client sites the answer is a memory: every site is recorded, new concepts are checked against recent work for business fit, and reusable lessons are kept when learned, without mandatory skill edits or releases.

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

## 2. Check resemblance (client sites)

Read recent relevant ledger entries only. Briefly check composition, palette roles, type treatment, image medium and recurring devices, judging combinations: a new illustration on the same cream ground, accent phrase and split hero may leave the design effectively unchanged. No ingredient is banned and no novelty is required. Keep a familiar choice when this business and visitor benefit, and state the benefit.

## 3. Recent-work check inside the existing review (client sites)

Pass two or three already available recent screenshots (first frames, plus relevant lower-page or mobile views) into the one final review; use ledger notes if none exist. Do not regenerate comparators or run ranking agents. Name the strongest repeated combination and ask whether it helps this visitor judge the offer or act, or is just our familiar styling with a different noun. Check headline accents below the fold, type, image framing, section sequence and controls as well as palette. Record a short finding with screenshot references. A liked reference sets a quality bar (clarity, finish, useful interaction), not a house template; correct a concrete generic choice in the same build, with no comparison win, alternate build or random redesign required.

## 4. The retro (only a useful lesson)

Record a concise reusable lesson if the build exposed one. Do not invent a lesson or force a skill edit/release after every preview. A specific proposed recipe, check or correction may go into the project backlog. Editing or publishing the skill requires applicable authorization and its repository's validation/release process, never an installed-copy workaround. Keep private client/lead data out of public examples. State “no new reusable lesson” when appropriate.

## 5. In the report

Add to the client-site review report (`review.md`):

```markdown
**Portfolio:** ledger at [path]; hero type [x] (last four: …); devices [x, y]; palette family [x]; type pairing [x].
**Recent-work check:** [site]: [what repeats and why it serves this visitor, or what was corrected].
**Retro:** [useful lesson/proposal if any; authorized change if actually made].
```

Add **Visual medium / asset status** and **Composition / section rhythm** to each ledger entry. These are observations, not a menu to rotate through; a single favourite establishes finish, not mandatory materials or imagery.
