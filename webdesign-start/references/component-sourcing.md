# Components: build from the library, not from scratch

**Load at:** step 3 (writing the direction) for previews and client sites, and again at implementation preparation before the contract gate; or when a focused change needs a component. Prompt-only and audit-only requests copy no component source.

`../components/` holds about 2,300 components vendored from 14 MIT libraries, and nearly 2,000 of them are React: shadcn/ui, BoardUI (free), coss ui, Magic UI, Motion Primitives, Cult UI, Kokonut UI, Eldora UI, SmoothUI, Tailark, Kibo UI and UI Layouts. Someone has already done the hard and beautiful work: date pickers, dialogs, carousels, animated text, lit and moving backgrounds, marquees, charts. **Hand-building what the library already has is a defect**, not a style choice: it costs time and almost always looks worse. The paragraph still decides the look. The library supplies the parts, and the tokens make them this site's.

## Why this file is strict

In real test runs (2026-11), agents read the library and still built every surface by hand. Each excuse came from the skill, not the components:

- "No build step, no package manager": they had fixed the stack before looking.
- "Tailwind classes with no CSS shipped… render unstyled": they used HTML snippets in a page without Tailwind.
- "After restyling nothing of the block would remain": the direction was already written custom and only gaps were left.
- "Drawn hero mechanisms stay hand-made": an old line in this file.
- Honesty concerns and a small upstream bug became vetoes instead of a label or a patch.

The fixes are below. Do not reintroduce any of those escapes.

## 1. Choose components while writing the direction

Before and while writing the paragraph (step 3), open `../components/CATALOG.md` and the category files for the page's surfaces, or search with `python scripts/run_check.py components find <words>`. Build the direction out of what you find. The paragraph names each chosen item by its catalog id (for example: "the ground is `magicui/retro-grid` in fern green, the name set with `motion-primitives/text-effect`, booking through `coss/p-date-picker-1`"), so the builder uses exactly those. The checker fails a chosen item the paragraph does not name.

- **Design the primary action in context.** Compare two catalog candidates for the prominent action. When only one fits, explain the closest candidate’s specific mismatch. Read their source and keep a visible detail of the selected component that helps the visitor recognize the action or understand its result. The detail might be how an order control holds price and quantity together or how a fitting-slot control exposes the selected time. Adapt its proportions, silhouette, text and states to the layout around it. Record the candidates and tradeoff in the primary-action critique. A plain rectangular fill with a label and arrow is an unfinished default for a prominent action. Adding a radius, shadow or moving arrow alone leaves the same default. If a plain primitive is the right base, specify the custom composition that earns its prominence. A contextually appropriate inline link can stay quiet.
- **Reuse complex behavior.** Look at keyboard and focus behavior, semantics and fallbacks for booking, date pickers, forms, menus, dialogs, drawers, tabs and similar controls. Specify the component's resting appearance, meaningful states and narrow layout in the direction.
- **Choose what gives the page depth.** Use a library layer where it helps. If imagery, type or layout provides the depth, explain the visible relationship in the direction and in `components.depth_composition`, then show it in the representative journey. “Custom” or “minimal” alone explains nothing. Quote an explicit user request for a plain page in `depth_waiver` when appropriate.
- **The concept composes; it does not replace.** A hero idea (two mirrors, a counter, a map) is staged with library parts: the lit background, the text animation, the reveal, the marquee. Draw only what no item provides, and say so with a reason.
- Read the source of what you pick (`vendor/<library>/<item>/`) and look at its props: most items are configurable far beyond their demo.

## 2. Build in the site starter

`python scripts/run_check.py components scaffold --project <root>` copies `../components/starter/` to `<root>/site`. It is Vite + React + Tailwind v4, and `npm run build` writes **one self-contained `dist/index.html`** with scripts, styles, fonts and images inlined. That satisfies the contract's single-file clause, so a preview never has a reason to avoid React items. It needs `npm install` (network to the npm registry at build time only); if npm is truly unavailable, record that as the blocker.

`python scripts/run_check.py components add <id>... --project <root>` copies each item and everything it requires into `site/src/vendor/<library>/`. It rewrites their imports so they compile, merges their CSS and keyframes into `src/index.css`, adds their npm packages to `package.json`, and records source receipts with the MIT licence. It prints the import path to use. HTML items (HyperUI, Pines) land in `src/vendor/` as markup: paste it into JSX (`class` to `className`) and the starter's Tailwind compiles it. Items whose upstream never published files they import are left out of the catalog lists and refused.

Then:

1. Replace the `:root` tokens in `site/src/index.css` with the direction's palette, radius and fonts. Every library component reads them, so this one edit restyles all of them. The checker fails a build that still has the starter's tokens. Web fonts can be installed with `@fontsource/<family>` packages; they are inlined into the single file.
2. Compose the page in `site/src/App.tsx` (and section files) importing the printed paths. Pass the site's content, colours and motion settings through props and `className`; edit a vendored file only to fix a bug or wire a token.
3. `npm install`, then `npm run build`; save the build output as the compile log. In the representative render, inspect the action in its resting and focused states. Its final shape and hierarchy must read at phone width with reduced motion. A valid import proves reuse. Check the visible treatment separately.

## 3. Native only for an objective blocker

For each surface, `steps.components.surfaces` records: `surface`, `category`, `considered` (catalog ids, including at least one React item wherever the category has them), and `choice` (one of `considered`). A surface may go `native` only with a `reason_code` and a specific `reason` (which considered item fails, and why it cannot be configured or patched):

- `no-match`: no item in the catalog does this job (search more than one category before claiming it);
- `honesty`: the item's core function would assert something false about this business. Labels fix most of these; a date picker labelled "Preferred day, we confirm by message" is honest;
- `accessibility`: the item fails a real accessibility requirement that a patch cannot fix;
- `licence`: the item's licence or a dependency's forbids this use.
- `simple-semantics`: plain native HTML completely expresses the behavior. Record `semantic_kind` as `link` (actions or navigation), `reading` (data-display or feedback), or `note` (layout or marketing-sections). Explain the behavior and the candidate considered. A status link and an adjacent text reading can qualify. A dialog, picker, search widget, or control with managed keyboard or focus behavior still uses the standards above.

A bug is patched, not a reason to reject. "Simpler by hand", "its demo looks different", "nothing would remain after restyling" and "the concept is custom" are not reasons. `mode` is `library` when any surface chose an item.

## 4. Hand off and prove use

Write the prose of `.webdesign-start/components.md` (dependency versions, token wiring, build command and output, limitations) and run `python scripts/run_check.py components appendix --project <root>`. It writes the single `implementation` JSON block and the file's sha256. Rerun it after any edit. Paste the file unchanged into the builder bundle. The builder works in `site/` and starts from the scaffold, never from a blank file.

In `steps.build`:

- `files` lists `site/dist/index.html`, which must load no separate script or stylesheet.
- `used_components` lists `{id, path, sha256}` per chosen item, where `path` is the site's own source file that imports the item's printed path. A library copy or upstream snapshot does not count.
- `compile` is `{status: "pass", command, output_path}`, with the saved build log.

Then inspect the render at both sizes: a receipt or a compile is not visual QA.

An item not in the library may come from a vendored library's official registry or repository (for BoardUI: its MCP `npx -y boardui@latest mcp` or `https://www.boardui.com/r/{name}.json`). Save the exact returned source, record an immutable revision and its licence, and never use paid (Pro) source without the user's licence. Never transcribe source from a screenshot, a search snippet or memory.

Brand-logo components (`tailark/core-*` and similar) are dependencies of logo-cloud blocks. Never show a company's mark unless the business really works with that company.

## Truthful, accessible behavior

Inspect default, hover, keyboard focus, pressed or selected, disabled, loading, success, error and empty states. Keep labels, focus management and usable touch targets. Prevent duplicate submissions without trapping recovery. A progress percentage reflects measured progress; unknown duration is indeterminate. Spinners and skeletons correspond to real work, not fake delays. A booking or form widget with no backend says so plainly next to its action; it never pretends a request was sent. Preserve reduced motion (most motion items honour `prefers-reduced-motion`; check) and keep essential content and actions working when decoration fails. Respect loading budgets and test phone performance before stacking heavy effects.

## What the checker proves and does not

`run_check.py` proves these things:

- every surface considered real catalog items, React ones included;
- native choices name an objective blocker, each with its own reason;
- the record names a depth item, a compositional mechanism, or the user's plain-page request;
- the paragraph names every chosen item;
- library sources are byte-identical to the vendored files and came with MIT licence text;
- the appendix reached the bundle unchanged;
- the site's own files import each chosen item;
- the tokens were changed;
- the build compiled to one self-contained file.

It cannot prove the choices were the best ones or that the page is beautiful. The render and the review decide that. New preview/client records use `component_handoff_version: 2`.

## Maintaining the library

The maintainer script in the source repository's `tools/` folder (`vendor_components fetch`) refreshes `vendor/` from the libraries in `../components/sources.json` (licences verified as MIT, commit and digests recorded). `index` rebuilds the catalog offline from `../components/categories.json`, our ordered rules plus overrides. It also installs every React item into a scratch starter and flags any item with imports nothing resolves. Fix a misplaced item with an override, never by editing generated files.
