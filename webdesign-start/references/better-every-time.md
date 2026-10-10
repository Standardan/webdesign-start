# Better every time: the portfolio ledger, the side-by-side and the retro

**Load at:** Phase 2 (read the ledger before concepts), Phase 7 (the final step), and whenever a site is finished.

A skill that produces fine sites produces similar sites. The way out is a memory and a bar. Every site this skill builds is recorded; every new concept is checked against what was built recently; every new site is checked for business fit and avoidable sameness; and every site ends by writing one improvement back into the skill. The next site should look better than the last one. This is not optional polish. It is the last step of Phase 7 and part of the report.

## 1. The portfolio ledger

A plain text file listing every site built with this skill, newest last. Keep it where the next build will find it:

1. `.webdesign-start/ledger.md` in the project, if the project keeps its sites in one workspace (a multi-site repo: put it at the workspace root);
2. otherwise a user-level file: `~/.webdesign-start/ledger.md` (create the folder if needed). Say which you used in the report.

Never put client or customer data in the ledger if the ledger lives in a public repository. Use the project's own private workspace. The ledger records *design* facts, not business facts.

**Entry format** (one block per site, appended at the end of Phase 7):

```markdown
## 2026-10-12 · Fictional example: Orchard Row Pies
- **Format / artefact:** product showcase · a pie counter
- **Hero type:** product you can touch (`hero.md`) · first thing the eye lands on: the lattice pie, 70% of frame
- **Primary action:** pre-order tomorrow's pies by 6 pm (`primary-action.md`)
- **Signature devices:** pie selector that swaps photo, price and description; torn-paper section edges
- **Interaction that changes content:** selection → photo, price, description
- **Palette family:** warm neutral, one cherry accent (ground #f4ead8, accent #b5301f)
- **Type pairing:** a high-contrast serif display with a plain grotesque text face
- **Photography:** client photos, cut-outs with contact shadows, one consistent warm grade
- **Beat in side-by-side:** first frame vs Fern Street Barbers; signature moment vs Corner Hardware
- **Retro:** added §9 recipe "selection swaps the photograph" to techniques.md (v2.6.0)
```

Use short, consistent values so entries compare. If the file does not exist, create it with a one-line header.

**Ledger hygiene when more than one agent or session builds in the same workspace.** Read the file before you write; add your block at the end and never replace the file or paste a fresh draft over it; do not run `git checkout -- .webdesign-start/ledger.md` or any other restore on a shared ledger (it throws away other sessions' uncommitted entries). If you must reconcile two versions, merge their blocks, keep every block, and say so in the report. One block per site and one per rebuild; a rebuilt site gets a new block, the old one stays as history.

## 2. No repeats across the last N sites

Before Phase 2 concepts (read the ledger) and again at the creative-direction gate (check):

- **Hero type:** must not equal any of the last **4** sites' hero types. (At 25 entries or fewer, 4 is the floor; with a bigger portfolio use 6.)
- **Signature device:** none of a new site's named devices (a paper ticket, a map as decoration, a swinging tag, a receipt, a stamp, a spec-sheet label, a wavy divider, a dark slab top and bottom) may appear in more than **2 of the last 10** sites, counting this one.
- **Palette family** and **type pairing:** must differ from the last 3 sites.
- **Primary action framing:** a phone-first first frame twice in a row is a repeat.

In single-direction business mode these are warning signals, not automatic vetoes: keep a repeated choice when it genuinely best serves the business and note why. Do not build alternatives for novelty alone. In requested exploration, if the ledger says a choice is a repeat, consider another before writing the paragraph. The first concept to be rejected for this reason is a good sign, not a loss.

If no ledger exists yet, create it from the sites already built in the workspace (look at their briefs or code and fill what is known) before concepts.

## 3. Lightweight portfolio check (default)

For single-direction business mode, use existing screenshots or ledger notes to identify a repeated composition, medium or device that does not serve this business. Record one useful observation. Do not build alternatives, regenerate benchmark renders, spawn blind rankers, require a win or restart a direction because of a subjective comparison. The same preview proceeds through one focused desktop/mobile/full-scroll review; fix actual defects and rerun the affected checks. Facts, rights, mobile readability, accessibility and functional failures cannot be excused by a budget or a pleasing screenshot.

A liked reference establishes craft, not a style mandate. Authentic photos, disclosed stock, cartoons and mixed media can all fit. For explicitly requested comparative research only, agree a bounded comparison set and review it once. Name concrete strengths and defects rather than enforcing an endless “must beat the best” tournament. No change to owner approval, publishing or other external-action permissions.

## 4. The retro (one concrete improvement, written back)

At the end of every site, before the report, write down what made this build harder than it should have been, or what you did that worked and the next build should do every time. Then **write at least one concrete improvement into the skill**:

- a technique or recipe in `techniques.md`,
- a rule or check in a reference file,
- a new audit code or threshold in a script,
- a worked example, or a failure added to `review.md`'s list,
- a correction to a doc that cost time.

Do this through the skill's own repository (`AGENTS.md`: edit the repo, add a `CHANGELOG.md` line, bump the patch or minor version when releasing), never by editing an installed copy that self-updates. If the skill repository is not available in this environment, write the proposed change in the project's backlog (`.webdesign-start/skill-backlog.md`) with the file, the wording and the reason, and say so in the report.

Rules for the retro:
- **Concrete means a change you could diff:** "add `clip-path` arch mask recipe to `techniques.md` §9" counts; "be more careful with photos" does not.
- **No client or lead data** goes into the public skill. Use fictional examples.
- **One is the minimum.** If the build exposed more, write more.
- **Record it in the ledger's Retro line** and in the report.

## 5. In the report

Add to the review report (`review.md`):

```markdown
**Portfolio:** ledger at [path]; hero type [x] (last four: …); devices [x, y] not repeated; palette family [x]; type pairing [x].
**Side-by-side:** [site A] first frame: [what wins]; [site B] signature moment: [what wins]. Loops: [n].
**Retro:** [the improvement written back, with the file and the CHANGELOG line].
```


## Medium and business-fit evidence

Add **Visual medium / asset status** (authentic photography, disclosed stock stand-ins, generated illustration, drawing, typography or a purposeful mix), **Composition / section rhythm**, and **Business-fit evidence** to each new ledger entry. These are observations, not a menu to rotate through. Before concepts compare the most recent five screenshots when available. Different concept names do not establish diversity. Record why any repeated treatment is warranted by the customer task. A single favourite establishes finish, not mandatory materials or imagery. Apply the medium-neutral business review in `review.md` to side-by-side critiques.
