> Technique library only. Creative Intelligence governs intent, divergence, identity and precedence; profiles and recipes are options, not default mappings. Use existing contracts for polish, not as an aesthetic veto on radical work.

# Optical craft and visual hierarchy
## Diagnose by observable symptom
| Symptom | Repair | Evidence |
|---|---|---|
| Everything feels equally important | Reduce contrast/size of secondary text, group related items, expose one decision | At normal and thumbnail scale the same primary region dominates |
| Too many nested cards | Remove wrappers that don't define a semantic group; use whitespace and dividers | Reading order and group boundaries remain understandable |
| Misaligned visual edges | Align text baselines and common content start; use optical correction sparingly | Inspect at normal and text-expanded widths |
| Generic accent on every element | Reserve accent for actions/selection, use semantic status colors | Selected vs default still distinguishable without color |
| Sterile or interchangeable UI | Use product-specific data, one functional motif and actual content hierarchy | User can tell what the product is for without logo |
| Dense but unreadable | Increase meaningful spacing between groups; align numbers, preserve labels | Narrow and enlarged text still expose core decisions |

## Precision workflow
1. Set semantic roles before arbitrary hex colors. Map canvas, base/elevated surface, separator, main/secondary text, action, selection, focus, danger, warning, success. Use deliberate dark values, not color inversion. Validate actual composited states. Web starting ranges: body 16px for reading; dense UI labels 13–14px only if legible; use existing system where present. Contrast and font scaling trump appearance.
2. Establish a rhythm: a small spacing scale with larger gaps between groups than within them. Example 4/8/12/16/24/32/48 CSS px, not mandatory. Use a common alignment spine, reserve full-bleed for subject-led content. Choose column widths by content and task. Let important numbers breathe; use tabular digits when comparing. Use `bdi` or directional isolation for mixed text and numeric identifiers.
3. Assign a typographic role to every text element. Page title, section title, body, label, metadata, number. Two or three hierarchy changes are generally enough within one component. Avoid all-caps/tracking on Hebrew and cramped line heights. Select compatible fonts that contain the required script; never bundle font files without rights. Distinctive typography comes from proportion, weight and rhythm, not a novelty font.
4. Geometry: choose radii by object scale and nesting, keep dense table edges quiet. Match icon apparent size and semantic meaning. Use shadow or surface boundary to express depth, not as ornament. Glass only for meaningful floating controls with solid fallback and tested contrast; never cover critical data with a blur. Native material and CSS approximation are distinct.
5. Compose for narrow widths before adding ornamental elements. Preserve order, information and action access; reorganize sidebars to disclosures where needed. Avoid fixed-height text boxes, hover-only affordances and arbitrary scaling. Test RTL including dates, email, mixed names, numbers and icons; mirror directional UI only, not logos/media or every chart axis.
6. Review actual appearance in light/dark, normal/zoom, 320–390px and wider where relevant. A screenshot can show composition and visible defects, not keyboard or performance. Explain the fix with an exact role, component or token and inspect after implementation.
