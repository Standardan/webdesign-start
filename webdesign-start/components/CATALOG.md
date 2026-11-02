# Component catalog

2352 vendored components from 14 MIT libraries, generated 2026-11-01 by the source repository's maintainer script (`tools/vendor_components`). Do not edit by hand. How to choose and install: `../references/component-sourcing.md`.

Open only the category files for the surfaces your page needs. Every item here installs into the site starter with `run_check.py components add` and compiles into one self-contained index.html; React items import directly, HTML items paste in as JSX. 42 items whose upstream never published files they import are left out of the lists.

| Category | Use for | Items | HTML | React | File |
|---|---|---:|---:|---:|---|
| Buttons and actions | Buttons, link buttons, button groups, animated and textured CTAs. | 134 | 17 | 117 | [catalog/actions.md](catalog/actions.md) |
| Forms and inputs | Text fields, selects, checkboxes, radios, switches, sliders, OTP, uploads, search, ratings, quantity steppers, colour pickers. | 468 | 56 | 412 | [catalog/forms.md](catalog/forms.md) |
| Booking, dates and time | Calendars, date and range pickers, time fields, schedulers, countdowns, timers. First stop for any appointment or reservation flow. | 63 | 1 | 62 | [catalog/booking-time.md](catalog/booking-time.md) |
| Overlays and menus | Dialogs, drawers, sheets, slide-overs, popovers, tooltips, dropdown and context menus, command palettes. | 147 | 19 | 128 | [catalog/overlays.md](catalog/overlays.md) |
| Navigation | Headers and navbars, sidebars, tabs, breadcrumbs, pagination, steppers, docks, footers, skip links. | 142 | 47 | 95 | [catalog/navigation.md](catalog/navigation.md) |
| Feedback and status | Toasts, alerts, notifications, progress, spinners and loaders, skeletons, badges, status dots, empty states. | 141 | 40 | 101 | [catalog/feedback.md](catalog/feedback.md) |
| Data display | Tables, data grids, lists, trees, cards, avatars, timelines, kanban, code blocks, description lists. | 145 | 30 | 115 | [catalog/data-display.md](catalog/data-display.md) |
| Charts and dashboards | Charts, stat and KPI cards, meters, dashboard shells and app templates. | 125 | 22 | 103 | [catalog/charts-dashboard.md](catalog/charts-dashboard.md) |
| Media and galleries | Carousels, image and video players, galleries, lightboxes, marquees, logo strips, device mockups, embedded posts. | 136 | 12 | 124 | [catalog/media-gallery.md](catalog/media-gallery.md) |
| Marketing sections | Hero, features and bento, pricing, testimonials, calls to action, FAQ, contact, team, about, blog, newsletter, stats, logo clouds, full landing templates. Treat as structure to restyle, never as a page template to stack. | 215 | 86 | 129 | [catalog/marketing-sections.md](catalog/marketing-sections.md) |
| Commerce | Product cards and collections, carts, checkout, currency and payment pieces. | 31 | 17 | 14 | [catalog/commerce.md](catalog/commerce.md) |
| Sign-in and account | Login and signup forms, social sign-in buttons, settings and profile panels. | 24 | 0 | 24 | [catalog/auth-account.md](catalog/auth-account.md) |
| Text effects | Animated and typographic text, typewriters, scrambles, shimmers, number tickers and rolling numbers. | 98 | 2 | 96 | [catalog/text-effects.md](catalog/text-effects.md) |
| Backgrounds and visual effects | Animated backgrounds, particles, dot and grid patterns, beams, globes, gradients, glows, borders, textures. | 113 | 1 | 112 | [catalog/backgrounds-effects.md](catalog/backgrounds-effects.md) |
| Motion and interaction | Scroll reveals and progress, cursor and magnetic effects, tilt, drag and sortable lists, morphing containers, docks of motion. | 73 | 0 | 73 | [catalog/motion-interaction.md](catalog/motion-interaction.md) |
| Layout primitives | Accordions, collapsibles, separators, resizable panels, scroll areas, aspect ratio, masonry. | 68 | 15 | 53 | [catalog/layout.md](catalog/layout.md) |
| AI and chat interfaces | Chat threads, prompt inputs and composers, AI messages, reasoning and tool-call displays, agent status. | 81 | 0 | 81 | [catalog/ai-chat.md](catalog/ai-chat.md) |
| Utilities and hooks | Helpers, hooks, theme tokens and global styles other components depend on. Installed as dependencies, rarely chosen directly. | 106 | 0 | 106 | [catalog/utilities.md](catalog/utilities.md) |

## Libraries

| Library | Stack | Character | Items | Licence |
|---|---|---|---:|---|
| [shadcn/ui](https://github.com/shadcn-ui/ui) `shadcn` | React + Tailwind | Neutral, restrained primitives; the base most other React libraries build on. Dashboard, sidebar, login and chart blocks. | 160 | [MIT](vendor/shadcn/LICENSE) @ `c0d63c339d` |
| [BoardUI (free)](https://github.com/BoardUI/boardui) `boardui` | React 19 + Tailwind 4 | Polished dashboard and agent-interface system on React Aria: forms, date/time, overlays, data grid, chart cards. Brings its own theme tokens; replace them with the site's. | 88 | [MIT](vendor/boardui/LICENSE) @ `ec5c5eb3e2` |
| [coss ui (successor of Origin UI)](https://github.com/cosscom/ui) `coss` | React + Tailwind | Cal.com's design system: dense, practical primitives plus hundreds of small variants (p-*) of inputs, selects, buttons, menus and dialogs. | 598 | [MIT](vendor/coss/LICENSE) @ `890a79a536` |
| [Magic UI](https://github.com/magicuidesign/magicui) `magicui` | React + Tailwind + Motion | Animated marketing effects: marquees, text animations, number tickers, beams, globes, backgrounds, device mockups. | 79 | [MIT](vendor/magicui/LICENSE) @ `cb679056c9` |
| [Motion Primitives](https://github.com/ibelick/motion-primitives) `motion-primitives` | React + Tailwind + Motion | Small, tasteful motion building blocks: text effects, reveals, morphing dialogs, docks, spotlight, scroll progress. | 33 | [MIT](vendor/motion-primitives/LICENSE) @ `120f64f6ca` |
| [Cult UI](https://github.com/nolly-studio/cult-ui) `cult-ui` | React + Tailwind + Motion | Tactile, expressive components: textured buttons and cards, dynamic island, 3D carousel, docks, typewriters. | 137 | [MIT](vendor/cult-ui/LICENSE) @ `d71b1428b8` |
| [Kokonut UI](https://github.com/kokonut-labs/kokonutui) `kokonut` | React + Tailwind + Motion | Bold interactive pieces and generative backgrounds: card flips, smooth drawers, dials, halftone and flow-field backgrounds. | 107 | [MIT](vendor/kokonut/LICENSE) @ `4d497b7b03` |
| [Eldora UI](https://github.com/karthikmudunuri/eldoraui) `eldora` | React + Tailwind + Motion | Animated components plus a small set of marketing blocks (headers, logo clouds, testimonials, pricing, footer). | 56 | [MIT](vendor/eldora/LICENSE) @ `6bb8fd211e` |
| [SmoothUI](https://github.com/educlopez/smoothui) `smoothui` | React + Tailwind + Motion | Smooth micro-interactions and many AI/agent interface parts, plus marketing blocks. | 274 | [MIT](vendor/smoothui/LICENSE) @ `bc49c8cf58` |
| [Tailark](https://github.com/tailark/blocks) `tailark` | React + Tailwind | Marketing page blocks: heroes, bento, features, pricing, testimonials, CTAs, FAQ, footers, logo clouds, contact, stats. | 89 | [MIT](vendor/tailark/LICENSE) @ `8139698115` |
| [Kibo UI](https://github.com/shadcnblocks/kibo) `kibo` | React + Tailwind | Composable functional pieces: kanban, gantt, calendar, table, editor, color picker, dropzone, QR code, code block. | 40 | [MIT](vendor/kibo/LICENSE) @ `3d63cdb15b` |
| [UI Layouts](https://github.com/ui-layouts/uilayouts) `ui-layouts` | React + Tailwind + Motion | Large mixed set: button hover effects, scroll animations, galleries, image reveals, and hero/feature/about blocks. | 326 | [MIT](vendor/ui-layouts/LICENSE) @ `88d827d7ec` |
| [HyperUI](https://github.com/markmead/hyperui) `hyperui` | HTML + Tailwind | Plain HTML + Tailwind v4 snippets, no JavaScript framework. Application, marketing and neobrutalism sets, each with a dark variant. Best fit for single-file previews. | 318 | [MIT](vendor/hyperui/LICENSE) @ `637323c8d3` |
| [Pines](https://github.com/thedevdojo/pines) `pines` | HTML + Alpine + Tailwind | Alpine + Tailwind interactive elements (modals, slide-overs, date picker, tabs, toasts, command, image gallery) that work in one HTML file. | 47 | [MIT](vendor/pines/LICENSE) @ `58ef28be4c` |
