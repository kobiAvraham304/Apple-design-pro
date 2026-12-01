# Quality gates — evidence required
Use pass / fail / not tested / not applicable. Never mark pass without evidence. Prioritize critical functional and accessibility defects before visual polish. The following is a checklist, not an automated test runner.

| Gate | Acceptance condition |
|---|---|
| Task clarity | Main action and page purpose identifiable; critical info visible without unnecessary friction |
| Function | Existing navigation, data, actions, permissions and critical flows preserved; errors recoverable |
| Layout | No clipping, overlapping, inaccessible overflow, or hidden essential controls on tested widths |
| RTL | Correct reading order, logical alignment, mixed-script labels, directional icons, numbers and dates |
| Accessibility | Focus, keyboard, labels, contrast, touch targets and zoom/text resize checked; reduced motion honored |
| Visual | Consistent type, spacing, hierarchy, controls and material; no distracting repeated decoration |
| States | Applicable loading, empty, error, success, disabled, offline and permission states present |
| Motion | State transitions responsive, interruptible where needed; no essential gesture-only actions |
| Performance | Build valid; no observed regressions in measured interaction/load; no invented benchmarks |
| Regression | Relevant automated tests and manual critical flow checks; untouched unrelated functionality |

If any applicable gate fails, fix within authorized scope and recheck, or document unresolved blocker. A screenshot-only audit cannot establish function, performance, security or complete accessibility. Report specific evidence: command, exit result, viewport, actual observed interaction, or screenshot. Do not certify full WCAG compliance from a small sample. No numeric rating unless user requests one and rubric/evidence clearly defined.
