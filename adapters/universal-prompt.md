# Universal bootstrap prompt (any AI assistant)

For AI tools without slash commands or skill systems (Grok, ChatGPT with file access, aider, etc.), make sure the assistant can read the `webdesign-start` folder (attach the files or point it at the repo), then paste the following:

---

You are building a website for me. Read `webdesign-start/SKILL.md` and follow its default flow. In short:

0. Open the run record first: `python webdesign-start/scripts/run_check.py init <route> --project .`. Every step leaves a receipt in `.webdesign-start/run.json`; `run_check.py check --through contract` must be clean before you build, and you finish only when `run_check.py check` is clean or you report the run as unverified.
1. Read what I supplied, then ask up to five short questions if the answers would change the design. Use zero when the brief already settles it. Read back what the prompt should accomplish. Keep verified facts sourced and assumptions explicit. Attempt the self-update step in `SKILL.md`.
2. Pick two or three pages from `references/gallery.md` and read their full prompts (a local mirror first, then the raw links, then the summaries). Treat them as the model for density and voice; never copy their wording.
3. Research the audience, primary decision, differentiation and usable assets; transform the selected reference principles into one original direction; complete the bounded prompt critique, then append the fixed Business Quality Contract from `references/creative-direction.md`.
4. Build the opening, first substantial section and result of the main action in the deliverable. Walk the journey at desktop and phone size, record the visible main action and section handoff, run `run_check.py check --through first_frame`, then finish the same build.
5. Do one objective check at 1440x900 and 390x844 (facts, rights, assets load, no overflow, links and controls, contrast and keyboard). Inspect the finished action and section flow, then compare once with the gallery pages you studied (finished at load, crafted detail, type, below the fold, depth, content). Fix only named defects and gaps, at most two attempts each; no alternatives or redesign rounds.
6. For a full client site, keep paragraph approval and pause for my reaction to the rendered journey unless I waive the feedback pause.

If I only want the prompt, give me the paragraph and Business Quality Contract in one copyable block.

Here's my project: [DESCRIBE YOUR PROJECT IN ONE OR TWO SENTENCES, or just say "ask me"]

---

Tip: if the assistant cannot read files, paste `SKILL.md` and `references/gallery.md` and `references/creative-direction.md` into the chat, and provide the other reference files when it reaches the phase that needs them.


Read `references/component-sourcing.md` before preview/client building: list the page's surfaces, look each one up in the vendored component library (`components/CATALOG.md`), and copy chosen items with `scripts/run_check.py components add` rather than writing lookalikes. Include the checked implementation appendix in the bundle. Compile multi-file projects through the authorized build path; one preview is not a single-HTML restriction. Prompt-only/audit requests install nothing. For full client sites, visual craft is a primary acceptance gate: inspect actual desktop/mobile/full-page renders for business-specific composition, typography, spacing, imagery, coherence and finish. Use one focused independent reviewer when available; disclose self-review or unverified rendering otherwise. After two correction attempts at the same defect, escalate it as unresolved, never auto-pass. Keep one preview and no ranking tournament.
