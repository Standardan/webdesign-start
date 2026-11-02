# Data display

Tables, data grids, lists, trees, cards, avatars, timelines, kanban, code blocks, description lists.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## HyperUI · HTML + Tailwind

- **application-details-list** (4 variants) —  → `vendor/hyperui/application-details-list…`
- **application-grids** (10 variants) —  → `vendor/hyperui/application-grids…`
- **application-tables** (5 variants) —  → `vendor/hyperui/application-tables…`
- **application-timelines** (3 variants) —  → `vendor/hyperui/application-timelines…`
- **neobrutalism-cards** (4 variants) —  → `vendor/hyperui/neobrutalism-cards…`
- **templates-support-inbox** (2 variants) —  → `vendor/hyperui/templates-support-inbox…`

## Pines · HTML + Alpine + Tailwind

- **card** —  → `vendor/pines/card`
- **table** —  → `vendor/pines/table`

## shadcn/ui · React + Tailwind

- **avatar** —  · cn, radix-ui → `vendor/shadcn/avatar`
- **card** —  · cn → `vendor/shadcn/card`
- **item** —  · cn, radix-ui → `vendor/shadcn/item`
- **table** —  · cn → `vendor/shadcn/table`

## coss ui (successor of Origin UI) · React + Tailwind

- **avatar** —  · @base-ui/react → `vendor/coss/avatar`
- **card** —  · @base-ui/react → `vendor/coss/card`
- **p-avatar** (21 variants) — Avatar with image and fallback · lucide-react → `vendor/coss/p-avatar…`
- **p-card-11** — CardFrame with header action · lucide-react → `vendor/coss/p-card-11`
- **p-preview-card-1** — Preview card with popup · lucide-react → `vendor/coss/p-preview-card-1`
- **p-table** (4 variants) — Basic table → `vendor/coss/p-table…`
- **preview-card** —  · @base-ui/react → `vendor/coss/preview-card`
- **table** —  · @base-ui/react → `vendor/coss/table`

## Tailark · React + Tailwind

- **avatar** — Tailark Base UI Avatar component · @base-ui/react → `vendor/tailark/avatar`
- **card** — Tailark Base UI Card component → `vendor/tailark/card`

## Kibo UI · React + Tailwind

- **avatar-stack** — Avatar Stack is a component that allows you to stack and overlap avatars. → `vendor/kibo/avatar-stack`
- **code-block** — Provides syntax highlighting, line numbers, and copy to clipboard functionality for code… · @radix-ui/react-use-controllable-state, @shikijs/transformers, lucide-react, react-icons, shiki → `vendor/kibo/code-block`
- **credit-card** — Credit card components for displaying and validating credit card information. · react-svg-credit-card-payment-icons → `vendor/kibo/credit-card`
- **deck** — A Tinder-like swipeable card stack component with smooth animations. · @radix-ui/react-use-controllable-state, lucide-react, motion → `vendor/kibo/deck`
- **kanban** — A kanban board is a visual tool that helps you manage and visualize your work. It is a bo… · @dnd-kit/core, @dnd-kit/sortable, @dnd-kit/utilities, tunnel-rat → `vendor/kibo/kanban`
- **list** — List views are a great way to show a list of tasks grouped by status and ranked by priori… · @dnd-kit/core, @dnd-kit/modifiers → `vendor/kibo/list`
- **sandbox** — The sandbox component allows you to preview and test components in a sandboxed environmen… · @codesandbox/sandpack-react → `vendor/kibo/sandbox`
- **snippet** — Snippet is a component that allows you to display and copy code in a tabbed interface. · lucide-react → `vendor/kibo/snippet`
- **table** — Table views are used to display data in a tabular format. They are useful for displaying… · @tanstack/react-table, jotai, lucide-react → `vendor/kibo/table`
- **tree** — A composable tree component with animated expand/collapse and customizable nodes. · lucide-react, motion → `vendor/kibo/tree`

## BoardUI (free) · React 19 + Tailwind 4

- **avatar** — Image or initials avatar in multiple sizes and tints. → `vendor/boardui/avatar`
- **data-grid** — Virtualized spreadsheet with editable cells, range selection, filters, resizable columns,… · @remixicon/react, motion, react-aria-components → `vendor/boardui/data-grid`
- **data-table** — TanStack-powered data table with sorting, selection, and pagination. · @remixicon/react, @tanstack/react-table, react-aria-components → `vendor/boardui/data-table`
- **patient-info-card** — Profile card with avatar and label/value detail rows. · @remixicon/react → `vendor/boardui/patient-info-card`
- **table** — Static table primitives matching the dashboard tables. · react-aria-components → `vendor/boardui/table`
- **tree-view** — Nested folders and structured content with expandable branches, selection, guide lines, a… · @remixicon/react, motion, react-aria-components → `vendor/boardui/tree-view`

## Magic UI · React + Tailwind + Motion

- **animated-list** — A list that animates each item in sequence with a delay. Used to showcase notifications o… · motion → `vendor/magicui/animated-list`
- **avatar-circles** — Overlapping circles of avatars. → `vendor/magicui/avatar-circles`
- **file-tree** — A component used to showcase the folder and file structure of a directory. → `vendor/magicui/file-tree`
- **glyph-matrix** — An animated grid of subtly shifting glyphs with fade effect and theme support. → `vendor/magicui/glyph-matrix`
- **magic-card** — A spotlight effect that follows your mouse cursor and highlights borders on hover. · motion, next-themes → `vendor/magicui/magic-card`
- **neon-gradient-card** — A beautiful neon card effect → `vendor/magicui/neon-gradient-card`

## Cult UI · React + Tailwind + Motion

- **border-beam-card** — border-beam around compound Card API with balanced title and description · border-beam → `vendor/cult-ui/border-beam-card`
- **code-block** — A beautiful code block component with tabs, copy functionality, and smooth animations · lucide-react, motion → `vendor/cult-ui/code-block`
- **collab-avatar** — Collaboration avatar with initials and color · motion → `vendor/cult-ui/collab-avatar`
- **cutout-card** — Image card with cutout corners, hover motion, inset labels, pins, and reveal actions · @radix-ui/react-use-controllable-state, motion → `vendor/cult-ui/cutout-card`
- **folded-card** — Card with folded corner clip-path accent → `vendor/cult-ui/folded-card`
- **halo-card** — Composable card with animated gradient rim, frosted fill, layered shadow, and Base UI but… · @base-ui/react, motion → `vendor/cult-ui/halo-card`
- **kanban-board** — Kanban board with drag-and-drop columns and cards · motion → `vendor/cult-ui/kanban-board`
- **minimal-card** — Clean and minimal card component with subtle styling and hover effects → `vendor/cult-ui/minimal-card`
- **organic-card** — Composable marketing card with optional link root, image slot, eyebrow/title/body, accent… · lucide-react → `vendor/cult-ui/organic-card`
- **organic-card-small** — Compact card with SVG silhouette, category and date, motion morph on hover, and optional… · lucide-react, motion → `vendor/cult-ui/organic-card-small`
- **shadow-card** — Composable marketing card with L-shaped extrusion, optional pixel gradient mesh, and Radi… · @radix-ui/react-slot → `vendor/cult-ui/shadow-card`
- **shift-card** — Card component with shift animation effects and hover interactions · motion → `vendor/cult-ui/shift-card`
- **sortable-list** — Drag-and-drop sortable list component with smooth animations and reordering · lucide-react, motion, react-use-measure → `vendor/cult-ui/sortable-list`
- **speech-bubble** — Speech bubble component → `vendor/cult-ui/speech-bubble`
- **texture-card** — Card component with texture background and customizable styling options → `vendor/cult-ui/texture-card`
- **vote-tally** — List of items with up-vote support, optional sorting by vote count, and controlled or unc… · @radix-ui/react-use-controllable-state → `vendor/cult-ui/vote-tally`

## Kokonut UI · React + Tailwind + Motion

- **apple-activity-card** —  · motion → `vendor/kokonut/apple-activity-card`
- **avatar-picker** —  · lucide-react, motion → `vendor/kokonut/avatar-picker`
- **card-flip** —  → `vendor/kokonut/card-flip`
- **card-stack** —  · lucide-react, motion → `vendor/kokonut/card-stack`
- **liquid-glass-card** —  · class-variance-authority, lucide-react → `vendor/kokonut/liquid-glass-card`
- **stack-panel** —  · lucide-react, motion → `vendor/kokonut/stack-panel`

## Eldora UI · React + Tailwind + Motion

- **animated-list** — An animated list component. · react → `vendor/eldora/animated-list`
- **card-flip-hover** — A card flip hover component. · react → `vendor/eldora/card-flip-hover`
- **github-inline-comments** — A github inline comments component. · lucide-react, react → `vendor/eldora/github-inline-comments`
- **grid** — A grid component. · react → `vendor/eldora/grid`
- **holographic-card** — An interactive card with a holographic gradient and mouse‑reactive tilt effect. · motion, react → `vendor/eldora/holographic-card`

## SmoothUI · React + Tailwind + Motion

- **animated-list** — A list that animates additions, removals and reordering, with an optional auto-feed mode. · motion → `vendor/smoothui/animated-list`
- **app-download-stack** — A AppDownloadStack component for SmoothUI. · lucide-react, motion → `vendor/smoothui/app-download-stack`
- **avatar** — Avatar, AvatarGroup, and status dot for SmoothUI with Base UI / Radix twins. · @base-ui/react → `vendor/smoothui/avatar`
- **card-swipe-deck** — A CardSwipeDeck component for SmoothUI. · motion → `vendor/smoothui/card-swipe-deck`
- **code-block** — A CodeBlock component for SmoothUI. · lucide-react, motion → `vendor/smoothui/code-block`
- **expandable-cards** — A ExpandableCards component for SmoothUI. · lucide-react, motion → `vendor/smoothui/expandable-cards`
- **figma-comment** — A FigmaComment component for SmoothUI. · motion → `vendor/smoothui/figma-comment`
- **file-tree** — A FileTree component for SmoothUI. · lucide-react, motion → `vendor/smoothui/file-tree`
- **glass-card** — A GlassCard component for SmoothUI. · motion → `vendor/smoothui/glass-card`
- **job-listing-component** — A JobListingComponent component for SmoothUI. · motion, usehooks-ts → `vendor/smoothui/job-listing-component`
- **pinned-list** — A list where selected items pin to the top and animate out of the flow into a pinned sect… · lucide-react, motion → `vendor/smoothui/pinned-list`
- **preview-card** — Hover preview card for SmoothUI with Base UI / Radix HoverCard twins and Motion overlay. · @base-ui/react, motion → `vendor/smoothui/preview-card`
- **scrollable-card-stack** — A ScrollableCardStack component for SmoothUI. · motion → `vendor/smoothui/scrollable-card-stack`
- **switchboard-card** — A SwitchboardCard component with light grid illustration for SmoothUI. → `vendor/smoothui/switchboard-card`
- **tilt-card** — A TiltCard component for SmoothUI. · motion → `vendor/smoothui/tilt-card`
- **wallet-card** — A WalletCard component for SmoothUI. · lucide-react, motion → `vendor/smoothui/wallet-card`

## UI Layouts · React + Tailwind + Motion

- **blur-vignette-card** —  → `vendor/ui-layouts/blur-vignette-card`
- **card-globe** —  · cobe → `vendor/ui-layouts/card-globe`
- **card-globe-white** —  · cobe → `vendor/ui-layouts/card-globe-white`
- **code-block** —  · shiki → `vendor/ui-layouts/code-block`
- **code-block-comp** —  → `vendor/ui-layouts/code-block-comp`
- **conditionGrid** —  · motion → `vendor/ui-layouts/conditionGrid`
- **css-card-stacking** —  → `vendor/ui-layouts/css-card-stacking`
- **grid-layout-accordion** —  → `vendor/ui-layouts/grid-layout-accordion`
- **normalGrid** —  · motion → `vendor/ui-layouts/normalGrid`
- **stacking-card** —  → `vendor/ui-layouts/stacking-card`
- **subscription-details** —  · motion → `vendor/ui-layouts/subscription-details`
- **timeline-animation** —  · motion → `vendor/ui-layouts/timeline-animation`
- **timeline-animation-default** —  · motion → `vendor/ui-layouts/timeline-animation-default`
