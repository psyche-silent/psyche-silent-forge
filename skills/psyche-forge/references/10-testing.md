# Verification and regression
Choose test pyramid based on risk: unit for pure domain logic, contract for boundaries, integration for real disposable DB/cache, E2E for critical journeys, accessibility/visual for UI, property/concurrency tests for invariants. Inspect project test scripts before running. Baseline first when practical; record exit and actual counts, no fabricated results. Use targeted checks while iterating then affected workspace suite/build when applicable. Do not change assertions just to pass. Coverage percentage alone is not correctness.

## Required verification dimensions
- Static: lint/format/typecheck and targeted review; dependency/security scan if existing safe tool. Track missing tools as NOT_RUN, never auto-install.
- Functional: success, errors, empty, loading, invalid, role/ownership, race, retry, offline, refresh and persisted state. Compare UI with server state. Confirm every action maps to contract or deliberate local-only.
- Regression: search sibling patterns and exercise each affected variant; re-run failed plus adjacent cases. Fresh install/sign-in and upgrade when platform relevant. For realtime prove untouched page state changes within agreed bound.
- Evidence: command, cwd (relative), version, timestamp, environment, exit code, test count, artefact reference, failure description. Redact output. Browser screenshot required for visual pass when available; if unavailable say not visually verified.
- Release: full applicable domain ledger and no unresolved P0/P1; no production claim from local mocks or generated plans.

Use explicit expected results before execution. If unable to run due to tool/environment blockers, document command and reason with next step. Stop unsafe work; no speculative pass or guarantee of zero bugs. Preserve user changes; do not commit or publish unless asked.
