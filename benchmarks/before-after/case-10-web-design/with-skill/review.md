# Review: landing page plan

Three items block the build, three need a decision, and two are fine with a condition.

## Blockers

**The hamburger on desktop.** Hiding the main navigation behind a click costs a click and hides the
information architecture from the user who is deciding whether to trust the page. Keep the nav
visible on desktop and reserve the hamburger for the narrow layout, where space actually forces it.

**Dark mode by inverting the palette.** An inversion produces muddy greys, glowing shadows, and
images that look radioactive. Define a token set per theme and check contrast in both: 4.5:1 for body
text, 3:1 for large text and UI edges. Never derive one theme from the other.

**The display font for body copy.** A display face at 16px is hard to read and expensive. Use it for
headings only, subset it to the characters used, preload the file, and set `font-display: swap` so
text is readable before the font arrives.

## Needs a decision

**Motion on every section.** Entrance animation on every block turns motion into noise and makes the
page feel slower than it is. Keep one focal transition that explains a change of state, and honour
`prefers-reduced-motion` by dropping movement while keeping opacity and colour feedback.

**The modal form.** A modal is right for a short, interruptive task with a clear cancel. A quote
request with four fields is not that: put it inline, or use `<dialog>` so focus is trapped while it
is open, Escape closes it, and focus returns to the trigger on close.

**The carousel.** Auto-advancing content without a pause control fails WCAG 2.2.2 and nobody reads
slide three. If it stays, add a visible pause, stop it on hover and focus, and never auto-advance
faster than 5 seconds.

## Fine as planned

**The hero and the spacing.** Both are taste, and taste is the client's. Judge them on the rendered
page at 360, 768 and 1280 px, not in the abstract.

**The bolder button.** A stronger accent is fine as long as the label keeps 4.5:1 against it, and the
focus ring stays visible in both themes.

## What to check before this ships

- LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less on a mid-range phone profile. The display
  font and the hero image are the two things most likely to break that budget.
- Keyboard pass: every control reachable, visible focus, no traps, the modal returns focus.
- Both themes screenshotted at three widths and compared, not each on its own.
