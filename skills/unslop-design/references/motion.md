# Motion: feedback, not decoration

AI-built pages either have no motion at all or fade every section in on scroll. High-end interfaces animate **state changes the user caused**. A practitioner list of "20 high-craft transitions AI won't do unless you ask" (Dec 2026) is a good catalogue; below each is rated for websites and landing pages.

Rules for every animation:
- Duration 120–250 ms for UI feedback, up to 400 ms for larger moves; ease-out for entering, ease-in for leaving, a light spring (`cubic-bezier(.34,1.56,.64,1)`) only for small playful details.
- Animate `transform` and `opacity` only (cheap for the GPU), never layout properties.
- Respect `prefers-reduced-motion: reduce`: replace movement with an instant change or a fade.
- No scroll-triggered reveals for content (it delays reading, hurts perceived speed, and some brand guidelines forbid it outright).

## Worth it on websites and landing pages

| Transition | Use | In `assets/motion.css/js` |
|---|---|---|
| **Success check** (the check draws itself) | form sent, item added | `.m-check` |
| **Error state shake** (one short shake + message) | invalid field, failed submit | `.m-shake` |
| **Number pop-in** (count up once when visible, tabular nums) | real stats, prices on a calculator | `data-count` |
| **Skeleton loader and reveal** | anything loaded async (reviews widget, calendar) | `.m-skeleton` |
| **Text state swaps** (button text cross-fades "Senden" → "Wird gesendet" → "Gesendet") | submit buttons | `data-swap` |
| **Toast open/close** | confirmations that don't need a page | `.m-toast` |
| **Dropdown that grows from its button** (transform-origin at the trigger) | menus, selects | `.m-pop` |
| **Learn-more hover** (arrow nudges 2–3 px) | text links with arrow only | `.m-more` |
| **Input clear with dissolve** | search fields | optional |

## Product/app UI, rarely on marketing pages

3D tilt on cards, gooey plus reveal, icon swaps, confetti burst, avatar group hover (neighbours lift), card stack hover, shimmer/organic shimmer text, like-button burst. Use them in product demos or when the product itself is playful; on a trades or practice landing page they distract from the form.

## Signs the motion is slop

- everything fades up on scroll
- hover lift on non-clickable cards
- infinite pulsing/glowing elements
- parallax on text
- durations > 500 ms for UI feedback
