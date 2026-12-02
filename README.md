# Apple Design Pro 3.0 — Studio Toolkit

Independent Apple-inspired design and frontend engineering skill for Codex and compatible agent-skill hosts. Not affiliated with Apple.

**v3.0.0** adds executable local QA tools, a validated Design DNA contract, and reusable web primitives while preserving the portable v2 design workflows. No runtime is required for conversational design or screenshot audits.

## Install or update in Codex

Copy this prompt:

```text
Install or update Apple Design Pro from https://github.com/kobiAvraham304/Apple-design-pro . Inspect the repository and install the complete skills/apple-design-pro folder including references, assets, tools and tests into the supported personal skills directory for this Codex environment. Preserve unrelated skills and project files. Verify discovery and report the installed path. Do not run optional scripts or install dependencies without my permission.
```

Alternatively, with the third-party skills CLI:

```sh
npx skills add https://github.com/kobiAvraham304/Apple-design-pro --skill apple-design-pro
```

[Download ZIP](https://github.com/kobiAvraham304/Apple-design-pro/archive/refs/heads/main.zip) and extract the complete skill directory for manual installation. This does not install a ChatGPT account plugin.

## What is included

| Capability | Implementation |
|---|---|
| Design workflows | Apple-inspired design, product identity, Hebrew RTL, responsive UI, accessibility and motion |
| Design DNA | Portable JSON template and Python structure/opaque text contrast validator |
| System inventory | Guided inspection of authorized routes, components and representative journeys |
| Anti-generic review | Observable design issues and prioritized fixes, not AI-authorship detection |
| Component starter kit | Scoped CSS, light/dark, responsive grid, KPI, avatar, table, buttons, material toolbar and native dialog |
| Local browser audit | Explicit loopback URLs, multiple viewport widths, four DOM heuristics, error counts and comparable reports |
| Regression workflow | Before/after evidence, targeted fixes and actual interaction checks where supported |
| Verification | Unit tests and optional Chromium fixtures, plus the original 20 manual acceptance scenarios |

## Run the optional toolkit

From `skills/apple-design-pro` with Python 3.9+:

```sh
python tools/dna.py assets/design-dna.json
python -m unittest discover -s tests -v
```

For browser tests and local URL audits, install Playwright and Chromium in an approved environment:

```sh
python -m pip install playwright
python -m playwright install chromium
python tools/audit.py --url http://127.0.0.1:3000/ --width 390 --width 1280 --out before.json
```

After making changes, repeat the exact same scope:

```sh
python tools/audit.py --url http://127.0.0.1:3000/ --width 390 --width 1280 --baseline before.json --out after.json
```

Open [the component demo](skills/apple-design-pro/assets/demo.html) locally alongside its CSS. See [toolkit reference](skills/apple-design-pro/references/toolkit.md) for setup, exit codes, limitations and workflow.

The scanner is a heuristic, not an accessibility certification or an autonomous crawler. It does not log in, click, crawl or save page content. Use trusted local test data only. Browser navigation, external APIs, full accessibility, real-device and production regression checks require separate verification.

## Verification for 3.0.0

11 unittest cases passed in the authoring environment, including 8 viewport/theme combinations in Chromium, a deliberately defective fixture exercising all 4 heuristics, and native dialog save/focus/Escape. The local URL navigation path could not be tested end-to-end because the environment blocks local HTTP navigation. No Safari/device or Codex installation test is claimed.

## עברית

סקיל עצמאי לעיצוב ופיתוח ממשקים בהשראת Apple. גרסה 3.0 כוללת פרופיל שפה עיצובית, רכיבי CSS מוכנים, הדגמת RTL, כלי בדיקה מקומי והשוואת לפני/אחרי. אפשר להתקין על ידי העתקת ההוראה ל-Codex או להוריד ZIP. הליבה פועלת כהנחיות גם בלי טרמינל; הרצת כלי הבדיקה דורשת סביבת פיתוח תומכת.

## Credits and terms

See [source register](skills/apple-design-pro/references/sources.md). Original synthesis and original toolkit examples; no upstream CLI or datasets bundled. Apple trademarks belong to their owners. Publicly downloadable; no blanket open-source license is asserted pending selection by the owner.
