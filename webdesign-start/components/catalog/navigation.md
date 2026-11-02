# Navigation

Headers and navbars, sidebars, tabs, breadcrumbs, pagination, steppers, docks, footers, skip links.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## HyperUI · HTML + Tailwind

- **application-breadcrumbs** (5 variants) —  → `vendor/hyperui/application-breadcrumbs…`
- **application-pagination** (3 variants) —  → `vendor/hyperui/application-pagination…`
- **application-side-menu** (2 variants) —  → `vendor/hyperui/application-side-menu…`
- **application-skip-links** (3 variants) —  → `vendor/hyperui/application-skip-links…`
- **application-steps** (5 variants) —  → `vendor/hyperui/application-steps…`
- **application-tabs** (5 variants) —  → `vendor/hyperui/application-tabs…`
- **application-vertical-menu** (8 variants) —  → `vendor/hyperui/application-vertical-menu…`
- **marketing-headers** (4 variants) —  → `vendor/hyperui/marketing-headers…`
- **neobrutalism-tabs** (4 variants) —  → `vendor/hyperui/neobrutalism-tabs…`

## Pines · HTML + Alpine + Tailwind

- **banner** —  → `vendor/pines/banner`
- **breadcrumbs** —  → `vendor/pines/breadcrumbs`
- **menubar** —  → `vendor/pines/menubar`
- **navigation-menu** —  → `vendor/pines/navigation-menu`
- **pagination** —  → `vendor/pines/pagination`
- **sticky-header** —  → `vendor/pines/sticky-header`
- **table-of-contents** —  → `vendor/pines/table-of-contents`
- **tabs** —  → `vendor/pines/tabs`

## shadcn/ui · React + Tailwind

- **breadcrumb** —  · cn, radix-ui → `vendor/shadcn/breadcrumb`
- **menubar** —  · cn, radix-ui → `vendor/shadcn/menubar`
- **navigation-menu** —  · cn, radix-ui → `vendor/shadcn/navigation-menu`
- **pagination** —  · cn → `vendor/shadcn/pagination`
- **sidebar** (17 variants) —  · class-variance-authority, cn, lucide-react, radix-ui → `vendor/shadcn/sidebar…`
- **tabs** —  · cn, radix-ui → `vendor/shadcn/tabs`

## coss ui (successor of Origin UI) · React + Tailwind

- **breadcrumb** —  · @base-ui/react → `vendor/coss/breadcrumb`
- **p-breadcrumb** (4 variants) — Breadcrumb with custom separator · lucide-react → `vendor/coss/p-breadcrumb…`
- **p-navigation** (3 variants) — Segmented navigation built with links → `vendor/coss/p-navigation…`
- **p-pagination** (2 variants) — Pagination example → `vendor/coss/p-pagination…`
- **p-tabs** (14 variants) — Segmented control built with tabs · lucide-react → `vendor/coss/p-tabs…`
- **pagination** —  → `vendor/coss/pagination`
- **sidebar** —  → `vendor/coss/sidebar`
- **tabs** —  · @base-ui/react → `vendor/coss/tabs`
- **toolbar** —  · @base-ui/react → `vendor/coss/toolbar`

## Tailark · React + Tailwind

- **navigation-menu** — Tailark Base UI Navigation Menu component · @base-ui/react, class-variance-authority → `vendor/tailark/navigation-menu`

## Kibo UI · React + Tailwind

- **banner** — A banner is a full-width component that can be used to show a message and action to the u… · @radix-ui/react-use-controllable-state, lucide-react → `vendor/kibo/banner`

## BoardUI (free) · React 19 + Tailwind 4

- **app-shell** — Page frame for the chat starter: the sidebar, a phone drawer, and a titled content card,… · @internationalized/date, @remixicon/react, motion, react-aria-components → `vendor/boardui/app-shell`
- **breadcrumb** — Icon-capable breadcrumb trail. → `vendor/boardui/breadcrumb`
- **pagination** — Numbered pagination with prev/next and ellipsis collapsing. · @remixicon/react → `vendor/boardui/pagination`
- **sidebar** — The floating dashboard sidebar with team menu, nav, announcement, and user menu. · @remixicon/react, react-aria-components → `vendor/boardui/sidebar`
- **tabs** — Underline and pill tab variants built on React Aria. · react-aria-components → `vendor/boardui/tabs`

## Magic UI · React + Tailwind + Motion

- **dock** — An implementation of the MacOS dock using react + tailwindcss + motion · motion → `vendor/magicui/dock`

## Motion Primitives · React + Tailwind + Motion

- **dock** —  · motion → `vendor/motion-primitives/dock`

## Cult UI · React + Tailwind + Motion

- **apple-pro-display-xdr** — Studio Display–style aluminum frame, screen modes, and interactive macOS dock · @tabler/icons-react, motion → `vendor/cult-ui/apple-pro-display-xdr`
- **choice-poll** — Poll component with single or multiple selection, optional results, and keyboard navigati… · @radix-ui/react-use-controllable-state, class-variance-authority, lucide-react → `vendor/cult-ui/choice-poll`
- **collab-toolbar** — Toolbar component for collaborative editing UI → `vendor/cult-ui/collab-toolbar`
- **direction-aware-tabs** — Tab component with direction-aware animations and smooth transitions · motion, react-use-measure → `vendor/cult-ui/direction-aware-tabs`
- **dock** — macOS-style dock component with hover effects and smooth animations · motion → `vendor/cult-ui/dock`
- **halo-tabs** — Base UI tabs with gradient indicator: underline or pill variant aligned with Halo Card ri… · @base-ui/react → `vendor/cult-ui/halo-tabs`

## Kokonut UI · React + Tailwind + Motion

- **morphic-navbar** —  · motion → `vendor/kokonut/morphic-navbar`
- **smooth-tab** —  · lucide-react, motion → `vendor/kokonut/smooth-tab`
- **toolbar** —  · lucide-react, motion → `vendor/kokonut/toolbar`

## Eldora UI · React + Tailwind + Motion

- **dock-text** — A dock text component with interactive hover effects. · motion, react → `vendor/eldora/dock-text`

## SmoothUI · React + Tailwind + Motion

- **animated-stepper** — Animated stepper/wizard component with step transitions · motion → `vendor/smoothui/animated-stepper`
- **breadcrumb** — Animated breadcrumb navigation with stagger-in animation · lucide-react, motion → `vendor/smoothui/breadcrumb`
- **dock** — A Dock component for SmoothUI. · motion → `vendor/smoothui/dock`
- **expandable-navbar** — An ExpandableNavbar component for SmoothUI. · motion → `vendor/smoothui/expandable-navbar`
- **floating-navbar** — A FloatingNavbar component for SmoothUI. · motion → `vendor/smoothui/floating-navbar`
- **header** (6 variants) — Modern header block with navigation and mobile menu · lucide-react, motion → `vendor/smoothui/header…`
- **menubar** — Desktop Menubar for SmoothUI with Base UI / Radix twins. · @base-ui/react → `vendor/smoothui/menubar`
- **navigation-menu** — Site Navigation Menu for SmoothUI with Base UI / Radix twins. · @base-ui/react → `vendor/smoothui/navigation-menu`
- **pagination** — Animated pagination with spring-based active page indicator · lucide-react, motion → `vendor/smoothui/pagination`
- **sidebar** — Collapsible app sidebar shell for SmoothUI with provider and menu parts. · motion → `vendor/smoothui/sidebar`
- **tabs** — Animated Tabs primitive for SmoothUI with Base Indicator and underline/pill/segment varia… · @base-ui/react, motion → `vendor/smoothui/tabs`
- **toolbar** — Accessible Toolbar for SmoothUI with Base UI / Radix twins for grouped controls. · @base-ui/react → `vendor/smoothui/toolbar`

## UI Layouts · React + Tailwind + Motion

- **animated-tabs** —  · motion → `vendor/ui-layouts/animated-tabs`
- **code-tabs** —  → `vendor/ui-layouts/code-tabs`
- **img-tabs-standalone** —  → `vendor/ui-layouts/img-tabs-standalone`
- **liquid-glass-sidebar-menu** —  · motion → `vendor/ui-layouts/liquid-glass-sidebar-menu`
- **register-tab** —  · motion → `vendor/ui-layouts/register-tab`
- **responsive-header** —  · lucide-react, motion → `vendor/ui-layouts/responsive-header`
- **responsive-header-default** —  · motion → `vendor/ui-layouts/responsive-header-default`
- **tabs** —  · motion → `vendor/ui-layouts/tabs`
- **tools-tab** —  → `vendor/ui-layouts/tools-tab`
