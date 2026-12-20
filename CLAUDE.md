# Durlin: websites, brand and marketing

Handoff from a Claude app chat (Nov–Dec 2026). Claude Code reads this file automatically when started in this folder.

## The company
- **Durlin** is a software and creative studio. Tagline under the logo: "Software and Creative Studio".
- Co-founders: Aamir Salam (Co-founder and Staff Platform Engineer, Kochi; runs most of it), Nikhil Kumar (AI software engineer, UK) and Bobby George (creative and media, Bangalore, on demand).
- Domain: **durlin.app** (not bought yet). Instagram: **@durlinhq**. WhatsApp: **+91 99951 10466** (wa.me/919995110466). Planned mailbox: hello@durlin.app.
- Brand colours: cobalt `#2f49ad`, coral `#e8633c`. Logo: "Layered D", three stacked bands with a coral middle band (`brand/durlin-logo.svg`).
- Client services, in site copy: Websites, Business automation, AI agents for business, App development, Marketing, Creative and media.

## Products
- **Pulse BI**: business intelligence dashboard. Includes **Ask Pulse**, a question-answering agent on the web or WhatsApp that runs on a local LLM ("why are sales down this month?").
- **ClassHQ**: academy management (attendance, fees, WhatsApp reminders). In use at a dance academy in Kerala. Never name that academy or its students. Local competitor: CoFee.
- **Aisle**: customer-facing WhatsApp assistant that answers from a shop's catalogue and policies.
- **Omni**: motion design toolkit for After Effects, sold on Gumroad. Removed from the studio site; still on the products site.
- Demo data only: Cedar Home Store (Pulse BI, Aisle), Star Academy (ClassHQ).

## Writing rules (full brief: `marketing/product-marketing-durlin.md`, v4)
- Plain, confident, calm. Short sentences. No hype words ("revolutionary", "seamless", "cutting-edge"). Few exclamation marks.
- No tool or vendor names for services (no AWS, Terraform). Say "creative and media", not "motion". Exception: "Omni, for After Effects".
- No invented numbers, metrics or testimonials. There are none yet.

## Folders
| Folder | What it is |
|---|---|
| `studio-site/` | Main site, neo-brutalist, playful and retro-modern. **Aamir's top choice.** Edit `page.html`, run `./build.sh` to make `index.html`. `worst.html` is a dev-only worst-case data toggle page. |
| `products-site/` | Separate standard modern products site (Pulse BI, Ask Pulse, ClassHQ, Aisle, Omni tabs; before/after; requirements table; FAQ). Edit `page.html`, `tokens.css` and `base.css`, then run `./build.sh`. |
| `marketing/` | Product marketing brief v4 (positioning, voice, learnings, changelog). |
| `brand/` | Logo SVG and the WhatsApp forward image (`card.html` renders it at 1080×1350). |
| `screenshots/` | Screenshots Aamir shared in the chat, date-prefixed: Pulse BI, ClassHQ and Aisle app screens and feedback on site drafts. |
| `site.json` + `build.py` | Each site has its own path: `/site1` studio-site, `/site2` products-site, `/site3` products-site-v2, `/site4` tech-site (all noindex). `"home"` picks the key shown at `/`; `"products"` picks where `/products` redirects (the studio site's "Product details" link). Old `/preview/...` links redirect to the new paths. `python build.py` writes `dist/` (git-ignored). |
| `products-site-v2/` | Dark-hero products site made in Claude Code (see its BRIEF.md). |
| `tech-site/` | Site 4 (Dec 2026): the printed business card opened up, in the card's navy `#252A43`, coral `#F07A55` and cream, Space Grotesk and Manrope (every "&" in Archivo). Card-split hero (concept A, chosen 19 Dec 2026 over the centred concept B): navy panel with headline and actions, cream side with a tab switcher (Pulse BI, ClassHQ, Aisle, Services); services section matches the main site (tags and a "Not sure what you need?" card); contact section repeats the card back with the real @durlinhq QR code (`qr-path.txt`, made with segno). Edit `page.html`, run `./build.sh`. Published at `/site4`. |
| `engineering-site/` | Site 5 (20 Dec 2026): homepage built on the studio site's style. Leads with AI agent implementation and LLM solutions, then data and analytics, cloud and platform engineering, support and operations; "We fit into your team"; founder cards (Aamir's keeps the live "Platform engineering" wording); a short products strip linking to Site 6. No mention of Kerala. Hero deck shows sample agent, dashboard and document-assistant cards. Edit `page.html`, run `./build.sh`. Published at `/site5`; make it the homepage by setting `"home": "site5"`, and change its `/site6/` links to `/products/` at the same time. |
| `engineering-products/` | Site 6 (20 Dec 2026): the products page for Site 5. One section each for Pulse BI (with Ask Pulse), ClassHQ and Aisle (tap-to-try WhatsApp chat), then client work and a demo request. Links home to `/site5/`. Published at `/site6`; when Site 5 goes live, set `"products": "site6"` and change its `/site5/` links to `/`. |
| `archive/` | Earlier site drafts (durlin, durlin-desk, durlin-pro, strata, triostack). Reference only. |

Build scripts need only Python 3. Each `index.html` is a single file with fonts inlined; images sit in `img/`.

## Design conventions used
- Hallmark rules: colours only from tokens, a visible focus ring on every control, reduced motion handled, no eyebrow labels or tracked caps, about 80 words per screen at most.
- Motion follows Emil Kowalski's rules: animate transform and opacity only, custom ease-out curves, hover effects only behind `(hover: hover) and (pointer: fine)`, press scale 0.97–0.98, reduced motion fades instead of moving.
- Studio site: the hero card hover and click interactions must stay. Aamir noticed once when they were removed.
- Products site, latest round: section padding 108px (88px failed the words-per-screen check), FAQ head spans 5 columns, Aisle panel has a catalogue card beside the phone, product panels have `min-height: 600px` on desktop.

## Hosting plan (agreed, not done)
1. ~~Buy durlin.app~~ Done 10 Dec 2026 on Cloudflare Registrar.
2. Cloudflare Workers (static assets) from GitHub repo `aamirsalam/durlin-site`: build command `python3 build.py`, deploy `npx wrangler deploy` (`wrangler.jsonc`). Push to main = live. Switch designs by editing `site.json`.
3. Email: Cloudflare Email Routing sends hello@ to Gmail; Gmail's "Send mail as" sends through Resend SMTP. Add SPF, DKIM and DMARC.
4. Later: contact form on Workers. Pulse BI's LLM needs its own server.

## Open items
- Products site FAQ "Who sets it up?": Aamir hasn't confirmed the answer is true.
- Before going live: add durlin.app to the WhatsApp forward card, share image and meta tags, `_redirects`, security headers.
- Aisle's product name was still being chosen at one point. Confirm it's final.
