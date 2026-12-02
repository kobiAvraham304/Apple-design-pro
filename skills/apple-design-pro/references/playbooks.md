# Product playbooks: task-specific visual decisions
Choose only the relevant sections; preserve existing domain rules and APIs. These are starting compositions, not templates to clone.

| Surface | Primary composition | Required details | Avoid |
|---|---|---|---|
| Operational dashboard | Decision header, exception queue, trends in context, drilldown | Period, target, units, freshness, scope, filters, real empty/error and role states | Every metric in equal cards; invented growth |
| Data table | Stable header and actions; aligned columns; density choice | Sorting state, selected count, column labels, pagination, exact numeric values, horizontal scroll with discoverable key column | Tiny controls, hiding critical data on mobile |
| Consumer mobile | Main task above secondary content; adaptive navigation | Thumb-accessible action, interruption recovery, persistent context, keyboard/safe areas | Desktop squeezed down, gesture-only action |
| Commerce discovery | Product-led images, comparison and filters; price and availability close to item | Actual product attributes, variants, search and empty filters, meaningful imagery rights | Fake discounts, arbitrary urgency, fake ratings |
| Checkout | Sequential information with persistent order context | Total and fees before commitment, delivery, errors tied to fields, preserve inputs, clear final action | Hidden cost, surprise account requirements, duplicate fields |
| Finance | Explicit balances, current timestamp, exceptions and confirmation | Currency/period, signed values, actual vs pending, permissions, meaningful confirmation, safe recovery | Red/green alone, opaque effects on figures, hiding risks |
| Reading/docs | Heading-led, comfortable measure, sidebar where useful | Search, section context, responsive code/tables, anchors, keyboard | Full-page popups, unrelated marketing CTA |
| Creative/editor | Canvas/content first; contextual tools, stable inspector | Undo/redo if supported, current selection, keyboard access, save status, recovery | Toolbars that obscure content, fake editing controls |
| Marketing | Product proposition and credible proof, then detail and CTA | Brand visible early, factual content, licensed assets, mobile reading and fast loading | Generic SaaS collage, fake social proof, empty taglines |
| Onboarding/settings | Outcome first, small grouped decisions | Skip optional steps, explain consequences, preserve input, save feedback, privacy | Forced irrelevant choices, hidden opt-out |

For high-frequency tasks, prioritize speed and stable placement over novelty; provide shortcuts as supplements. For occasional complex tasks, prioritize orientation, examples and recovery. For charts choose comparison, trend or composition based on the question; include precise values and accessible alternative. Use real content, never claim user research was conducted. For commerce learn from public Baymard articles but do not claim conversion gains without product-specific data. For enterprise learn from established design systems without copying brand assets.
