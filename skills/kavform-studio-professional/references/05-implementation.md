# Implementation without collateral damage
Use the actual stack and installed component library. Inspect route structure, theme, design tokens, CSS reset, accessibility primitives, data state, auth boundaries, i18n, test scripts and existing edits. Record baseline and pre-existing failures. Do not change API, permissions, schema, billing, business logic or deploy beyond the user's authorized scope.

## Migration by vertical slice
- Inventory representative screens and shared layout; identify existing primitives and duplicates. For small fixes don't impose a new design system.
- Map semantic tokens to existing tokens; create a missing role only when needed. Scope styles, avoid global resets and avoid competing dark-theme systems. Choose variants using the contract; document exceptions with reason and scope. Remove obsolete rules only after verifying consumers.
- Build a single real flow including loading, empty, error and success. Use semantic elements, existing accessible dialogs/menus; preserve form values, keyboard, routing and scroll. Native use platform components, not CSS. Verify current library APIs against actual installed version.
- Render actual output when environment permits. Compare same data, size and theme. Repair priority problems then expand to related components. Use safe fixtures, not production transactions or personal information.
- Run existing build/lint/type and tests if available. Test real actions and error recovery; capture evidence. When source-only or screenshot-only, provide concrete patch/spec and explicit missing checks. Do not claim deployment from commits.

## Component contract fields
Component name, purpose, semantic token roles, variants, required states per variant, action/event, async outcome, accessible name, keyboard/focus, responsive and direction rules, exception justification. Required state coverage is not a count of visual screenshots: state evidence may need interaction or data checks. The drift checker only verifies declared observations against the contract, not semantics of underlying code.
