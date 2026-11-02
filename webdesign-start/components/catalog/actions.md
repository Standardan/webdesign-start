# Buttons and actions

Buttons, link buttons, button groups, animated and textured CTAs.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## HyperUI · HTML + Tailwind

- **application-button-groups** (5 variants) —  → `vendor/hyperui/application-button-groups…`
- **marketing-buttons** (5 variants) —  → `vendor/hyperui/marketing-buttons…`
- **neobrutalism-buttons** (5 variants) —  → `vendor/hyperui/neobrutalism-buttons…`

## Pines · HTML + Alpine + Tailwind

- **button** —  → `vendor/pines/button`
- **copy-to-clipboard** —  → `vendor/pines/copy-to-clipboard`

## shadcn/ui · React + Tailwind

- **button** —  · cn, radix-ui → `vendor/shadcn/button`
- **button-group** —  · cn → `vendor/shadcn/button-group`

## coss ui (successor of Origin UI) · React + Tailwind

- **button** —  · @base-ui/react → `vendor/coss/button`
- **p-button** (40 variants) — Default button · @remixicon/react, lucide-react → `vendor/coss/p-button…`
- **p-group** (2 variants) — Group with disabled button → `vendor/coss/p-group…`
- **p-popover** (2 variants) — Popover with close button · lucide-react → `vendor/coss/p-popover…`
- **p-toast** (5 variants) — Deduplicated success toast · lucide-react → `vendor/coss/p-toast…`

## Tailark · React + Tailwind

- **button** — Tailark Base UI Button component · @base-ui/react, class-variance-authority → `vendor/tailark/button`

## BoardUI (free) · React 19 + Tailwind 4

- **button** — Primary, secondary, ghost, and danger buttons in three sizes with icon support. → `vendor/boardui/button`
- **button-group** — Row of secondary-style buttons fused into one bordered control with hairline dividers and… → `vendor/boardui/button-group`
- **close-button** — Compact dismiss button for banners, modals, and chips. → `vendor/boardui/close-button`
- **icon-button** — Square icon-only button in two sizes. → `vendor/boardui/icon-button`
- **link-button** — Inline text action styled like a link — primary/secondary variants, three sizes, icon sup… → `vendor/boardui/link-button`

## Magic UI · React + Tailwind + Motion

- **interactive-hover-button** —  → `vendor/magicui/interactive-hover-button`
- **pulsating-button** — An animated pulsating button useful for capturing attention of users. → `vendor/magicui/pulsating-button`
- **rainbow-button** — An animated button with a rainbow effect. → `vendor/magicui/rainbow-button`
- **ripple-button** — An animated button with ripple useful for user engagement. → `vendor/magicui/ripple-button`
- **shimmer-button** — A button with a shimmering light which travels around the perimeter. → `vendor/magicui/shimmer-button`
- **shiny-button** — A shiny button component with dynamic styles in the dark mode or light mode. · motion → `vendor/magicui/shiny-button`

## Cult UI · React + Tailwind + Motion

- **apple-watch-ultra** — Watch Ultra–style case, complications, crown, and action button · lucide-react, motion → `vendor/cult-ui/apple-watch-ultra`
- **bg-animate-button** — Button component with animated background effects and gradient transitions · @radix-ui/react-slot, class-variance-authority → `vendor/cult-ui/bg-animate-button`
- **border-beam-button** — Shadcn Button wrapped in Border Beam: animated border glow with compact icon and text var… · border-beam → `vendor/cult-ui/border-beam-button`
- **copy-button** — Button that copies content to clipboard with feedback · lucide-react, motion → `vendor/cult-ui/copy-button`
- **cosmic-button** — Animated button/link with cosmic gradient border effect, renders as anchor or button → `vendor/cult-ui/cosmic-button`
- **family-button** — Button component with family-style design and interactive hover effects · lucide-react, motion → `vendor/cult-ui/family-button`
- **gradient-button-group** — Premium layered button group with animated active state, gradient ring accents, and theme… · motion, next-themes → `vendor/cult-ui/gradient-button-group`
- **halo-button** — Primary action button with animated gradient rim, frosted fill, staggered label, and load… · @base-ui/react, motion → `vendor/cult-ui/halo-button`
- **metal-button** — Shadcn Button wrapped in MetalFx: animated liquid metal ring with text and icon variants · class-variance-authority, metal-fx → `vendor/cult-ui/metal-button`
- **neumorph-button** — Neumorphic button component with soft shadows and tactile interaction effects · class-variance-authority, lucide-react, motion → `vendor/cult-ui/neumorph-button`
- **organic-button** — Anchor-based CTA with fixed SVG end caps, shared surface colors via CSS variables, and si… · @radix-ui/react-slot, class-variance-authority, lucide-react → `vendor/cult-ui/organic-button`
- **texture-button** — Button component with texture overlay effects and customizable variants · @radix-ui/react-slot, class-variance-authority → `vendor/cult-ui/texture-button`

## Kokonut UI · React + Tailwind + Motion

- **attract-button** —  · lucide-react → `vendor/kokonut/attract-button`
- **bell-button** —  → `vendor/kokonut/bell-button`
- **command-button** —  → `vendor/kokonut/command-button`
- **gradient-button** —  → `vendor/kokonut/gradient-button`
- **hold-button** —  · class-variance-authority, lucide-react, motion → `vendor/kokonut/hold-button`
- **particle-button** —  · class-variance-authority, lucide-react, motion → `vendor/kokonut/particle-button`
- **save-button** —  · lucide-react, motion → `vendor/kokonut/save-button`
- **slide-text-button** —  → `vendor/kokonut/slide-text-button`
- **slide-to-confirm** —  · lucide-react, motion → `vendor/kokonut/slide-to-confirm`
- **tear-button** —  → `vendor/kokonut/tear-button`
- **undo-button** —  · lucide-react, motion → `vendor/kokonut/undo-button`
- **v0-button** —  → `vendor/kokonut/v0-button`

## Eldora UI · React + Tailwind + Motion

- **animated-shiny-button** — An animated shiny button component. · react → `vendor/eldora/animated-shiny-button`
- **live-button** — A live button component. · react → `vendor/eldora/live-button`

## SmoothUI · React + Tailwind + Motion

- **button-copy** — A ButtonCopy component for SmoothUI. · lucide-react, motion → `vendor/smoothui/button-copy`
- **clip-corners-button** — A ClipCornersButton component for SmoothUI. · motion → `vendor/smoothui/clip-corners-button`
- **dot-morph-button** — A DotMorphButton component for SmoothUI. · motion → `vendor/smoothui/dot-morph-button`
- **magnetic-button** — Button that subtly follows the cursor with magnetic effect · @radix-ui/react-slot, class-variance-authority, motion → `vendor/smoothui/magnetic-button`
- **power-off-slide** — A PowerOffSlide component for SmoothUI. · lucide-react, motion → `vendor/smoothui/power-off-slide`
- **smooth-button** — A polished button component with gradient variants and press animation · @base-ui/react, class-variance-authority, motion → `vendor/smoothui/smooth-button`

## UI Layouts · React + Tailwind + Motion

- **btn-animated-gradient** —  → `vendor/ui-layouts/btn-animated-gradient`
- **btn-arrow-right** —  · lucide-react → `vendor/ui-layouts/btn-arrow-right`
- **btn-bg-shine** —  → `vendor/ui-layouts/btn-bg-shine`
- **btn-black-shadow** —  → `vendor/ui-layouts/btn-black-shadow`
- **btn-click-down** —  → `vendor/ui-layouts/btn-click-down`
- **btn-creative-right** —  · lucide-react → `vendor/ui-layouts/btn-creative-right`
- **btn-creative-top** —  · lucide-react → `vendor/ui-layouts/btn-creative-top`
- **btn-cross-arrow** —  → `vendor/ui-layouts/btn-cross-arrow`
- **btn-hover-down** —  → `vendor/ui-layouts/btn-hover-down`
- **btn-hover-left-flip** —  → `vendor/ui-layouts/btn-hover-left-flip`
- **btn-hover-multiple** —  → `vendor/ui-layouts/btn-hover-multiple`
- **btn-hover-outline** —  · lucide-react → `vendor/ui-layouts/btn-hover-outline`
- **btn-hover-top-flip** —  → `vendor/ui-layouts/btn-hover-top-flip`
- **btn-hover-top-slowflip** —  → `vendor/ui-layouts/btn-hover-top-slowflip`
- **btn-hover-underline** —  → `vendor/ui-layouts/btn-hover-underline`
- **btn-hover14** —  → `vendor/ui-layouts/btn-hover14`
- **btn-rotating-gradient** —  → `vendor/ui-layouts/btn-rotating-gradient`
- **btn-text-change** —  → `vendor/ui-layouts/btn-text-change`
- **button-active** —  → `vendor/ui-layouts/button-active`
- **button-hover-right** —  → `vendor/ui-layouts/button-hover-right`
- **liquid-button** —  · motion → `vendor/ui-layouts/liquid-button`
