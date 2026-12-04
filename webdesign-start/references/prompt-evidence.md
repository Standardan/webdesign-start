# Prompt preparation receipts

**Load when** recording discovery, research, synthesis and critique for a preview, client or prompt-only run. See `review.md` for build evidence.

New design records keep schema 1 and `prompt_contract_version: 2` and use `design_evidence_version: 2`. Version 1 retains its discovery and journey requirements. Records with no design evidence marker retain their previous step requirements. Use the original pinned checker for records with older contract bytes or other protocol differences. Preserve historical evidence as written. Small changes and audits retain their own route requirements.

## Discovery

Set `steps.discovery.note` to the brief readback, including why no exchange was needed when applicable. In `steps.discovery.questions`, use an empty list or up to five `{question, answer, basis, decision}` entries, one per question actually asked. Use `basis: "user"` for the user's words or `"assumed"` for a reversible assumption the user delegated or an unattended preview can use. Include the concrete effect on the direction in `decision`. A pending decision that matters leaves discovery pending.

## Research

Set the step's `path` to `.webdesign-start/research.json`. The JSON object has:

- `request`: exact snapshot of the nonempty top-level `run.json` `request` (the user’s actual request); fill it when initializing.
- `discovery`: exact `{note, questions}` snapshot from `steps.discovery`. Refresh the brief and dependent hashes if a new answer changes the direction.
- `primary_action`: exact snapshot of `steps.primary_action.value`.
- `facts`: exact snapshot of the run record's top-level sourced facts.
- `audience`, `primary_decision`, `differentiation`, `asset_strategy`: each an object with `statement`, `basis` (`verified`, `inferred` or `unknown`) and `evidence` (concrete source or reasoning). An inference must not be sold as a verified claim. An unknown needs a handling strategy, not a guessed fact.
- `unknowns`: a list of `{ "question": "...", "handling": "..." }` covering every run-record unknown. Empty is valid only if there are none.
- `industry_sites`: at least three real sites of this kind of business you opened, each `{ "url": "https://...", "sections": ["Services", "Our team", ...] }` with the sections as that site names them. Distinct hosts count, not pages of one site.
- `visitor_sections`: the sections this page will carry, at least three, each `{ "heading": "Prices", "content": "what goes in it", "seen_on": [urls from industry_sites], "source": "fact|sample|general" }`. `heading` is the visible heading the build must render (checked against `fill_audit.js` output). `source` says how it is filled: supplied facts, a labelled sample, or what is true of the trade in general. An unknown fact makes a `sample` section, never a dropped one.

An evidence string is not a fact checker. Keep enough source detail to inspect the conclusion; do not put “researched” or “appropriate” in place of evidence. Use sources actually read, including a supplied brief when relevant. Category-level hypotheses are allowed and labelled; private user data must not leak into public examples.

## Synthesis

Set `path` to `.webdesign-start/synthesis.json`:

- `research_sha256`: SHA-256 of the raw UTF-8 research file bytes.
- `gallery_evidence`: one exact evidence snapshot per current pick. For raw/mirror sources: `{page, source, path, sha256}` using the full raw file bytes. For summary fallback: `{page, source: "summary", reason, summary}` matching the recorded pick and exact summary used. Content or provenance changes invalidate synthesis even if the page ID is unchanged.
- `transformations`: one object for each selected gallery page, with matching `page` ID plus `principle`, `business_fit`, `adaptation`, `rejected`. Explain actual decisions, not copied prompt text.
- `direction`: `idea`, `first_frame`, `typography`, `imagery`, `sequence`, `interaction`, `mobile`, `visitor_task` and `destination`. Describe the first substantial section in `sequence`, the meaningful state or external handoff in `destination`, and why those help with the task. A static page can surface the answer in the section itself.

These keys make evidence reviewable; they are not headings or a fixed sentence order for the final prompt.

## Critique

Set `path` to `.webdesign-start/critique.json`:

- `paragraph_sha256`: raw-byte SHA-256 of the final `.webdesign-start/paragraph.md`.
- `synthesis_sha256`: raw-byte SHA-256 of the synthesis file.
- `checks`: `specificity`, `coherence`, `reference_transformation`, `asset_feasibility`, `mobile`, `factual_fidelity`, `content_scale`, `depth`, `type`, `width`. Version 2 also requires `primary_action` and `section_flow`, using the two critique questions in [creative-direction.md](creative-direction.md#one-bounded-prompt-critique-before-spending-on-a-build). Each check has `{ "result": "pass|fail|unverified", "passage": "exact passage in the final prompt", "evidence": "specific observation and reason" }`.
- `revisions`: 0 or 1. If 1, add `prior_paragraph_path` to the saved original prompt and `revision_note` explaining the targeted change. Original and final must differ. Preserve unresolved findings; do not relabel fail/unverified as pass to clear the gate.

Use one critique pass and at most one targeted revision; inspect the revised part before recording its final judgment. Any change to the final prompt or upstream evidence invalidates dependent hashes. Do not claim a new independent review if the same author performed it.

Set a step `done` only once its evidence exists. Every required prebuild step must be `done`; failed or unverified evidence, including updater/reference prerequisites, cannot authorize a build. Prompt-only evaluation may still deliver the researched direction while honestly reporting the overall run unverified. The prompt file has a 40 non-whitespace-character sanity floor and 32 KiB transport ceiling, neither a creative word quota nor proof of quality. `clean` verifies completeness, freshness and recorded outcomes, not creative excellence or actual rendered results. The prompt-quality evaluation rubric belongs to repository tests, not to an automatic beauty certificate.
