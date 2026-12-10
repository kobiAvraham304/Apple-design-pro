# Studio toolkit — portable core, optional executable tools
Use Creative Intelligence for intent/divergence before toolkit examples. All visual sample tokens and components are fixtures, not defaults. Inventory authorized routes, layouts, state, theme, roles and actual critical paths; record skipped scope. Preserve real data. Adopt existing design contract and project identity; for broad redesign evaluate three structural candidates. Use assets/design-dna.json only as a schema-compatible contrast fixture, replace all visual values with the chosen project values. Save a project contract only when authorized. `python tools/dna.py path/to/contract.json` validates structure and two opaque text/surface colors, not rendered contrast. Use layout-intelligence.md for anti-template review. Simulated journeys are hypotheses, not user research.

## Optional local audit
Python 3.9+ and optional Playwright Chromium. Inspect code and install only with permission. From skill directory:
```sh
python -m pip install playwright
python -m playwright install chromium
python tools/audit.py --url http://127.0.0.1:3000/ --url http://127.0.0.1:3000/settings --width 390 --width 1280 --out before.json
python tools/audit.py --url http://127.0.0.1:3000/ --url http://127.0.0.1:3000/settings --width 390 --width 1280 --baseline before.json --out after.json
```
Same explicit loopback route order/origin, viewport and theme for comparisons; `--theme dark`, optional `--chromium`. Exit 0 no heuristic findings, 1 findings, 2 invalid/incomplete scan. Report route order/hash, viewport, direction, structural element paths/sizes; never use tokenized URLs or publish private reports. No login, crawl, clicks, screenshots or page text. Network filter best effort, not sandbox. Browser may block local navigation. Checks: overflow, apparent missing names, missing alt, 44px touch-target suggestions (not WCAG compliance criterion), error counts. Actual keyboard, contrast, screen reader, auth, cross-browser, performance and real critical flow tests remain separate. No invented results.

## Examples and test tools
`assets/components.css`, `assets/demo.html` and `assets/craft-example.html` are legacy scoped component/behavior fixtures, not aesthetic defaults. Do not load before independent composition selection. Adapt actual primitive contracts, don't copy whole CSS or palette; native use native controls. See example-atlas.md for structurally varied examples. `python -m unittest discover -s tests -v` runs unit/optional browser fixtures; set `ADP_CHROMIUM` for existing browser. Tests use inline content. See benchmark.md for paired ratings and visual_diff.py for local pixel comparison. `tools/fingerprint.py` compares declared structural evidence only, not screenshots or aesthetics. Real project regression and live local HTTP require actual access. Apply quality.md and evaluation.md; distinguish measured checks, heuristics and subjective critique.
