# AI and chat interfaces

Chat threads, prompt inputs and composers, AI messages, reasoning and tool-call displays, agent status.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## shadcn/ui · React + Tailwind

- **attachment** —  · cn, radix-ui → `vendor/shadcn/attachment`
- **bubble** —  · cn, radix-ui → `vendor/shadcn/bubble`
- **marker** —  · cn, radix-ui → `vendor/shadcn/marker`
- **message** —  · cn → `vendor/shadcn/message`
- **message-scroller** —  · @shadcn/react, cn → `vendor/shadcn/message-scroller`

## coss ui (successor of Origin UI) · React + Tailwind

- **chat** — Composable chat components with messages, reactions, replies, and delivery states. · @base-ui/react, lucide-react, motion → `vendor/coss/chat`
- **composer** —  · @base-ui/react → `vendor/coss/composer`
- **composer-clipboard** —  → `vendor/coss/composer-clipboard`
- **composer-document** —  → `vendor/coss/composer-document`
- **composer-editor** —  · @base-ui/react → `vendor/coss/composer-editor`
- **composer-query** —  → `vendor/coss/composer-query`
- **p-composer** (11 variants) — Composer with people, teams, and slash suggestions · lucide-react → `vendor/coss/p-composer…`
- **p-drawer-15** — Chat composer pinned above the mobile keyboard · lucide-react → `vendor/coss/p-drawer-15`

## Tailark · React + Tailwind

- **core-response-stream** — Tailark core response stream component → `vendor/tailark/core-response-stream`
- **sources** — Tailark Base UI Sources component → `vendor/tailark/sources`

## BoardUI (free) · React 19 + Tailwind 4

- **agent-chat** — A working chat app: app sidebar, streaming replies, thinking indicator, a composer pill w… · @ai-sdk/react, @remixicon/react, ai, motion → `vendor/boardui/agent-chat`
- **agent-log** — Shared streaming-log machinery: the reveal ticker, the blur-in with its soft clipping edg… · motion → `vendor/boardui/agent-log`
- **agent-runtime** — Streaming chat endpoint for agent templates: one AI_API_KEY from OpenAI, Anthropic, Googl… · @ai-sdk/anthropic, @ai-sdk/google, @ai-sdk/openai, ai, zod → `vendor/boardui/agent-runtime`
- **agent-thinking** — Agent thinking indicator for chat composers — dot wave, dot spin, stars, and infinity var… → `vendor/boardui/agent-thinking`
- **composer-loader** — Loading state that wraps a chat composer — an iridescent light band orbiting the rim with… → `vendor/boardui/composer-loader`

## Cult UI · React + Tailwind + Motion

- **agent-suggest-card-stack** — Stack of suggestion cards for AI agent responses → `vendor/cult-ui/agent-suggest-card-stack`
- **ai-blob-warp** — Circular avatar with Paper Design Warp shader; motion-safe pulse, pauses off-screen and w… · @paper-design/shaders-react, motion → `vendor/cult-ui/ai-blob-warp`
- **ai-instructions** — Manage and toggle AI instructions with a popover, search, and create-dialog · @hugeicons/core-free-icons, @hugeicons/react → `vendor/cult-ui/ai-instructions`
- **fluid-ai-workloads** — Fluid visualization for AI workload states → `vendor/cult-ui/fluid-ai-workloads`
- **prompt-composer** — Multiline prompt field with shader avatar, staggered placeholder, loading line, and send/… · @base-ui/react, @paper-design/shaders-react, lucide-react, motion → `vendor/cult-ui/prompt-composer`
- **prompt-library** — Browse, insert, and manage prompt templates with categories and custom prompts · @hugeicons/core-free-icons, @hugeicons/react → `vendor/cult-ui/prompt-library`

## Kokonut UI · React + Tailwind + Motion

- **ai-agent-lanes** —  · lucide-react, motion → `vendor/kokonut/ai-agent-lanes`
- **ai-autocomplete** —  → `vendor/kokonut/ai-autocomplete`
- **ai-branches** —  · lucide-react, motion → `vendor/kokonut/ai-branches`
- **ai-citations** —  · lucide-react, motion → `vendor/kokonut/ai-citations`
- **ai-context-meter** —  · motion → `vendor/kokonut/ai-context-meter`
- **ai-diff-review** —  · lucide-react, motion → `vendor/kokonut/ai-diff-review`
- **ai-inline-edit** —  · lucide-react, motion → `vendor/kokonut/ai-inline-edit`
- **ai-input-search** —  · lucide-react, motion → `vendor/kokonut/ai-input-search`
- **ai-loading** —  · lucide-react, motion → `vendor/kokonut/ai-loading`
- **ai-memory** —  · lucide-react, motion → `vendor/kokonut/ai-memory`
- **ai-message-queue** —  · lucide-react, motion → `vendor/kokonut/ai-message-queue`
- **ai-model-selector** —  · lucide-react, motion → `vendor/kokonut/ai-model-selector`
- **ai-prompt** —  · lucide-react, motion → `vendor/kokonut/ai-prompt`
- **ai-redact** —  · lucide-react, motion → `vendor/kokonut/ai-redact`
- **ai-text-loading** —  · motion → `vendor/kokonut/ai-text-loading`
- **ai-token-alternatives** —  · lucide-react, motion → `vendor/kokonut/ai-token-alternatives`
- **ai-tool-approval** —  · lucide-react, motion → `vendor/kokonut/ai-tool-approval`
- **ai-voice** —  · lucide-react, motion → `vendor/kokonut/ai-voice`

## SmoothUI · React + Tailwind + Motion

- **agent-avatar** — Canvas-based generative pixel avatar for AI agents, unique per seed. → `vendor/smoothui/agent-avatar`
- **ai-approval** — Human-in-the-loop approval card where the chosen option expands to fill the card while th… · lucide-react, motion → `vendor/smoothui/ai-approval`
- **ai-artifact** — Generated-artifact frame whose preview and code panes swap along a shared axis rather tha… · lucide-react, motion → `vendor/smoothui/ai-artifact`
- **ai-branch** — An interactive AI branch component for displaying conversation flows. · lucide-react, motion → `vendor/smoothui/ai-branch`
- **ai-citation** — Inline citation pill that opens an origin-aware source card, anchored to the pill it came… · lucide-react, motion → `vendor/smoothui/ai-citation`
- **ai-context-meter** — Context window meter whose ring fills and shifts hue at the warning threshold, never chan… · lucide-react, motion → `vendor/smoothui/ai-context-meter`
- **ai-conversation** — Thread scroll container that follows the bottom only while the reader is already there, o… · lucide-react, motion → `vendor/smoothui/ai-conversation`
- **ai-core** — Shared AI state contract, per-state motion presets and microphone amplitude hooks for Smo… · motion → `vendor/smoothui/ai-core`
- **ai-diff** — Proposed code or data edit where added lines wipe in from the left and rejected lines col… · lucide-react, motion → `vendor/smoothui/ai-diff`
- **ai-input** — Deprecated alias for morph-surface. Kept for one release so existing installs keep resolv… → `vendor/smoothui/ai-input`
- **ai-loader** — Family of AI waiting indicators — dots, sweep bar and pixel grid — sharing one cycle leng… · motion → `vendor/smoothui/ai-loader`
- **ai-message** — Chat message bubble whose action row slides out of the bubble's own edge, revealed on hov… · lucide-react, motion → `vendor/smoothui/ai-message`
- **ai-orb-face** — Cartoon character orb whose expression carries the AI state — cursor-following gaze, natu… · motion → `vendor/smoothui/ai-orb-face`
- **ai-prompt-input** — AI prompt composer with autogrowing textarea, attachment chips and a send-to-stop path mo… · lucide-react, motion → `vendor/smoothui/ai-prompt-input`
- **ai-reasoning** — Collapsible AI reasoning trace that shimmers only while the model works, reports how long… · lucide-react, motion → `vendor/smoothui/ai-reasoning`
- **ai-response** — Streaming assistant text where words animate in as they arrive, with a caret that rides t… · motion → `vendor/smoothui/ai-response`
- **ai-sources** — Favicon stack that fans out on hover and expands into a source list, with each favicon mo… · lucide-react, motion → `vendor/smoothui/ai-sources`
- **ai-suggestions** — Prompt suggestion chips that radiate in from the centre of the row rather than sweeping l… · lucide-react, motion → `vendor/smoothui/ai-suggestions`
- **ai-task-list** — Live agent plan with nested steps, a drawn checkmark on completion and a travelling under… · lucide-react, motion → `vendor/smoothui/ai-task-list`
- **ai-tool-call** — Collapsible tool invocation whose status badge is one ring that evolves — breathing, spin… · lucide-react, motion → `vendor/smoothui/ai-tool-call`
- **chat-template** — Full ChatGPT-style chat surface — sidebar, transcript and composer — wired to a simulated… · lucide-react, motion → `vendor/smoothui/chat-template`
- **orb** — An Orb component for SmoothUI. · motion → `vendor/smoothui/orb`
- **siri-orb** — A beautiful animated orb component inspired by Siri's visual design. · motion → `vendor/smoothui/siri-orb`

## UI Layouts · React + Tailwind + Motion

- **chat-form-dropzone** —  · lucide-react → `vendor/ui-layouts/chat-form-dropzone`
- **chat-interface-testimonial** —  · motion → `vendor/ui-layouts/chat-interface-testimonial`
- **hero-ai-infrastructure** —  · motion → `vendor/ui-layouts/hero-ai-infrastructure`
- **hero-ai-value-proposition** —  · motion → `vendor/ui-layouts/hero-ai-value-proposition`
