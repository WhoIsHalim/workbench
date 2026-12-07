---
name: web-design
description: >-
  Expert guidance for designing and building web interfaces: design direction, component and animation
  library selection, buttons and controls, motion and interaction patterns, responsive layout,
  accessibility, performance, and SEO integration. Use when creating or reshaping a page, component,
  landing page, dashboard, or design system, or when asked to make a UI look or feel better.
  Do NOT use for backend APIs and data models (backend), native mobile screens (mobile), or long-form editorial copy and voice (content-creation).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: []
---

# Web design

Use this skill to make decisions, not to restate basics. Start with the brief, pick the tools deliberately, build to a measured quality bar, and verify in a real browser.

## Workflow

1. **Brief (5 lines):** subject, audience and device, primary job of the page, brand and technical constraints, success metric (conversion, task time, LCP).
2. **Direction:** choose a visual point of view drawn from the subject's world. Write a token plan (color, type, space, shape, motion) and a rough layout. Reject any choice that would fit any similar product unchanged.
3. **Stack decision** using `references/component-and-ui-libraries.md`. Default to native HTML and CSS, add primitives only for complex widgets, add one animation library at most.
4. **Build** with the references below. Real content, not lorem ipsum.
5. **Verify:** render at 360, 768, 1280 px, light and dark, keyboard only, throttled network. Check against accessibility, performance, and SEO references. Fix and look again.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Reach for a component library first | Ships someone else's look and a dependency you now maintain | A large team with an existing design language to match |
| Animate everything on entry | Motion becomes noise, and the page feels slower than it is | One focal transition that explains a change of state |
| Custom display font everywhere | Costs bytes and layout shift for text nobody reads in that face | The typeface is the brand, subset, preloaded, `font-display: swap` |
| Hamburger menu on desktop | Hides navigation behind a click for no gain | Rarely used secondary navigation on a narrow layout |
| A modal for every form | Interrupts, traps focus badly, and breaks the back button | A short, interruptive task with a clear cancel |
| Dark mode by inverting colours | Produces muddy contrast and glowing shadows | Never; define tokens per theme and check contrast in both |

## Where to go for each decision

| Question | Reference |
|---|---|
| Which component, styling, form, table, chart, or icon library? Which native features are safe now? | `references/component-and-ui-libraries.md` |
| How to style and build buttons, toggles, loading states? | `references/buttons-and-controls.md` |
| Animation tool choice, view transitions, scroll effects, JS interaction patterns, motion performance | `references/motion-and-interaction.md` |
| Tokens, dark mode, layout toolkit, RTL and Arabic, the five screen states, forms | `references/design-system-and-layout.md` |
| Core Web Vitals, responsive images, fonts, cross-browser testing, SEO rendering strategy, metadata, structured data | `references/performance-seo-responsive.md` |
| Contrast, keyboard, focus, forms, media, target size | `references/accessibility-checklist.md` |

## Opinionated defaults

- Semantic HTML, then CSS, then JS. If a native element or CSS feature does the job, use it.
- Never hand-build comboboxes, menus, dialogs with focus traps, date pickers, or tabs. Use a primitive library.
- One focal point per screen. Spend visual boldness in one place and keep the rest quiet.
- Animate `transform` and `opacity`, keep durations under 350 ms for UI, always honor `prefers-reduced-motion`.
- Reserve space for everything that loads (images, embeds, fonts) to keep layout shift near zero.
- Ship the HTML that search engines and users need on first response.
- Write interface copy for the user's goal: verbs on buttons, errors that say how to fix.

## Signs of generic output

- Identical rounded cards for every section, soft grey shadows, gradient washes as decoration.
- One accented word in every headline, an uppercase eyebrow above every heading.
- Default font stack with default spacing and a stock hero.
- Animations on every element with the same fade-up.
- Hover-only affordances, outline removed with no replacement, color-only status.

## Definition of done

- Contrast, keyboard, and screen reader basics pass (`accessibility-checklist.md`).
- LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less on a mid-range phone profile.
- Works in current Chrome, Safari (iOS too), Firefox, Edge, with fallbacks for features marked "newly available".
- Titles, descriptions, canonical, structured data, and sitemap in place for indexable pages.
- Visual check done with screenshots at three widths in both themes.

## Scripts

- `scripts/visual_check.mjs`: screenshots at three widths in both themes, axe violations, lab LCP and CLS, and it fails on serious or critical findings.
  `node scripts/visual_check.mjs https://example.com ./shots`

## Regional reference

- `references/rtl-and-arabic-typography.md`: direction as a document property, logical properties, what mirrors, Arabic typography rules, mixed Arabic and Latin, and the RTL testing pass.
