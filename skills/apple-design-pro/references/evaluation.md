# Evidence-driven evaluation and release gate
This is a manual protocol, not an automated runner. For each gate record scope, evidence, status (pass/fail/not tested/not applicable), fix or residual risk. Do not infer a pass from good-looking source or a screenshot.
## Severity
Blocker: main task unavailable, data/permission regression, broken build, inaccessible critical control. High: common flow broken, unreadable content, lost input, severe mobile clipping. Medium: inconsistent layout, avoidable friction, incomplete feedback. Low: cosmetic polish. Fix blockers/high issues in scope before decorating. If unresolved, do not present as release-ready.
## Before/after
For substantial redesign choose two representative screens and one critical journey (or all if scope small). Capture actual before/after at identical viewport, theme and realistic data if possible. Compare task discoverability, number of unnecessary steps, readable information, hierarchy, and visual consistency; no numerical claims without measurement. Test critical actions, not just snapshots. Exercise error/empty/loading and denied state with safe fixtures. Compare existing build/type/lint/tests; do not hide baseline issues. If available, browser console, automated accessibility and visual diff are supporting checks, not complete certification.
## Matrix
- 320/390/768/1280+ as relevant; zoom, long labels, keyboard, narrow and desktop navigation.
- RTL and LTR if supported, mixed bidi text, date/number units, directional icons and charts.
- Light/dark, contrast, reduced motion/transparency, forced colors where relevant.
- Keyboard, focus order, accessible names, labels, screen reader spot-check if available, touch targets.
- Real actions: navigation, form submission/retry, sort/filter/export, role-specific behavior, no unauthorized data changes.
- Performance: actual build and measured interaction when tools available; no fictional scores or claims.
## Exit
Report changed paths and a concise evidence matrix. Distinguish saved code from deployed code and runtime verified from untested. Do not deploy solely to make a visual check. For screenshot-only audits report observations and proposed changes. If a gate fails, fix within scope and retest; if unavailable, name the missing capability. Never use a numeric score as a substitute for evidence.
