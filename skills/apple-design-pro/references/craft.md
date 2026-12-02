# Optical craft: inspect real rendered interfaces
The following are practical starting heuristics, not Apple specifications. Existing brand, readability, accessibility and actual content determine values.

## Composition and rhythm
- Identify first, second and third information priorities. Reduce competitors to the primary task rather than just increasing its size. At thumbnail scale check dominant mass; at actual size check reading order and labels. Every region should have a reason, not a container by default.
- Establish a shared alignment spine for header, body, tables and actions. Group related elements using proximity; distinguish groups with larger spacing or a separator before adding borders. Choose a content-driven grid and preserve reading order when it collapses. Avoid equal-width columns when their tasks differ.
- Balance visual mass, not mathematical symmetry: dense data on one side may need a calm supporting region. Adjust icon/text optical alignment only after baseline and bounding boxes are correct. Never compensate with random offsets or negative margins that break on text scaling.
- Reserve full-bleed imagery for subject-led contexts. Crop to meaningful subject; use actual authorized product photos or original assets. Test focal cropping at different widths; ensure text contrast on each frame. No decorative hero for an operational app.

## Type and content
- Give each role a job: display (rare), page title, section, body, label, metadata, numeric data. Use a limited set of size/weight/line-height combinations; start with body 16px for web reading and adjust for context. Dense labels can be smaller only if readable. Avoid tiny low-contrast metadata. Use tabular digits for scanning comparable values, and locale-aware numeric and currency formatting.
- Calibrate line-height to size and script; larger short titles can use tighter lines, multi-line body needs comfortable leading. Aim for readable measure rather than rigid line length. Avoid automatic uppercase or tracking on Hebrew/Arabic; inspect real mixed-script strings with font fallback and bidi isolation. Test long labels, enlarged text, multi-line truncation alternatives and RTL/LTR.
- Microcopy: concise action verbs, visible units and conditions; remove filler subtitles, duplicate instructions, fabricated status and internal jargon. Errors identify the affected field and next action. Important information cannot depend on tooltip or placeholder alone.

## Color, material and geometry
- Define roles before hues: canvas, surface, elevated, text, muted text, border, focus, accent, danger, success, warning, selection. Distinguish interaction state without color alone. Test each relevant foreground/background pair, including hover, pressed, selected, focus and actual composited glass. Dark theme is a deliberate palette, not inversion.
- Reserve high saturation for meaningful selection or action. Accent is not a blanket fill. Use subtle surface contrast or separators for nested groups; keep depth levels few. In dark mode consider borders/surface tone instead of heavy shadows.
- Derive nested radii from geometry when applicable: inner corners may need a smaller radius by the inset; do not force identical rounding everywhere. For tables and dense tools prefer simpler boundaries. Check icon stroke, apparent size, baseline and semantic direction as a set; use the established icon library.
- Remove decoration only if it obscures hierarchy or identity. Gradients, cards, texture and expressive typography are permitted when they serve a distinct purpose and preserve readability. Never equate visual restraint with universal monochrome.

## Final craft pass
Inspect actual screen at normal zoom, narrow width and text expansion; optionally thumbnail or grayscale for hierarchy (not contrast certification). Examine repeated page headings, spacings, control placement, selected states, focal point, wrapping and empty states. Correct the top observable issues in coherent components; repeat checks. A high-quality mockup is not proof of working controls. Never claim measured improvement without comparable evidence.
