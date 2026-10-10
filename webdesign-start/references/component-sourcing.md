# Components: reference-led craft

**Load at:** Phase 3 when selecting components, Phases 4–5 when implementing one, or a focused control/interaction improvement. Read only the documentation/source needed for the selected component, never ingest whole repositories or every catalog. Do not install dependencies for a prompt-only or audit-only task.

The reference supplies the art direction; selected components supply dependable, elegant execution. Choose **one business-appropriate direction and build one preview**. A beautiful button, well-designed loading bar or accessible dialog can support any suitable reference. No library, effect, animation, glass surface, bento layout or component count is mandatory. Simple native HTML/CSS may be the best choice.

## Research shortlist, not a prescribed stack

Observed on official GitHub pages **2026-10-10**; stars are approximate snapshots and change. They are discovery signals, not proof of quality, security, accessibility or a suitable license. Verify the selected version and exact component before adoption.

| Repository | Stars at review | Useful role and stack | License boundary to verify |
|---|---:|---|---|
| [shadcn/ui](https://github.com/shadcn-ui/ui) | ~125.3k | React/Tailwind component source: buttons, forms, dialogs, progress, spinner/skeleton. Current variants may use different accessible foundations; inspect the chosen implementation. | MIT core; preserve notices and inspect dependencies. |
| [daisyUI](https://github.com/saadeghi/daisyui) | ~42.6k | Framework-agnostic Tailwind/CSS; static-friendly buttons, loading, progress and controls. | MIT core; check separately purchased assets. |
| [Magic UI](https://github.com/magicuidesign/magicui) | ~22.6k | React/Tailwind/Motion; selective polished CTAs, progress and microinteractions. | MIT core; Pro blocks/templates have separate terms. |
| [Motion](https://github.com/motiondivision/motion) | ~33.9k | JS/React/Vue animation engine for purposeful transitions and feedback; not a component library. | MIT core; Motion+ examples/APIs have separate terms. |
| [Radix Primitives](https://github.com/radix-ui/primitives) | ~19.4k | Unstyled React behavior foundations for freely art-directed dialogs, menus and progress. | MIT core; do not discard keyboard/focus behavior when styling. |
| [Headless UI](https://github.com/tailwindlabs/headlessui) | ~28.8k | Unstyled React/Vue menus, dialogs and comboboxes. | MIT core; not drop-in static HTML. |
| [Flowbite](https://github.com/themesberg/flowbite) | ~9.4k | HTML/Tailwind/JS buttons, spinners, progress, skeletons and navigation. | MIT core; premium blocks/templates/Figma products separate. |
| [React Bits](https://github.com/DavidHDev/react-bits) | ~48.8k | React JS/TS with CSS/Tailwind variants; expressive text, backgrounds and interactions when the direction benefits. | [MIT + Commons Clause](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md), not unrestricted MIT: application/site use is allowed including commercial, but selling/sublicensing/redistributing components themselves, bundles or ports is restricted. Assess the intended use before copying. |

[Aceternity UI](https://ui.aceternity.com) is an additional official website source of React/Tailwind/Motion examples. An official high-star repository and universal license were not established in this review; inspect exact terms instead of treating clones or paid examples as freely reusable. The shortlist is open: another well-supported source may fit better.

## Select only what the site needs

1. Start with the chosen reference traits, visitor task and existing stack. Identify the specific needed surface or state, not an empty slot to fill with an effect.
2. Reuse a compatible component family or native control where practical. Do not migrate a static site to React, combine several CSS frameworks, or pull in WebGL just to make a button. No required candidate counts or extra rendered previews.
3. Check the exact repository/package/version, maintenance signals, dependencies and component license. Keep required notices; do not copy paid code without the user's applicable license. Stars do not override these checks. Avoid unverified CLI/install commands.
4. Record a short plan only for components actually used: surface → source/version or native implementation → purpose → styling/state changes → license/dependency note. Do not build an exhaustive catalog inventory.
5. Integrate with the site's tokens, typography, proportions and behavior. Keep defaults that genuinely fit; remove demo copy, fake logos and unrelated visual effects. Compose the page as a whole instead of stacking impressive demos.

Without source access, use an already verified dependency or a straightforward native implementation and disclose what remains unverified. Do not invent a license or current compatibility claim.

## Elegant controls must tell the truth

Inspect relevant default, hover, keyboard focus, pressed/selected, disabled, loading, success, error and empty states. Maintain appropriate semantics, labels, focus management and usable touch targets. Prevent accidental duplicate submissions without trapping recovery. Decorative shine is optional; readable labels and clear feedback are essential.

- A determinate progress bar reports measured progress with an accessible value. Unknown duration uses an indeterminate indicator, never a fabricated percentage or premature success.
- A spinner/skeleton corresponds to actual pending work. Keep layout stable, announce meaningful status accessibly, and provide an error/retry path where appropriate. Do not insert fake delays merely to showcase an animation.
- Motion must have a reduced-motion equivalent; essential content and primary actions remain usable when decorative scripts/effects fail. Stop unnecessary hidden/offscreen animation. Avoid focus/touch behavior that works only with a mouse.
- Respect the project's loading/interaction budget. Prefer small CSS/DOM solutions for simple controls; heavier canvas/WebGL or animation engines need a task-specific benefit, graceful fallback and mobile performance evidence. Import only what is needed; do not install every shortlisted library.

## Review the composition, not the catalog

Follow `review.md`: actual desktop/mobile/full-scroll renders, one focused independent craft review when available, concrete findings and targeted rechecks. Judge hierarchy, type, spacing, imagery, consistency and state quality together. A collection of famous components is not evidence of beauty. Reject mismatched demo styles, irrelevant effects, weak copy or a polished hero attached to unfinished sections. All reference styles remain available under `design-range.md`; quiet, dense, playful and expressive designs can each be excellent.
