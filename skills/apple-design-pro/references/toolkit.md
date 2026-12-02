# 3.0 Studio toolkit — portable core, optional executable tools

Use this reference for system-wide redesign, quality scanning, Design DNA, ready-made web primitives and before/after verification. All 2.0 references still apply. The skill works without Python, browser access or another plugin. Never promise that packaged scripts execute in a chat-only host. Treat tools as optional, inspect their source first, and run only with authorization on a trusted test environment with no personal data or secrets.

## Inventory, Design DNA and anti-generic review
1. Enumerate authorized routes, shared layouts, theme tokens, responsive navigation, recurring components and user roles. Group screens by user task. List the inspected scope and skipped routes; do not claim to have scanned an entire application from a sample.
2. Reuse the existing design contract or adapt [Design DNA](../assets/design-dna.json) to the real product. Save in the target repository only with permission, not as global memory. Validate with `python tools/dna.py path/to/contract.json` from the skill folder. Keep deliberate page exceptions, no duplication of an existing token system. Check semantic contrast in actual rendered states; the validator checks only two opaque colors.
3. Look for observable generic design symptoms: interchangeable layout, decorative badges, repeated card wrappers, weak action hierarchy, nonfunctional controls, oversaturated accent, uninformative placeholders. Map each to specific task impact and a proposed change. Do not classify AI authorship from aesthetics. Test two distinct compositions when redesign scope warrants it; retain existing brand otherwise.
4. Walk through representative new and frequent user tasks; optionally include role-specific, keyboard-only and mobile users. Record starting context, action, expected response, friction and failure recovery. These are hypothesized journeys, not research with real users. Never use fictional data to replace live systems.

## Optional browser audit
Requirements: Python 3.9+ and Playwright for Python with Chromium installed. The scripts are local tools, not a hosted service. Inspect source and install dependencies only with the user's permission. From the skill directory:

```sh
python -m pip install playwright
python -m playwright install chromium
python tools/audit.py --url http://127.0.0.1:3000/ --url http://127.0.0.1:3000/settings --width 390 --width 1280 --out before.json
python tools/audit.py --url http://127.0.0.1:3000/ --url http://127.0.0.1:3000/settings --width 390 --width 1280 --baseline before.json --out after.json
```

Supply explicit loopback routes in identical order, origin, viewport and theme for comparable reports; repeat with `--theme dark` if supported. Optional `--chromium` specifies an existing executable. Exit 0 means no findings from the four heuristic checks, 1 means findings, 2 means failed/incomplete scan or invalid arguments. Inspect findings individually. The report records route order/hash, viewport, document direction, structural element paths and sizes, not labels or page content; do not publish reports containing private URLs or sensitive project details. Never supply URLs containing tokens. The script does not log in, crawl, take screenshots or click; network filtering is best effort, not a sandbox. Browser navigation may be blocked in a hosted agent, and remote integrations are not covered. Do not bypass restrictions. For a comparison with no baseline, report first scan only. Moving nodes may change finding identity; verify manually.

Four automated heuristic checks: document overflow; missing apparent accessible names; image alt attributes; touch target suggestions (44 CSS px, not a WCAG compliance criterion). Page exception/error counts support triage. These do not replace contrast, focus, keyboard, accessibility tree, real device, auth, cross-browser and functional checks. Use existing browser tools for the real interactions and screenshots where supported; compare actual before/after with stable viewport and fixture. Repair high impact findings and rerun the affected scope. Avoid endless rework or claims of certification.

## Reusable web examples
[components.css](../assets/components.css) contains scoped semantic tokens, layout/grid, material toolbar, buttons, avatar, KPI, table, input and native dialog styles. [demo.html](../assets/demo.html) demonstrates Hebrew RTL, light/dark, responsive layout and real local dialog save/cancel with focus restoration. It is a fixture with synthetic values, not an app or backend. Open it with the adjacent CSS, inspect and adapt primitives to the actual stack, existing design tokens and component contracts; do not copy a full dashboard blindly. No native Apple assets or APIs. For React use existing components and state patterns; for SwiftUI use native equivalents instead of CSS. Verify actual visual contrast over backgrounds.

## Verification
`python -m unittest discover -s tests -v` runs the unit tests and optional browser fixture tests (skip when Chromium/Playwright is absent). For a specific installed browser set `ADP_CHROMIUM` to its executable path. Browser fixtures use inline HTML, not a live server. Record actual output and unresolved checks. Full local URL navigation and real project regression require a runnable environment. Continue using the 2.0 evaluation gates and clearly distinguish heuristics, manual assessment and measured evidence.
