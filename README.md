# Kavform Studio

![Kavform Studio — Design with intent. Build with evidence.](skills/apple-design-pro/assets/brand-banner.svg)

**Creative direction, interface craft, and evidence-driven frontend engineering in one portable agent skill.**

`Professional v6.1.0 + Community v5.1.0` · Complete public download · Hebrew / RTL · Optional local QA

[Download ZIP](https://github.com/kobiAvraham304/Apple-design-pro/archive/refs/heads/main.zip) · [Install](#install-or-update) · [Explore the specimen](skills/apple-design-pro/assets/craft-example.html) · [Quality & verification](#verification) · [Roadmap](ROADMAP.md)

> Formerly Apple Design Pro. The repository URL and technical skill identifier `apple-design-pro` remain unchanged so existing installations and links continue to work. Kavform Studio is a working independent brand, not affiliated with Apple.

## Creative Intelligence — Community 5.1.0

This is a major architecture update, not a theme. Reset unrelated visual context, distinguish polish from radical redesign, compare three or five genuinely different structures for substantial work, build a product-specific DNA and review evidence through eleven professional lenses. Apple and Scroll Craft are optional sources, not universal visual defaults.

- [Decision protocol](skills/apple-design-pro/references/creative-intelligence.md)
- [Layout intelligence](skills/apple-design-pro/references/layout-intelligence.md) · [Inspiration library](skills/apple-design-pro/references/inspiration-library.md) · [Motion identity](skills/apple-design-pro/references/motion-identity.md)
- [Visual example atlas](skills/apple-design-pro/references/example-atlas.md): twelve original HTML specimens, including three working staffing-review concepts and nine static composition studies. Download and open locally; do not clone these as templates.
- [Structural fingerprint](skills/apple-design-pro/references/fingerprint.md): `python tools/fingerprint.py < assets/fingerprint-example.json` from the skill directory.
- [Architecture audit](skills/apple-design-pro/references/architecture-audit-v6.md) · [Three-arm benchmark protocol](skills/apple-design-pro/references/diversity-benchmark.md).

The fingerprint compares declared evidence-backed categories, not pixels or creative quality. The three new staffing concepts passed selection/filter/review/undo/focus checks at four widths; the nine static examples passed overflow and heading checks at those widths. Ten descriptor unit tests passed. The independent model comparison, full accessibility, real-device and customer application tests have not been run. No quality superiority claim.

## Expressive Craft — new in 5.1

Explore confident, rich and immersive visual directions without forcing a universal Apple aesthetic. [Expressive craft](skills/apple-design-pro/references/expressive-craft.md) adds a deliberate surface-by-surface expression level, Apple-inspired material and spatial continuity, and motion choreography. The [Pulse specimen](skills/apple-design-pro/assets/diversity/pulse.html) is an original, interactive local visual study with three selectable moods, CSS artwork and interruptible animation. No audio playback or backend. Nine inline Chromium configurations passed (four widths × normal/reduced motion, plus one no-JS static case). This is fixture verification, not a full model or production-site benchmark.

## Design beyond the default

Kavform helps an agent choose a product-specific direction, implement the interface with existing project conventions, and verify what actually changed. It is not a theme, a dashboard template, or a hosted AI service.

| 01 / Direction | 02 / Craft | 03 / Verification |
| :--- | :--- | :--- |
| Six purpose-driven profiles | Composition, typography, color | Local DOM audit and baseline comparisons |
| Ten product playbooks | Design DNA, responsive RTL | Optional visual diff |
| Reference analysis | Reusable CSS and motion | Structured jury and benchmark kit |

## New: scroll-directed craft

Community 4.1 introduced a [scroll-directed design workflow](skills/apple-design-pro/references/scroll-craft.md) adapted from Nate Herk's Scroll Craft (MIT). Choose one of eight page grammars, plan a feeling curve and one product-specific signature, design dimensional heroes and mobile alternatives, and verify intermediate scroll states. Cinematic effects are opt-in for appropriate storytelling surfaces, never a default for working dashboards or checkout. No upstream runtime or external media service is required. [MIT notice](skills/apple-design-pro/references/scroll-craft-LICENSE.txt).

## See the work

- **[Relay — operational interface](skills/apple-design-pro/assets/craft-example.html):** original interactive HTML specimen with synthetic records, working filters and reversible local status actions. Download and open locally to interact.
- **[Component workshop](skills/apple-design-pro/assets/demo.html):** scoped web primitives, responsive Hebrew/RTL and native dialog.
- **[Creative direction](skills/apple-design-pro/references/creative.md)** · **[Optical craft](skills/apple-design-pro/references/craft.md)** · **[Benchmark method](skills/apple-design-pro/references/benchmark.md)**

The examples are illustrative, not measured before/after customer results. The skill does not ship a backend or replace a project's business logic.

## Install or update

For the **complete edition (both skills)**, copy into Codex:

```text
Install or update both complete Kavform Studio skills from https://github.com/kobiAvraham304/Apple-design-pro. Copy skills/apple-design-pro and skills/kavform-studio-professional into the supported personal skills directory for this Codex environment, preserving every file and directory. Use Professional 6.1 as the primary design skill and Community 5.1 for complementary QA tools. Preserve unrelated skills. Inspect and verify discovery, version, file counts and internal references. Do not install optional dependencies or execute scripts without my permission.
```

Install both using the optional third-party skills CLI:

```sh
npx skills add https://github.com/kobiAvraham304/Apple-design-pro --skill kavform-studio-professional --skill apple-design-pro
```

[Professional source](skills/kavform-studio-professional/) · [Full repository ZIP](https://github.com/kobiAvraham304/Apple-design-pro/archive/refs/heads/main.zip)

### Community only (legacy installation)

Copy this into Codex:

```text
Install or update Kavform Studio (technical skill: apple-design-pro) from https://github.com/kobiAvraham304/Apple-design-pro. Inspect the repository and copy the complete skills/apple-design-pro directory including references, assets, benchmarks, tools and tests into the supported personal skills location for this Codex environment. Preserve unrelated skills and project files. Verify discovery and report the installed path. Do not install optional dependencies or run scripts without my permission.
```

Alternatively, with the third-party skills CLI:

```sh
npx skills add https://github.com/kobiAvraham304/Apple-design-pro --skill apple-design-pro
```

Or [download the ZIP](https://github.com/kobiAvraham304/Apple-design-pro/archive/refs/heads/main.zip), extract it and install the entire skill directory. This does not install a ChatGPT account plugin. The old identifier is deliberately retained.

For a portable **Community skill ZIP** (rather than the full repository snapshot), run from a Git checkout:

```sh
python3 scripts/package_community.py /path/to/Kavform-Studio-Community.zip
```

The ZIP contains only the committed Community skill directory, with `SKILL.md` at its root. It excludes uncommitted changes and any files outside that directory, and will not overwrite an existing archive. This builds a local package; it does not publish or upload anything.

## Use it

```text
Use Kavform Studio to redesign this product around its primary user journey.
Keep working features and permissions intact. Compare a real baseline with
the result, test the changed flows, and disclose any unverified checks.
```

For a smaller task, ask for an audit of a screenshot or a targeted refinement. The conversational core does not require Python or a browser.

## Optional engineering toolkit

From `skills/apple-design-pro`, with Python 3.9+:

```sh
python tools/dna.py assets/design-dna.json
python -m unittest discover -s tests -v
```

Install optional dependencies only in an approved environment:

```sh
python -m pip install playwright pillow
python -m playwright install chromium
python tools/audit.py --url http://127.0.0.1:3000/ --width 390 --width 1280 --out before.json
python tools/audit.py --url http://127.0.0.1:3000/ --width 390 --width 1280 --baseline before.json --out after.json
python tools/visual_diff.py before.png after.png --out diff.png
python tools/benchmark.py ratings.json
```

Populate ratings.json using [the template](skills/apple-design-pro/benchmarks/ratings-template.json) and [benchmark protocol](skills/apple-design-pro/references/benchmark.md) first. Use trusted local fixtures, not production or private data. See [toolkit instructions](skills/apple-design-pro/references/toolkit.md) for limitations and exit codes. DOM heuristics and pixel differences are not accessibility certification or aesthetic scoring.

## Verification

Version 4.0's authoring environment reported 21 passing unittest cases, including browser fixtures, four viewport widths in light and dark themes, paired benchmark validation and image comparison. Version 4.0.1 was a branding patch; 4.1 adds instructional routing and attribution, not a new public browser engine. The prior suite was not rerun for Community 4.1. The 30 manual acceptance scenarios and ten benchmark briefs are specifications, not completed independent model evaluations. Full local HTTP navigation, live customer projects, Safari/iPhone and clean Codex installation remain unverified. No superiority, conversion or savings claim is made.

## Editions

| Community 5.1 — public | Professional 6.1 — public |
| :--- | :--- |
| Public creative and engineering toolkit | Independent professional workflow and project design contract |
| Existing DOM audit, Design DNA, examples and scroll design guidance | Token/variant/state drift checker, offline scroll score validator and original motion specimen |
| Free download and installation | Complete Professional source in this repository |
| Community feedback | Download without payment; no checkout active |

Professional 5.1 added a separately packaged scroll-production workflow, offline plan validator and original layered-motion example; 12 new unit tests and nine inline Chromium configurations (eight responsive/motion cases and one no-JS case) passed in the authoring environment. This verifies the new fixture and plan logic, not video seeking, native iPhone behavior or customer results. Professional is now also publicly distributed in full. Its new checker passed 12 unit tests, and its new synthetic Harbor specimen passed interaction and overflow checks at four viewport widths in light and dark themes. These are fixture results, not real-customer or independent model evaluations. No purchase link is active. Public distribution does not grant a new license.

See [Professional launch status](PROFESSIONAL.md) and [commercial roadmap](ROADMAP.md). Existing public files remain downloadable.

## עברית

Kavform Studio (לשעבר Apple Design Pro) הוא סקיל עצמאי לעיצוב ופיתוח ממשקים, עם תמיכה בעברית וב־RTL. שתי המהדורות המלאות, Community ו-Professional, זמינות להורדה ללא תשלום. להורדת כל הסקיל השתמשו בהוראת ההתקנה הראשונה. להורדה לחצו Download ZIP או העתיקו את הוראת ההתקנה ל-Codex. השם הטכני נשאר זהה. כלי הבדיקה דורשים סביבת פיתוח מתאימה; הליבה פועלת גם ללא טרמינל.

## Sources and rights

[Source register](skills/apple-design-pro/references/sources.md) · [Commercial readiness](skills/apple-design-pro/references/commercial.md) · [Changelog](CHANGELOG.md)

Original workflow synthesis and original toolkit examples; no upstream paid content or proprietary assets bundled. Publicly downloadable does not mean an open-source or commercial license has been granted. No paid marketplace listing or trademark clearance is claimed. Apple trademarks belong to their owners.
