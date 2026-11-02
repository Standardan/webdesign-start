# Utilities and hooks

Helpers, hooks, theme tokens and global styles other components depend on. Installed as dependencies, rarely chosen directly.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## shadcn/ui · React + Tailwind

- **direction** —  → `vendor/shadcn/direction`
- **use-mobile** —  → `vendor/shadcn/use-mobile`
- **utils** —  · cn → `vendor/shadcn/utils`

## coss ui (successor of Origin UI) · React + Tailwind

- **csp-provider** —  · @base-ui/react → `vendor/coss/csp-provider`
- **direction-provider** —  · @base-ui/react → `vendor/coss/direction-provider`
- **merge-props** —  · @base-ui/react → `vendor/coss/merge-props`
- **use-composer-editor** —  · @base-ui/react → `vendor/coss/use-composer-editor`
- **use-copy-to-clipboard** —  → `vendor/coss/use-copy-to-clipboard`
- **use-media-query** —  → `vendor/coss/use-media-query`
- **use-render** —  · @base-ui/react → `vendor/coss/use-render`
- **utils** —  · clsx, tailwind-merge → `vendor/coss/utils`

## Tailark · React + Tailwind

- **core-accel** — Tailark core accel svg logo → `vendor/tailark/core-accel`
- **core-antigravity** — Tailark core antigravity svg logo → `vendor/tailark/core-antigravity`
- **core-beacon** — Tailark core beacon svg logo → `vendor/tailark/core-beacon`
- **core-bolt** — Tailark core bolt svg logo → `vendor/tailark/core-bolt`
- **core-cisco** — Tailark core cisco svg logo → `vendor/tailark/core-cisco`
- **core-claude** — Tailark core claude svg logo → `vendor/tailark/core-claude`
- **core-clerk** — Tailark core clerk svg logo → `vendor/tailark/core-clerk`
- **core-cloudflare** — Tailark core cloudflare svg logo → `vendor/tailark/core-cloudflare`
- **core-cohere** — Tailark core cohere svg logo → `vendor/tailark/core-cohere`
- **core-copyright-year** — Cached current year for copyright footers → `vendor/tailark/core-copyright-year`
- **core-cursor** — Tailark core cursor svg logo → `vendor/tailark/core-cursor`
- **core-deepseek** — Tailark core deepseek svg logo → `vendor/tailark/core-deepseek`
- **core-drive** — Tailark core drive svg logo → `vendor/tailark/core-drive`
- **core-figma** — Tailark core figma svg logo → `vendor/tailark/core-figma`
- **core-firebase** — Tailark core firebase svg logo → `vendor/tailark/core-firebase`
- **core-gemini** — Tailark core gemini svg logo → `vendor/tailark/core-gemini`
- **core-gmail** — Tailark core gmail svg logo → `vendor/tailark/core-gmail`
- **core-google-palm** — Tailark core google-palm svg logo → `vendor/tailark/core-google-palm`
- **core-hulu** — Tailark core hulu svg logo → `vendor/tailark/core-hulu`
- **core-intellij** — Tailark core intellij svg logo → `vendor/tailark/core-intellij`
- **core-leap-wallet** — Tailark core leap-wallet svg logo → `vendor/tailark/core-leap-wallet`
- **core-linear** — Tailark core linear svg logo → `vendor/tailark/core-linear`
- **core-logo** — Tailark core logo component → `vendor/tailark/core-logo`
- **core-magicui** — Tailark core magicui svg logo → `vendor/tailark/core-magicui`
- **core-media-wiki** — Tailark core media-wiki svg logo → `vendor/tailark/core-media-wiki`
- **core-mediawiki** — Tailark core mediawiki svg logo → `vendor/tailark/core-mediawiki`
- **core-microsoft-excel** — Tailark core microsoft-excel svg logo → `vendor/tailark/core-microsoft-excel`
- **core-microsoft-word** — Tailark core microsoft-word svg logo → `vendor/tailark/core-microsoft-word`
- **core-mistral-ai** — Tailark core mistral-ai svg logo → `vendor/tailark/core-mistral-ai`
- **core-neon** — Tailark core neon svg logo → `vendor/tailark/core-neon`
- **core-open-ai** — Tailark core open-ai svg logo → `vendor/tailark/core-open-ai`
- **core-openai** — Tailark core openai svg logo → `vendor/tailark/core-openai`
- **core-particles** — Tailark core particles component · @tsparticles/engine, @tsparticles/react, @tsparticles/slim → `vendor/tailark/core-particles`
- **core-paypal** — Tailark core paypal svg logo → `vendor/tailark/core-paypal`
- **core-pdf** — Tailark core pdf svg logo → `vendor/tailark/core-pdf`
- **core-perplexity-ai** — Tailark core perplexity-ai svg logo → `vendor/tailark/core-perplexity-ai`
- **core-polar** — Tailark core polar svg logo → `vendor/tailark/core-polar`
- **core-polars** — Tailark core polars svg logo → `vendor/tailark/core-polars`
- **core-prime** — Tailark core prime svg logo → `vendor/tailark/core-prime`
- **core-prompt-input** — Tailark core prompt input component · ai, lucide-react → `vendor/tailark/core-prompt-input`
- **core-qwen** — Tailark core qwen svg logo → `vendor/tailark/core-qwen`
- **core-replit** — Tailark core replit svg logo → `vendor/tailark/core-replit`
- **core-salesforce** — Tailark core salesforce svg logo → `vendor/tailark/core-salesforce`
- **core-sequoia** — Tailark core sequoia svg logo → `vendor/tailark/core-sequoia`
- **core-shopify** — Tailark core shopify svg logo → `vendor/tailark/core-shopify`
- **core-slack** — Tailark core slack svg logo → `vendor/tailark/core-slack`
- **core-spotify** — Tailark core spotify svg logo → `vendor/tailark/core-spotify`
- **core-stripe** — Tailark core stripe svg logo → `vendor/tailark/core-stripe`
- **core-suggestion** — Tailark core suggestion component → `vendor/tailark/core-suggestion`
- **core-supabase** — Tailark core supabase svg logo → `vendor/tailark/core-supabase`
- **core-sva** — Tailark core sva svg logo → `vendor/tailark/core-sva`
- **core-tailwindcss** — Tailark core tailwindcss svg logo → `vendor/tailark/core-tailwindcss`
- **core-twilio** — Tailark core twilio svg logo → `vendor/tailark/core-twilio`
- **core-use-media** — Tailark core use media hook → `vendor/tailark/core-use-media`
- **core-utils** — Tailark core utility helpers · clsx, tailwind-merge → `vendor/tailark/core-utils`
- **core-vercel** — Tailark core vercel svg logo → `vendor/tailark/core-vercel`
- **core-vs-code** — Tailark core vs-code svg logo → `vendor/tailark/core-vs-code`
- **core-vs-codium** — Tailark core vs-codium svg logo → `vendor/tailark/core-vs-codium`
- **core-windsurf** — Tailark core windsurf svg logo → `vendor/tailark/core-windsurf`
- **core-y-combinator** — Tailark core y-combinator svg logo → `vendor/tailark/core-y-combinator`

## Kibo UI · React + Tailwind

- **theme-switcher** — A component to switch between light, dark and system theme. · @radix-ui/react-use-controllable-state, lucide-react, motion → `vendor/kibo/theme-switcher`

## BoardUI (free) · React 19 + Tailwind 4

- **chevrons** — Custom chevron glyphs (select caret, sortable table headers) matching the Figma strokes. → `vendor/boardui/chevrons`
- **cx** — tailwind-merge wrapper aware of BoardUI's composite text styles, plus the sortCx helper. · tailwind-merge → `vendor/boardui/cx`
- **direction** — Locale and layout direction for RTL and LTR regions, React Aria interactions, and portals. · react-aria-components → `vendor/boardui/direction`
- **directional-icon** — Mirrors navigation arrows and sidebar glyphs in RTL while preserving non-directional icon… · @remixicon/react → `vendor/boardui/directional-icon`
- **globals** — Tailwind entry css: dark-mode variant, base resets, component animations, and table styli… → `vendor/boardui/globals`
- **logo** — BoardUI brand mark placeholder — swap with your own logo component. → `vendor/boardui/logo`
- **rules** — Always-on design rules for AI agents (semantic tokens, type scale, conventions), installe… → `vendor/boardui/rules`
- **scroll-direction** — Logical horizontal scroll offsets and item alignment for RTL and LTR carousels and tab st… → `vendor/boardui/scroll-direction`
- **template-copy** — Optional application translations for template labels, sample content, and accessible nam… → `vendor/boardui/template-copy`
- **theme** — Color primitives, semantic tokens (text/background/border/foreground/chart), radii, shado… → `vendor/boardui/theme`
- **theme-toggle** — Manual light/dark control with a click-origin reveal, local persistence, and no system-th… · @remixicon/react, react-aria-components → `vendor/boardui/theme-toggle`
- **typography** — The full Figma type scale as composite text-{family}-{weight} Tailwind utilities. → `vendor/boardui/typography`
- **use-count-up** — Animated rolling number hook used by chart headline figures. → `vendor/boardui/use-count-up`
- **use-dismiss-on-outside-press** — Closes React Aria popovers on outside press without swallowing the outside click. → `vendor/boardui/use-dismiss-on-outside-press`

## Magic UI · React + Tailwind + Motion

- **utils** —  · clsx, tailwind-merge → `vendor/magicui/utils`

## Cult UI · React + Tailwind + Motion

- **file-icons** — Icon set for file types and languages · lucide-react → `vendor/cult-ui/file-icons`

## Kokonut UI · React + Tailwind + Motion

- **use-auto-resize-textarea** — React hook that auto-resizes a textarea to fit its content between a min and max height. → `vendor/kokonut/use-auto-resize-textarea`
- **use-click-outside** — React hook that runs a callback when the user clicks outside the referenced element. → `vendor/kokonut/use-click-outside`
- **use-copy-to-clipboard** — React hook that copies text to the clipboard and exposes a copied state with a reset time… → `vendor/kokonut/use-copy-to-clipboard`
- **use-mobile** — React hook that reports whether the viewport is below the 768px mobile breakpoint. → `vendor/kokonut/use-mobile`
- **utils** — The cn utility for merging Tailwind CSS classes, built on clsx and tailwind-merge. · clsx, tailwind-merge → `vendor/kokonut/utils`

## Eldora UI · React + Tailwind + Motion

- **utils** —  · clsx, tailwind-merge → `vendor/eldora/utils`

## SmoothUI · React + Tailwind + Motion

- **breakpoint-indicator** — A BreakpointIndicator component for SmoothUI. · motion → `vendor/smoothui/breakpoint-indicator`
- **data** — Data → `vendor/smoothui/data`
- **shared** — Shared components for SmoothUI blocks · lucide-react, motion → `vendor/smoothui/shared`
- **theme** — SmoothUI theme: near-black ink, white cards on a gray canvas, hairline borders, light and… → `vendor/smoothui/theme`
- **theme-blue** — SmoothUI Blue theme: smooth neutral scale with a blue accent, light and dark mode include… → `vendor/smoothui/theme-blue`
- **theme-candy** — SmoothUI Candy theme: smooth neutral scale with a candy accent, light and dark mode inclu… → `vendor/smoothui/theme-candy`
- **theme-green** — SmoothUI Green theme: smooth neutral scale with a green accent, light and dark mode inclu… → `vendor/smoothui/theme-green`
- **theme-indigo** — SmoothUI Indigo theme: smooth neutral scale with a indigo accent, light and dark mode inc… → `vendor/smoothui/theme-indigo`
- **theme-orange** — SmoothUI Orange theme: smooth neutral scale with a orange accent, light and dark mode inc… → `vendor/smoothui/theme-orange`
- **theme-red** — SmoothUI Red theme: smooth neutral scale with a red accent, light and dark mode included. → `vendor/smoothui/theme-red`
- **theme-toggle** — A light/dark/system theme switch with sun-moon, pill, switch and orb visual treatments. · lucide-react, motion → `vendor/smoothui/theme-toggle`
- **tokens** — SmoothUI design tokens and shared utilities: the brand accent, the smooth neutral ramp, t… → `vendor/smoothui/tokens`
