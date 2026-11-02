# Overlays and menus

Dialogs, drawers, sheets, slide-overs, popovers, tooltips, dropdown and context menus, command palettes.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## HyperUI · HTML + Tailwind

- **application-dropdown** (3 variants) —  → `vendor/hyperui/application-dropdown…`
- **application-modals** (6 variants) —  → `vendor/hyperui/application-modals…`

## Pines · HTML + Alpine + Tailwind

- **command** —  → `vendor/pines/command`
- **context-menu** —  → `vendor/pines/context-menu`
- **dropdown-menu** —  → `vendor/pines/dropdown-menu`
- **full-screen-menu** —  → `vendor/pines/full-screen-menu`
- **full-screen-modal** —  → `vendor/pines/full-screen-modal`
- **hover-card** —  → `vendor/pines/hover-card`
- **modal** —  → `vendor/pines/modal`
- **popover** —  → `vendor/pines/popover`
- **slide-over** —  → `vendor/pines/slide-over`
- **tooltip** —  → `vendor/pines/tooltip`

## shadcn/ui · React + Tailwind

- **alert-dialog** —  · cn, radix-ui → `vendor/shadcn/alert-dialog`
- **command** —  · cmdk, cn → `vendor/shadcn/command`
- **context-menu** —  · cn, radix-ui → `vendor/shadcn/context-menu`
- **dialog** —  · cn, radix-ui → `vendor/shadcn/dialog`
- **drawer** —  · cn, vaul → `vendor/shadcn/drawer`
- **dropdown-menu** —  · cn, radix-ui → `vendor/shadcn/dropdown-menu`
- **hover-card** —  · cn, radix-ui → `vendor/shadcn/hover-card`
- **popover** —  · cn, radix-ui → `vendor/shadcn/popover`
- **sheet** —  · cn, radix-ui → `vendor/shadcn/sheet`
- **tooltip** —  · cn, radix-ui → `vendor/shadcn/tooltip`

## coss ui (successor of Origin UI) · React + Tailwind

- **alert-dialog** —  · @base-ui/react → `vendor/coss/alert-dialog`
- **command** —  · @base-ui/react → `vendor/coss/command`
- **context-menu** —  · @base-ui/react → `vendor/coss/context-menu`
- **dialog** —  · @base-ui/react → `vendor/coss/dialog`
- **drawer** —  · @base-ui/react → `vendor/coss/drawer`
- **menu** —  · @base-ui/react → `vendor/coss/menu`
- **p-alert-dialog** (2 variants) — Alert dialog → `vendor/coss/p-alert-dialog…`
- **p-breadcrumb** (2 variants) — Breadcrumb with menu example · lucide-react → `vendor/coss/p-breadcrumb…`
- **p-command** (2 variants) — Command palette with dialog · lucide-react → `vendor/coss/p-command…`
- **p-context-menu** (7 variants) — Basic context menu · lucide-react → `vendor/coss/p-context-menu…`
- **p-dialog** (6 variants) — Dialog with form → `vendor/coss/p-dialog…`
- **p-drawer** (14 variants) — Simple bottom drawer with close button · lucide-react → `vendor/coss/p-drawer…`
- **p-group-13** — Group with menu → `vendor/coss/p-group-13`
- **p-menu** (8 variants) — Basic menu → `vendor/coss/p-menu…`
- **p-sheet** (3 variants) — Basic sheet → `vendor/coss/p-sheet…`
- **p-tabs-13** — Tabs with icon only and grouped tooltips · lucide-react → `vendor/coss/p-tabs-13`
- **p-tooltip** (4 variants) — Basic tooltip → `vendor/coss/p-tooltip…`
- **popover** —  · @base-ui/react → `vendor/coss/popover`
- **sheet** —  · @base-ui/react → `vendor/coss/sheet`
- **tooltip** —  · @base-ui/react → `vendor/coss/tooltip`

## Tailark · React + Tailwind

- **context-menu** — Tailark Base UI Context Menu component · @radix-ui/react-context-menu → `vendor/tailark/context-menu`
- **dialog** — Tailark Base UI Dialog component · @base-ui/react → `vendor/tailark/dialog`
- **hover-card** — Tailark Base UI Hover Card component · @base-ui/react → `vendor/tailark/hover-card`
- **tooltip** — Tailark Base UI Tooltip component · @base-ui/react → `vendor/tailark/tooltip`

## Kibo UI · React + Tailwind

- **dialog-stack** — Composable stacked dialogs, useful for creating a wizard, nested form or multi-step proce… · @radix-ui/react-use-controllable-state, radix-ui → `vendor/kibo/dialog-stack`
- **glimpse** — A component that shows a preview of a URL when hovering over a link. → `vendor/kibo/glimpse`

## BoardUI (free) · React 19 + Tailwind 4

- **command-palette** — ⌘K palette of searchable commands with sections, icons and shortcuts, built-in or custom… · @remixicon/react, react-aria-components → `vendor/boardui/command-palette`
- **context-menu** — Right-click, long-press and Shift+F10 menu anchored to the pointer, with icons, shortcuts… · @remixicon/react, react-aria-components → `vendor/boardui/context-menu`
- **drawer** — Panel that slides in from any edge over a dimmed page, for filters, details and bottom sh… · react-aria-components → `vendor/boardui/drawer`
- **dropdown** — Composable popover menu (trigger, panel, groups, rows, dividers) built on React Aria — th… · react-aria-components → `vendor/boardui/dropdown`
- **modal** — Dialog over a dimmed page with a header, scrolling body and actions, plus an alert dialog… · @remixicon/react, react-aria-components → `vendor/boardui/modal`
- **popover** — Free-form content anchored to a trigger, with an optional arrow, smart positioning and th… · react-aria-components → `vendor/boardui/popover`
- **tooltip** — Light-surface tooltip built on React Aria. · react-aria-components → `vendor/boardui/tooltip`

## Motion Primitives · React + Tailwind + Motion

- **dialog** —  · motion → `vendor/motion-primitives/dialog`
- **morphing-dialog** —  · motion → `vendor/motion-primitives/morphing-dialog`
- **morphing-popover** —  · motion → `vendor/motion-primitives/morphing-popover`

## Cult UI · React + Tailwind + Motion

- **base-tooltip** — Base UI tooltip primitives used by Apple Pro Display XDR · @base-ui/react, @radix-ui/react-slot → `vendor/cult-ui/base-tooltip`
- **family-drawer** — A multi-view drawer component with smooth animations, view navigation, and customizable c… · @radix-ui/react-slot, motion, react-use-measure, vaul → `vendor/cult-ui/family-drawer`
- **floating-panel** — Floating panel component with backdrop blur and position-aware animations · lucide-react, motion → `vendor/cult-ui/floating-panel`
- **poll-widget** — Poll widget with inline, popover, and dialog modes, optional results, and animations · @radix-ui/react-use-controllable-state, class-variance-authority, lucide-react, motion → `vendor/cult-ui/poll-widget`
- **popover** — Animated popover component with form support and smooth transitions · lucide-react, motion → `vendor/cult-ui/popover`
- **side-panel** — Sliding side panel component with customizable positioning and animations · motion, react-use-measure → `vendor/cult-ui/side-panel`

## Kokonut UI · React + Tailwind + Motion

- **lightbox-grid** —  · motion → `vendor/kokonut/lightbox-grid`
- **marking-menu** —  · lucide-react, motion → `vendor/kokonut/marking-menu`
- **morph-popover** —  · motion → `vendor/kokonut/morph-popover`
- **smooth-drawer** —  · lucide-react, motion → `vendor/kokonut/smooth-drawer`

## SmoothUI · React + Tailwind + Motion

- **command** — Command palette for SmoothUI — cmdk list inside SmoothUI Dialog. · cmdk, lucide-react, motion → `vendor/smoothui/command`
- **context-menu** — An animated Context Menu component for SmoothUI with spring animations, nested submenus,… · lucide-react, motion, radix-ui → `vendor/smoothui/context-menu`
- **dialog** — Animated Dialog and AlertDialog components for SmoothUI. · @base-ui/react, lucide-react, motion → `vendor/smoothui/dialog`
- **drawer** — An animated Drawer component for SmoothUI that slides from any side. · @base-ui/react, motion → `vendor/smoothui/drawer`
- **dropdown-menu** — An animated Dropdown Menu component for SmoothUI with spring animations, nested submenus,… · @base-ui/react, lucide-react, motion → `vendor/smoothui/dropdown-menu`
- **glow-hover-card** — A GlowHoverCards component for SmoothUI. · motion → `vendor/smoothui/glow-hover-card`
- **gooey-popover** — A GooeyPopover component for SmoothUI. · gsap → `vendor/smoothui/gooey-popover`
- **popover** — Animated Popover component for SmoothUI with Base UI / Radix twins and Motion enter anima… · @base-ui/react, motion → `vendor/smoothui/popover`
- **rich-popover** — A RichPopover component for SmoothUI. · @radix-ui/react-popover, lucide-react, motion → `vendor/smoothui/rich-popover`
- **tooltip** — Animated Tooltip component for SmoothUI with Base UI / Radix twins and Motion fade/scale. · @base-ui/react, motion → `vendor/smoothui/tooltip`
- **video-modal** — A video thumbnail that morphs into a full accessible player inside a modal, with a custom… · lucide-react, motion → `vendor/smoothui/video-modal`

## UI Layouts · React + Tailwind + Motion

- **creative-hover-card** —  · motion → `vendor/ui-layouts/creative-hover-card`
- **dialog** —  · lucide-react, motion → `vendor/ui-layouts/dialog`
- **dialog-default** —  · lucide-react, motion → `vendor/ui-layouts/dialog-default`
- **directional-drawer** —  · lucide-react, motion → `vendor/ui-layouts/directional-drawer`
- **directional-drawer_default** —  · lucide-react, motion → `vendor/ui-layouts/directional-drawer_default`
- **gallery-modal-accordion** —  · lucide-react, motion → `vendor/ui-layouts/gallery-modal-accordion`
- **hovercard** (4 variants) —  · motion → `vendor/ui-layouts/hovercard…`
- **left-directional-drawer** —  · lucide-react, motion → `vendor/ui-layouts/left-directional-drawer`
- **linear-modal** —  · lucide-react, motion → `vendor/ui-layouts/linear-modal`
- **linear-modal-standalone** —  · lucide-react, motion → `vendor/ui-layouts/linear-modal-standalone`
- **media-modal** —  · lucide-react, motion → `vendor/ui-layouts/media-modal`
- **media-modal-default** —  · lucide-react, motion → `vendor/ui-layouts/media-modal-default`
- **motion-drawer** —  · lucide-react, motion → `vendor/ui-layouts/motion-drawer`
- **motion-drawer-default** —  · lucide-react, motion → `vendor/ui-layouts/motion-drawer-default`
- **nested-vaul-drawer** —  → `vendor/ui-layouts/nested-vaul-drawer`
- **responsive-modal** —  · lucide-react, motion → `vendor/ui-layouts/responsive-modal`
- **responsive-modal-default** —  · lucide-react, motion → `vendor/ui-layouts/responsive-modal-default`
- **right-motion-drawer** —  · lucide-react, motion → `vendor/ui-layouts/right-motion-drawer`
- **top-directional-drawer** —  · lucide-react, motion → `vendor/ui-layouts/top-directional-drawer`
