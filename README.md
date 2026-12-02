# Apple Design Pro 4.0 — Creative Craft & Engineering

An independent UI/UX design and frontend engineering skill for Codex and compatible agent-skill hosts. Not affiliated with Apple. The established technical name remains for compatibility; see commercial readiness before commercial distribution.

**4.0.0** adds an original creative direction and optical craft system, product-specific playbooks, interaction design, reference analysis, structured design review, a controlled benchmark kit and optional visual comparison. It retains all v3 toolkit files and the conversational core.

## Install or update
Copy into Codex:

```text
Install or update Apple Design Pro from https://github.com/kobiAvraham304/Apple-design-pro. Inspect the repository and copy the complete skills/apple-design-pro directory including references, assets, benchmarks, tools and tests into the supported personal skills location for this Codex environment. Preserve unrelated skills and project files. Verify discovery and report the installed path. Do not install optional dependencies or run scripts without my permission.
```

Alternatively, using the third-party skills CLI:

```sh
npx skills add https://github.com/kobiAvraham304/Apple-design-pro --skill apple-design-pro
```

[Download ZIP](https://github.com/kobiAvraham304/Apple-design-pro/archive/refs/heads/main.zip). This is a portable skill, not a ChatGPT account-plugin installer.

## What it does

- Creative direction: choose among six purpose-driven profiles; compare compositions instead of just recoloring a template.
- Optical craft: hierarchy, layout, typography, color, geometry, density, Hebrew RTL and responsive behavior.
- Ten product playbooks: dashboards, tables, consumer mobile, commerce, checkout, finance, docs, editors, marketing, onboarding/settings.
- Reference intelligence: extract transferable principles without copying branding or paid resources.
- Motion craft and design jury: structured review with evidence, accessibility, functional gates and repair.
- Design DNA, scoped reusable CSS, local audit and before/after reports from v3.
- [Relay example](skills/apple-design-pro/assets/craft-example.html): original interactive operational specimen using synthetic data and local in-memory state.
- [Benchmark](skills/apple-design-pro/references/benchmark.md): ten evaluation briefs, rating template, paired-rating validator and optional RGB image comparison. These are tools to run an experiment, not published benchmark results.

## Run optional toolkit
From `skills/apple-design-pro`, with Python 3.9+:

```sh
python tools/dna.py assets/design-dna.json
python -m unittest discover -s tests -v
```

To enable optional browser tests, install Playwright and Chromium in an approved environment:
```sh
python -m pip install playwright
python -m playwright install chromium
python tools/audit.py --url http://127.0.0.1:3000/ --width 390 --width 1280 --out before.json
python tools/audit.py --url http://127.0.0.1:3000/ --width 390 --width 1280 --baseline before.json --out after.json
```

For visual comparison, optionally install Pillow:
```sh
python -m pip install pillow
python tools/visual_diff.py before.png after.png --out diff.png
```

For benchmark aggregation, populate a copy of `benchmarks/ratings-template.json` with complete paired human or explicitly heuristic ratings following the benchmark reference:
```sh
python tools/benchmark.py ratings.json
```
Open the two HTML specimens locally. The audit is a heuristic, not WCAG certification; the image comparison is a pixel-change signal, not design judging. Never use private or production data in test fixtures. Tools require compatible execution access; the conversational core works without them.

## Verification

21 unittest cases passed in the authoring environment, including v3's browser fixtures and v4's responsive/filter/review/reopen example at four widths in light and dark themes, paired benchmark validation and image comparison tests. 30 manual acceptance scenarios and 10 benchmark briefs are specified, not executed model evaluations. Full local HTTP navigation, live customer applications, Safari/iPhone and Codex installation remain unverified. No benchmark win or commercial conversion claim is made.

## עברית
גרסה 4.0 מתמקדת באיכות העיצוב עצמה: כיוון אמנותי, היררכיה, טיפוגרפיה, התאמה למוצר, תנועה, ביקורת עיצוב וערכת השוואה. הליבה פועלת כהנחיות ללא טרמינל; כלי בדיקה דורשים סביבת הרצה מתאימה. להורדה לחצו Download ZIP או העתיקו את הוראת ההתקנה ל-Codex.

## Sources, rights and commercial readiness
See [source register](skills/apple-design-pro/references/sources.md) and [commercial readiness](skills/apple-design-pro/references/commercial.md). Original synthesis and original toolkit examples, no upstream paid content or proprietary assets bundled. Publicly downloadable; no blanket open-source license is asserted pending rights review. No paid marketplace listing or commercial trademark clearance is claimed.
