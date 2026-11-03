# Photography art direction

**Load at:** Phase 2 (choosing the hero), Phase 3 (the paragraph's imagery), Phases 4 and 5 (building), Phase 6 and 7 (review). Read §0 before concepts for every real-business site, even when no photographs have been supplied. Read the rest when the chosen direction uses photographs.

A photograph dropped into a rectangle is content. A photograph that the layout was drawn around is design. Small-business sites live or die on this: the photos are usually all they have, and a generic square image of bread next to a headline looks like every other bakery site. This file turns photographs into part of the interface.

**The rule:** select and compose photographs for the business and the concept. Natural rectangular photographs, calm spacing and orderly galleries are valid when they help people inspect the work. Reject careless stock-folder assembly, not rectangles themselves. Masks, grading, cut-outs and full-bleed moments are optional techniques, never a replacement template.

## 0. Choose the medium from the business and the available evidence

Run this before concepts for every real-business site, including businesses with no supplied photos. The goal is to show customers what they need to judge, not to apply a photo quota or an illustrated house style.

1. **Name the visual job.** What must a visitor see to decide: the food's texture, the actual work, the room, the product details, the people, or a process? Separate visual evidence from atmosphere. A drawn object or generated photo is not evidence of a business's real work or premises.
2. **Inventory before inventing.** Record available owner-supplied/authorized images, gaps, source links, rights or permission, and whether each image depicts this business or is a generic stand-in. A public website or social post is not permission to reuse its images. Ask for assets when required; do not contact third parties or buy licences without authorization.
3. **Choose deliberately.** Photography, illustration, typography, diagrams and mixed media are all valid. For food, hospitality, interiors, craft, fitness or portfolio businesses, consider photography when the real thing is what sells; this is a brief written medium decision, not an extra rendered candidate. Illustration can clarify a process, support a playful brand, or make an honest conceptual world. It must not be the automatic fallback whenever authentic photos are missing. Nor should every site become a full-bleed stock hero.
4. **If authentic assets are unavailable**, choose appropriately licensed, verified generic photography with a visible near-image label such as “Illustrative photo; not this business's work,” or a clearly conceptual non-photographic direction. Place disclosures on or directly beside hero, work, team or premises imagery when it might be mistaken for the actual business; a buried footer/credits note alone is insufficient. Never label a borrowed or generated photo as the actual team, dish, result, premises, equipment or customer. Do not fabricate a shop interior in photorealistic AI and imply it is real. No invented before/after evidence. For a preview, stock, cartoons and other imagery may all be placeholders: name missing authentic assets, label the proposed direction clearly and keep going when an honest preview is possible. Only hold a claim that cannot be presented truthfully.
   **Where stand-ins come from:**
   - `python scripts/stand_in_photos.py search "<subject>"` lists Wikimedia Commons photos whose licence allows commercial use, CC0 and public domain first.
   - Look at each preview, then pick a matched set (§1): same light, era and grade, no visible business names, signs or logos.
   - `python scripts/stand_in_photos.py fetch "File:…" --project <root>` saves them into the site's assets, where the starter inlines them into the single file. It also records the credit receipt `run_check.py` verifies.
   - Caption each photo "Stand-in photo" on or under it, and credit them in the footer.

   For a business visitors judge by eye (salons, food, rooms, craft), a preview with no photographs at all is a gap, not a style.
5. **Make the decision reviewable in a few sentences.** In the brief record: visual job; one chosen medium and why; actual assets versus stand-ins; asset IDs/source/license/permission and visible disclosures; desktop/mobile focal crop; missing images before launch. In autonomous preview mode answer this from verified research, not fictional business facts. Keep the page and the assets note in agreement: every image, illustration and font used is listed once with source and rights, the note lists nothing unused, and each stand-in's near-image label (readable at phone size, `build-standards.md` first-pass check 4) matches the note.
6. **Full client sites: check variety at portfolio level** from the ledger (`better-every-time.md`); no new renders or rankers. Preview mode skips this; the medium follows the visual job in step 1.

These are decisions, not a fixed image count, style menu or quota. A restrained editorial photo layout can be more distinctive and useful than a complicated scene. Quiet space and accurate photography need not be covered in grain, masks, glows or animation to demonstrate craft.

Licensed stock and authorized actual images can be stored locally when their terms permit; verify the exact source, license, identity and attribution requirements. Inspect the local file, crops and load behavior under the target CSP. Network restrictions do not imply an SVG-only design rule. Preserve disclosures; never weaken CSP, buy assets or request third-party access merely to avoid a loading failure.

## 1. Choose photos as a set, not one at a time

A page of individually good photos looks like a stock folder. A set looks like a photographer shot it.

- **One light.** Same quality and direction (soft window light from the left; hard midday sun; warm tungsten). Reject the odd one out, even if it is the best on its own.
- **One angle family.** Mostly overhead, or mostly eye-level three-quarter, or mostly macro. A page that jumps from drone to macro to flat-lay reads as unrelated.
- **One palette.** Pull the 3 to 5 dominant colours from the set and make them the site's palette (`aesthetics.md` §1). Reject a photo that fights it, or grade it into line (§4).
- **One depth of field and one texture of surface** (shallow and creamy, or sharp and graphic).
- **Same subject distance for like things.** All the pies at the same scale and angle if they will swap in one frame (§7).
- **Count:** use the number the content needs. One strong authentic image is better than padding the page with unrelated stand-ins.

### Finding matching sets

1. **Prefer the client's own photos**, even imperfect, treated with the concept (§4). Real photos of the real place and food beat stock every time, and stock must never be passed off as the client's work.
2. **Stock collections and photographers, not single searches.** On Unsplash and Pexels, find one photographer or one collection whose work matches the subject, then pull the whole set from that one person or collection. Their light, lens and edit are already consistent. A collection page ("pies", "florals, studio light") is a faster start than a keyword search.
3. **Search by the look, not only the subject:** "overhead flat lay warm window light", "studio backdrop single stem", "macro texture", "hands working".
4. **Check licences** and keep a credits list (photographer, source, licence) for the project; attribute where the licence asks.
5. **Download large** (the crop needs headroom), keep the originals, and record which photos are stock in the brief's assets list. In the report, mark every stock image as a placeholder to be replaced by the client's own.
6. **For selection swaps** (a menu of pies, a list of services) all the photos must come from the same shoot or collection and share the framing (§7).

When no photo set exists, say so, and choose a different hero (a drawn or rendered object, a type poster) rather than patching with mismatched images.

## 2. Crop and shape from the concept

The crop is a design decision, not a fit.

- **Crop with intent.** Cut into the subject where the concept says so: the crust, the petal, the weld, the face. Hold the focal point at a deliberate position (a third, an edge, dead centre only when symmetry is the idea).
- **Masks from the world.** Shape the photograph with the concept's own form: an arch for a doorway, a circle for a plate, a tall slot for a window, a torn edge, a wave, a notch, a single diagonal cut. Use `clip-path` or an SVG mask (`techniques.md` §9). Rectangles are allowed, including an orderly photographic portfolio when that best supports inspection.
- **Cut-outs.** Isolate the product from its background (a loaf, a bouquet, a mug) and let it overlap type, sections or other images. Use a transparent PNG/WebP or an SVG/CSS mask. A cut-out with a believable contact shadow lifts a page above stock.
- **Scale contrast.** One photograph huge and several small, never six equal ones. A tiny detail beside a full-bleed image says "craft".
- **Full-bleed moments.** Use an edge-to-edge photograph when its scale serves the subject. It is optional, not a per-page quota.
- **Overlap with type.** Headline over the photograph's quiet area, or type behind a cut-out subject and in front of its background, so letters pass in front of and behind the object (`craft.md` §2).
- **Frames that are not boxes.** Overlapping prints with real shadows, a photo cropped by the section edge, a strip film, a window cut in a colour block.
- **Purposeful galleries.** An orderly grid can help compare real work. Avoid repetitive filler; choose uniform or varied proportions for the browsing task, not to satisfy a universal anti-grid rule.
- **Aspect families.** Pick two or three ratios for the site (for instance tall 4:5, wide 16:9, a square used rarely) and use them with intent. Avoid the default square.

## 3. Sequences and composition

- **A sequence tells a story:** wide establishing, medium working, close detail, then the finished thing. Run it down the page as a cadence, not a pile.
- **Alternate scale and direction.** Subjects look into the page, not off it; a left-facing subject sits on the right.
- **Rhythm of density:** a dense collage section, then a single huge photo, then a quiet text moment.
- **Captions are content:** the dish name and price, the arrangement name, the job location. Never "Image 3".

## 4. One grade for the whole set

Photos from different sources need a single treatment so the page feels shot together.

- **Match white balance and contrast** (warm, neutral or cool) across the set. If the palette is warm, push the set slightly warm.
- **Choose one finish:** natural, a soft matte fade, a gentle duotone, a film grain. Apply the same to all (CSS `filter`, an SVG filter, or bake it into the files).
- **Never over-process.** The photograph of food looks like food; the grade is felt, not seen.
- **Duotone and multiply** are valid for headers and backgrounds (a photograph tinted into the palette behind type), never for product photos where accurate colour sells.
- **Shadow tint:** shadows and blacks lean toward the palette's darkest colour, not neutral black.

## 5. Respond to the interface

Photographs on a page where nothing changes are posters. Where it matters, they respond:

- **Selection swaps the photograph** (§7 and `techniques.md` §9): choose a pie, a service, a bouquet, a colour, and the main picture crossfades or slides to that item. This is the most important rule on a menu, a shop or a service list.
- **Hover and focus reveal:** hover a menu line to bring up its photo beside the cursor; focus shows it as well (keyboard), and on touch a tap does.
- **Scroll changes the crop:** a photograph that pans, scales or wipes with scroll progress, with transform only.
- **Parallax with discipline:** small depth shifts between a cut-out and its background, never travel that loses the subject.
- **Pointer gives depth:** a gentle tilt or shift on a cut-out, driven by a spring (`techniques.md` §7). Off on touch and reduced motion.
- **State changes the photo:** open or closed, day or evening, empty or full tray, if you have honest photographs for each.

## 6. Technical floor

- Real `<img>` (or `<picture>`) with `alt` describing the subject, width and height set, `srcset`/`sizes`, `loading="lazy"` below the fold and `fetchpriority="high"` for the hero. Backgrounds hold decoration only.
- Modern formats (AVIF/WebP) with a JPEG fallback; hero under about 200 KB at its display size where possible; keep the first frame under the performance budget (`build-standards.md`).
- Reserve space to avoid layout shift. Preload the images a selection will swap in (§7), so a click never shows a blank frame.
- Text over photographs keeps AA contrast, using a tinted gradient scrim or a quiet crop. Check at every width, since the crop changes.
- `object-position` set per breakpoint so the subject survives the phone crop.

## 7. Photo sets for selections

When the interface picks one thing from many (pies, services, bouquets, rooms, finishes):

- Shoot or source **every item the same way**: same angle, distance, light and background, so they swap without the frame jumping.
- The swap changes the **photo, the name, the price and the description together**, from one data object (`techniques.md` §9).
- Pre-load them all; crossfade in 200 to 350 ms, with the old image fading as the new one rises (a small scale or shift), never a blank flash.
- Reduced motion: an instant swap, nothing else.

## 8. Failures to check for

- Square stock photos in a three-up grid.
- A photo that has nothing to do with the section beside it (generic bread beside the menu of pies).
- A hero photograph under a headline-subline-button cluster (the formula, see `hero.md`).
- Mixed sets: warm flat-lay beside a cool wide shot beside a black-and-white one.
- A cut-out with no shadow floating on the page.
- Decorative photos where a diagram or the real thing would sell better.
- Text unreadable on a bright part of the picture on mobile.
- A selection list whose picture does not change.

