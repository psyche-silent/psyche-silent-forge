# Architecture and lean implementation
Prefer a modular monolith unless independent scaling, deployment or isolation justifies services. Clear domain boundaries: transport parses, service enforces policy and business state, persistence handles queries and constraints, adapters integrate outside systems. Validate at trust boundaries; never make UI or client configuration a source of authority. Avoid circular dependencies, hidden global state and generic repositories with no demonstrated benefit.

- Define contracts before changing consumers/providers. Use typed schemas and runtime validation, not TypeScript assertions alone. Backwards-compatible additive changes first; version breaking changes deliberately.
- Design for failure: bounded deadlines, cancellation, exponential backoff with jitter for retryable idempotent work, explicit error mapping, circuit breaking only where meaningful. Never retry permanent 4xx or duplicate non-idempotent actions.
- Choose transactions and constraints over cross-layer race-prone checks. Prefer simple queries and indexes grounded in actual access patterns; measure query plans before tuning.
- Cache only derived/recomputable data. Namespace by tenant/role/locale and version. Avoid mixing security decisions with stale caches.
- Keep secrets server-side, configuration typed and validated, logs structured and redacted. Public client configuration may contain public origins and publishable keys where designed; not credentials.
- Remove dead code only with evidence; preserve public API compatibility and license/attribution. Comments explain invariants and tradeoffs. Avoid dependency churn and architecture rewrites unrelated to the task.

## Decision record
Context; options considered; chosen approach and why; consequences; trust boundary; migration; rollback; acceptance evidence. For a tiny fix a short paragraph suffices.
