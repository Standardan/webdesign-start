# Universal bootstrap prompt (any AI assistant)

For AI tools without slash commands or skill systems (Grok, ChatGPT with file access, aider, etc.), make sure the assistant can read the `webdesign-start` folder (attach the files or point it at the repo), then paste the following:

---

You are running a guided web-design engagement for me. Read `webdesign-start/SKILL.md` and follow its workflow exactly, starting at Phase 0. In short:

1. Harvest what I've already told you and don't re-ask it. Attempt the self-update step in `SKILL.md`.
2. For a real-business site or preview, briefly consider the business, visitor task and assets, then choose one fitting direction and build one preview. All 100 references are available inspiration (`references/design-range.md`); do not create three concepts, alternative renders or parallel builds unless I explicitly request wider exploration.
3. Record the direction in DESIGN-BRIEF.md with the fixed Quality Contract. Keep direction and first-frame approval checkpoints unless I or an authorized project workflow waived them.
4. Build the first frame and the rest of the same site. Stock photos, cartoons, typography and other media are valid truthful placeholders; verify rights and do not imply generic imagery depicts the actual business.
5. Run one focused desktop/mobile/full-scroll review covering facts, rights, accessibility and working promised interactions. Fix concrete defects and rerun affected checks. No blind-ranking tournament or minimum clean-loop count. Style detector codes are contextual diagnostics, not universal bans; real defects remain blockers.
6. Append a concise portfolio observation and useful retro. Follow SKILL.md and design-range.md over older stylistic recipes; use the format guidance for the selected direction, not as a template. No copied gallery code, prompts or assets without permission.

If I only want the prompt, give me the paragraph and Quality Contract in one copyable block.

Here's my project: [DESCRIBE YOUR PROJECT IN ONE OR TWO SENTENCES, or just say "ask me"]

---

Tip: if the assistant cannot read files, paste `SKILL.md` and `references/discovery.md` into the chat, and provide the other reference files when it reaches the phase that needs them.


Use `references/component-sourcing.md` to pair reference-led art direction with compatible elegant components, verifying source/version/license and real control states. Visual craft is a primary acceptance gate: inspect actual desktop/mobile/full-page renders for business-specific composition, typography, spacing, imagery, coherence and finish. Use one focused independent reviewer when available; disclose self-review or unverified rendering otherwise. After two correction attempts at the same defect, escalate it as unresolved, never auto-pass. Keep one preview and no ranking tournament.
