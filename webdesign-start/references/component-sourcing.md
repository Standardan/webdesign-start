# Components: real BoardUI source, not lookalikes

**Load at:** preview/client implementation preparation, before the contract gate; or when a focused change needs a component. Prompt-only and audit-only requests do not install software or copy component source. This replaces the former multi-library component shortlist. The gallery remains the art-direction reference, not component code.

## Connect through the official workflow

Verified against official documentation on **2026-11-01**. Follow the current [agent skill](https://www.boardui.com/skill), [MCP guide](https://www.boardui.com/mcp), [installation guide](https://www.boardui.com/installation) and [agent entry point](https://www.boardui.com/llms.txt), not a third-party clone.

- **Knowledge:** install BoardUI's official skill with `npx boardui@latest skill` in an authorized project, or the MCP `install_skill` tool. The official skill covers discovery, tokens and composition; it does not itself fetch components. For Codex, select the documented client/path option deliberately: a global installation is not permission to modify the user's home directory.
- **Execution:** the preferred official server is local stdio, `npx -y boardui@latest mcp`. Register it using the current client's setup instructions. Reopen the agent session after installation; a connected label is not evidence that its tools bound. Confirm tools actually exist before planning around them. Do not change MCP settings or permission policies without authority.
- Use `get_started`, `list_components`, `get_component`, `get_usage_examples` and `get_theme` to inspect the selected free items. Initialize the destination with `init_boardui`, then use `install_components`; pass the same exact destination `projectDir` throughout. Preserve existing project instructions when installing BoardUI rules.
- **Constrained agents:** the official agent entry point also documents read-only HTTP MCP and plain registry HTTP: `https://www.boardui.com/r/registry.json` and `https://www.boardui.com/r/{name}.json`. A broker may expose these through a narrowly scoped byte-preserving fetch/import tool. Preserve returned source exactly before adapting it; do not transcribe source from a search snippet, rendered HTML or screenshot. Resolve `registryDependencies` and declared npm dependencies, not only the top-level file.
- If neither official route is available, record the blocker. An authorized native implementation is valid, but is not BoardUI. Never invent a component API, silently reproduce a premium component, or claim an installation happened because documentation was read.

BoardUI's [free source repository](https://github.com/BoardUI/boardui) is MIT-licensed; keep its copyright/license with copied code and inspect dependency notices. Record the selected commit or registry content digest. Free and Pro entries share a catalog: availability in a list or a public example is not access to Pro source. Do not buy, activate, accept credentials for, or bypass Pro access as part of ordinary setup.

## Select, import, compose

1. Start with the visitor task and chosen direction. Select only needed BoardUI controls/blocks; native semantic markup remains appropriate for content. There is no component count or mandatory dashboard aesthetic. Existing unrelated dependencies need not be removed.
2. Detect the actual stack and output host. BoardUI source expects React 19 and Tailwind v4; initialize theme, typography, global styles and utilities as documented, wire imports/aliases and include source in Tailwind scanning. Do not paste TSX into a static HTML script or pretend a React component is dependency-free.
3. Use the authorized project build path. Multi-file source and compiled static output are allowed for previews; one preview does not mean one source file. Keep source and the dependency lock separate from published output, and preserve required license notices in the delivered distribution. Never publish development manifests, node_modules or credentials. A package script, fetched config, plugin or network request is not trusted merely because it appears in generated code. Managed agents use their supported build tool, not an arbitrary-shell escape.
4. Read the real usage example before composing. Import the retrieved component, adapt tokens/type/spacing to the direction, and preserve semantics, focus management, keyboard controls, reduced motion and loading/error states. Keep unmodified upstream snapshots separate from adapted files.
5. Build once, then inspect actual output at desktop and phone sizes. Check compiled CSS, working imports and assets, CSP/URL behavior, hydration/console errors and controls. A source receipt or successful compile is not visual QA. Recheck named defects within the existing two-attempt rule; no redesign tournament.

## Preserve truthful, accessible behavior

Inspect default, hover, keyboard focus, pressed/selected, disabled, loading, success, error and empty states. Keep labels, focus management and usable touch targets. Prevent duplicate submissions without trapping recovery. A progress percentage must reflect measured progress; unknown duration is indeterminate. Spinners and skeletons correspond to actual work, not fake delays, and need meaningful status and error/retry paths. Preserve reduced-motion behavior and essential content/actions when decoration fails. Avoid mouse-only focus/touch behavior and unnecessary hidden/offscreen animation. Respect loading/interaction budgets and test mobile performance before adding heavy effects.

Review the whole composition, not the number of imported components. Preserve the existing objective-only preview check and client-site craft review; source integration does not authorize extra variants, a dashboard aesthetic or a ranking tournament.

## Evidence that survives the fresh-builder handoff

For preview/client routes, complete the `components` step before `contract`:

- `mode`: `boardui` or `native`; `stack`: the real stack and delivery mode.
- `path`: `.webdesign-start/components.md`; `sha256`: the file's SHA-256.
- Native mode: a concrete `reason` (for example, an existing static host and no UI behavior needing React). If BoardUI was explicitly required and is blocked, report the blocker instead of declaring a native substitution complete.
- BoardUI mode: `sources` entries with `name`, `source_url`, `revision`, `source_path`, `source_sha256`, `license_path`, and `usage_path`. Save complete retrieved source and usage examples locally. A revision is an immutable upstream commit or registry digest, never merely `latest`.

The appendix contains exactly one fenced `implementation` JSON block. Its object must match the component receipt: `{mode, stack, reason}` for native, or `{mode, stack, sources}` for BoardUI, with each full source descriptor listed above. `run_check.implementation_payload(entry)` produces this object from the receipt; serialize it with JSON rather than hand-transcribing paths. The checker rejects a native appendix paired with BoardUI receipts or missing/changed source descriptors.

After that compact machine-readable block, describe dependency versions, theme/alias wiring, the destination/build command and compiled output directory, plus relevant limitations. It must be copied unchanged into the builder bundle. Give the builder access to those files or the supported source tools; conversation inheritance does not transfer files. Do not load entire catalogs or unrelated design references into the builder.

For BoardUI builds, `build.used_components` contains `{name, path, sha256}` for each selected source, pointing to its separate adapted file. `build.compile` contains `{status: "pass", command, output_path}` for the actual compile command and saved output log. Keep the imported sources and logs available for review. These checks establish receipt shape, hashes and handoff completeness; they cannot authenticate upstream origin, prove imports are used, prove a command executed, establish source safety or assess the render. Verify those claims from actual tool results and rendered behavior.

New preview/client records require `component_handoff_version: 1`. The fixed Business Quality Contract and `prompt_contract_version: 2` are unchanged. Older pinned consumers must explicitly adopt and test this added receipt gate; do not silently migrate existing run evidence or update production pins.
