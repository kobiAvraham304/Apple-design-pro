> Technique library only. Creative Intelligence governs intent, divergence, identity and precedence; profiles and recipes are options, not default mappings. Use existing contracts for polish, not as an aesthetic veto on radical work.

# Interaction design: a state machine before animation
For any changed action define trigger, pending, acknowledged success, recoverable error, unavailable/denied and cancellation if relevant. Use existing async contracts. For reversible actions use explicit undo only if it really reverses the mutation. For irreversible actions review before commit. Distinguish optimistic state from server-confirmed state.

| Interaction | Transition intent | Interruption rule | Reduced motion |
|---|---|---|---|
| Button press | Immediate confirmation of input | Release/cancel restores state; guard duplicate submit | Color or outline feedback |
| Expand details | Show spatial relationship with origin | Reversal starts from current state | Instant expand with focus continuity |
| Modal/sheet | Focus context and bounded task | Escape or safe dismissal; return focus | Immediate visibility change |
| List update | Explain moved/removed item | Stable keys, no stale timers, keep user's selection | Update without movement; accessible status |
| Tab change | Switch peers without losing state | Latest input wins; preserve each tab state where supported | Immediate content swap |
| Drag/reorder | Direct manipulation | Handle pointer cancel, scroll, alternate controls | No decorative follow-through |

Use motion for orientation or feedback, not waiting. Start with modest 120–250ms transitions for simple web states, calibrate to actual interaction; use existing spring primitives only if justified. Prefer opacity/transform and avoid animating full-page filters. Native transitions follow platform conventions. Respect prefers-reduced-motion, keyboard access and focus. Never claim frames-per-second or speedup without measurement.

## Recovery pass
Walk the first-time path, frequent path, slow network, failure, keyboard-only and role-specific route when applicable. Each has expected and actual result plus evidence. Hypothetical walkthroughs identify questions; they are not observed user behavior. Check modal focus entry, Escape, safe dismissal and return; confirm hidden navigation cannot be focused. On mobile test software keyboard, safe area and pointer cancel. Never test irreversible production operations.
