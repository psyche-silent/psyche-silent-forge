# Environment-aware execution
Modes describe the target, not the agent's permission level. Every action still requires scope and host permission.

| Activity | LOCAL (default) | STAGING | RELEASE_REVIEW | AUTHORISED_LIVE |
|---|---|---|---|---|
| Read code, diff, manifests, safe local checks | yes | yes | yes | yes |
| Disposable database, synthetic fixture, mock external service | yes | yes | yes | prefer staging |
| Local browser + targeted regression | yes | yes | yes | read-only smoke only if approved |
| Dependency install or package download | only when needed and permitted | same | same | no surprise installs |
| External SEO data, DNS/TLS, real alerts, app signing | defer | test config if approved | inspect evidence; live checks separately approved | specifically approved |
| Load test, migration, destructive cleanup, deployment, push | no remote; local disposable only | bounded and approved | plan/read evidence | explicit per operation approval |
| Billing, email/SMS, webhooks, OAuth | fake/sandbox | sandbox only with approval | config/evidence; no live transactions | explicit separate approval |

## Preflight
Record repo root, dirty files, stack, task, mode, target host, database class, integrations, domain tags, time budget and allowed actions. Resolve base URLs using existing environment; never assume production endpoints. Verify test DB is disposable by connection identity and guard before migrations. Inspect package scripts, CI, Docker entrypoints and hooks before running. Prefer existing local binaries; do not use commands that auto-download on missing tools. Use no secret values in output. No OS/sysctl changes without permission.

## Applicability
Control scope and domain tags are triage hints, not automatic passes. Mark irrelevant controls N/A with factual rationale (e.g. no billing integration). Mark relevant but unavailable checks DEFERRED with reason, owner and next step. NOT_RUN means incomplete. Do not skip local auth/validation because launch is later. For a one-file bug fix assess affected flows plus regression; a release requires all applicable domains. If unknown, investigate or mark NOT_RUN. Never downgrade a control to achieve a verdict.

## Safe command plan
Write exact command, cwd, expected side effects, target environment, timeout and rollback before executing anything with side effects. Local read-only checks can run normally. Treat package manager scripts as code execution; avoid piping remote scripts to shell. No global plugins, background daemons, external account writes, or irreversible operations by default. If a user changes scope, reclassify and replan.
