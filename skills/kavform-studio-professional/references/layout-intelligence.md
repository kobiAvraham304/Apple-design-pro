# Layout intelligence and anti-template review
Choose topology by task, not industry. First map what must be visible simultaneously, what changes frequently, what is sequential, what is a comparison, and what must persist on navigation. Derive DOM reading order first; visual rearrangement must not break focus or meaning.

| Candidate topology | Why / tradeoff | Mobile adaptation |
|---|---|---|
| Task runway / focused command | High frequency single action; secondary context compact | Stacked task then supporting context |
| Master–detail | Inspect/compare many objects without losing selection; two panes cost width | List to detail with back/selection restored |
| Workbench / canvas + contextual inspector | Manipulate a primary object; avoid UI chrome taking canvas | Contextual sheet, keyboard alternative to drag |
| Timeline / schedule matrix | Time and overlaps matter; explicit scale, labels and conflicts | Agenda grouped by time; no hidden events |
| Ledger / continuous information surface | Dense precise scan and compare; separators instead of nested panels | Meaningful columns, accessible overflow or detail |
| Editorial / asymmetric spine | Narrative, discovery, mixed visual mass | Reading order and focal crop authored separately |
| Map / spatial / object navigation | Spatial relation or object is the task; orientation and alternative list | Direct list/search and accessible controls |
| Layered / contextual navigation | Switch modes around selection; show persistent context and escape | Bounded sheets, ordinary links/back |
| Dynamic modules | Independent variable-size content or configurable workspace | Respect priority, not masonry that breaks reading order |
| Journey / sequential flow | Consequential decisions or instruction; explicit progress and recovery | Visible current step, back, totals and entered values |
Use combinations intentionally. Charts: choose aligned bars/dots for comparison, line for time, distribution for variation, matrix for intersections, text/table for exact values. Label units, time, source, denominator, uncertainty; do not fabricate deltas or flatten negative values. Color cannot be sole signal.

## Anti-generic evidence pass
Inspect repeated sidebars, equal cards, bento, KPI tiles, giant rounded surfaces, pills, purple/blue gradients, uniform gray/white backgrounds, nested glass, decorative icons, generic charts, fade/slide repetition, standard hero/features/testimonials CTA, demo-copy structures. For each observed repetition ask: does this solve a specific user task or brand need? Is another topology more direct? Is it needed for same-product consistency? Record location, purpose, alternative and decision. Retain justified patterns; change topology before decoration when radical. Do not replace all cards with grids of borderless clones or force asymmetry. If all concepts share navigation, content order and region distribution, redraw at least one around a genuinely different action path. Reject novelty that hurts legibility, accessibility, familiar semantics, cost or risk.

Examples are evidence of methods only: do not copy their CSS, colors, brand, grid or component tree unless explicitly asked to implement that example. Start from product brief and independent candidates; inspect examples only after selection or to resolve a specific craft problem. See `example-atlas.md` for counterexamples and tradeoffs.
