# Products site v2: design brief

The style of the reference screenshot (dark hero with soft blobs, rounded geometric headline, coral pill buttons, an illustration on the right), in Durlin colours, for all products together.

- **Audience:** owners of small shops and academies, mostly on phones. One action: book a demo on WhatsApp.
- **Sections:** nav · hero (headline, lead, two pills, "Play the tour", line figure) · products (Pulse BI with Ask Pulse, ClassHQ, Aisle, Omni strip) · before and after · what you need · questions · closing band · footer.
- **No accounts, so no "Sign in" or "Sign up".** That spot in the nav holds "WhatsApp us" and a coral "Book A Demo" pill. "Watch video" became "Play the tour", which plays the hero figure, because there is no video.

## Tokens
| Token | Value | Use |
|---|---|---|
| navy-900 | #121a3f | hero and closing band ground |
| navy-800 | #1a2552 | far blob |
| navy-700 | #22306f | near blob, figure plate, secondary pill |
| cobalt | #2f49ad | links and focus on light |
| coral | #e8633c | primary pill (ink text: 5.4:1), figure highlight, focus on dark |
| paper / paper-2 / card | #f7f5f0 / #efece4 / #ffffff | light sections |
| ink / ink-2 | #161a2c / #4a5068 | text on light |
| on-dark / on-dark-2 | #f5f3ee / #c3c9e3 | text on navy |
| line | #e2ded4 | rules, card borders |

## Type
- Poppins 700 for the display headline, Poppins 600 for other headings, buttons and nav. Instrument Sans 400 to 600 for body text.
- Scale: display clamp(2.5rem → 4.25rem), h2 clamp(1.9rem → 2.75rem), h3 1.375rem, lead 1.1875rem, body 1.0625rem, small 0.875rem.
- Title case only for the hero headline and the buttons, as in the reference. Everything else is sentence case.

## Space and shape
- Spacing 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128. Container 1200px, gutter 24px (mobile 20px).
- Radius: pill 999px, card 20px, screenshot 14px.

## Components
- Pill button (primary coral, secondary navy-700 on dark, outline on light); press scale 0.97, hover lift only on fine pointers.
- Nav dropdown (disclosure button, Esc closes, scales from its trigger); mobile menu panel.
- Product row (text, ticks, screenshot pair), before/after pair, requirements table, FAQ (details), closing band.
- Hero screens: a laptop frame with the Pulse BI dashboard, phones with ClassHQ and Aisle; each links to its product section. Replaced the Hairline line figure on 2026-12-10 (old files moved to `archive/products-site-v2-hairline/`).
- Services band (navy): Websites, Business automation, AI agents for business, App development, in the studio site's wording.

## Motion (Dec 2026)
Medium intensity, one idea per layer. Content is never hidden without JavaScript. Reveals replay each time an element comes up from below, and reset only once it is fully below the viewport.
- **Hero, on load:** the headline, lead, buttons, tour link and proof rise 16px in sequence, 70ms apart, over 640ms. The figure settles from 0.96 scale over 900ms.
- **On scroll, once:**
  - section heads, product text, before/after cards, questions and the closing band rise 20px, 70ms apart, over 600ms (`cubic-bezier(0.22, 1, 0.36, 1)`);
  - each product's main screenshot is wiped in top to bottom (clip-path, 800ms, `cubic-bezier(0.77, 0, 0.175, 1)`), and the phone follows 220ms later from 32px below.
- **Scroll-linked (CSS scroll timelines, where supported):** a 2px coral progress line under the nav; the hero blobs, the disc and the two phones drift at different speeds; the closing band's blob sways sideways.
- **Reduced motion:** no movement and no wipes; reveals fade over 300ms; scroll-linked layers are off.
- Transform, opacity and clip-path only. Hover and press motion stays as it was.
- Anchor links scroll smoothly (not under reduced motion).

## Hero banners (Dec 2026)
- **Five slides in the navy hero:** Overview (the H1 and all three screens), Pulse BI, ClassHQ, Aisle and Services. Each has a title-case headline that names the product, one sentence, a demo or contact pill, a "See …" pill to its section, and its own screens.
- **Overview screens are links** to `#pulse`, `#classhq` and `#aisle`. Each product slide's visual also links to its section (mouse shortcut; the "See …" pill is the keyboard path).
- **Controls:** labelled tabs (Overview, Pulse BI, ClassHQ, Aisle, Services) with a coral fill line showing the timer (10s on Overview, 7s on the rest), plus previous and next arrows (beside the banner from 1025px, where the hero widens its side padding below 1360px to fit them; in the top tab row on narrower screens) and a pause button. Below 1024px the tabs sit above the banners. Arrow keys move between tabs. Swipe works on touch.
- **Autoplay** pauses while the mouse is over the text or the tabs, while keyboard focus is in the hero and while the hero is off screen. It stops for good once you pick a tab, swipe or press pause. There is no autoplay under reduced motion.
- **Slide change:** crossfade with a 32px slide in the direction of travel, 500ms `cubic-bezier(0.23, 1, 0.32, 1)`. Hidden slides are `inert`.
- **Replaces** "Play the tour" and the "Point at a screen" read-out.
- **Headings:** one visually hidden H1 sits outside the rotation; banner headlines are H2s. The tabs stay hidden until the script runs.
