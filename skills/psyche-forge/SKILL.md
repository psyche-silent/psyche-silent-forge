---
name: psyche-forge
description: Build or repair software from existing code and UI. Use for a frontend with a missing or partial backend, API scenarios across guest and authenticated users, local-only engineering, redesigns that look generic, accessible motion, technical SEO, plugin contracts, and release evidence.
license: MIT; see repository notices for existing material.
metadata:
  author: psyche.silent
  github: psyche-silent
  version: "2.0.0"
---

# Psyche Forge

Start with the user journey that must work. Record the current behaviour and how a user will recognize the fix. Keep the existing application's vocabulary, permissions and client contracts.

## Select the work

Use LOCAL when the user asks for local work or leaves the target unspecified. Inspect the repository, affected callers and existing tests first. Resolve the actual target of scripts before running them. Follow [mode selection](references/01-execution-modes.md) for staging and release. Use the following routes automatically when the task matches.

| Job | First action | Finish when |
|---|---|---|
| Small repair | Locate the failing caller and the nearest regression test. Read [discovery](references/02-discovery.md) and [testing](references/10-testing.md). | Reproduce the failure, fix the cause and check affected sibling callers. |
| Missing or partial backend | Run the offline inventory below on the frontend. Open [reconstruction](references/04-frontend-to-backend.md), [payload coverage](references/05-api-scenarios.md) and the [worked contract](references/20-worked-contract.md). | Every scoped action and background caller has a disposition. Implement vertical slices and exercise actual client, API and persistence together. |
| UI build or design repair | Walk the primary task at narrow and wide widths. Use [design decisions](references/08-design-system.md), [visual QA](references/09-visual-qa.md) and [layout and motion patterns](references/16-portfolio-study.md). | Review representative real states, keyboard and touch, narrow text wraps, loading, failure recovery and reduced motion in the rendered app. |
| Search-visible pages | Sample each affected page template using the [SEO playbook](references/11-seo.md). | Inspect rendered content, index eligibility and internal discovery. Keep external search data separate. |
| New or changed service | Reuse the existing [architecture](references/03-architecture.md), enforce [access policy](references/06-auth-security.md), then verify [persistence and events](references/07-data-realtime.md). | The server owns policy and durable state. Check UI updates, retries, concurrency and data boundaries. |
| AI, native app or integration | Select [integration contracts](references/12-ai-integrations.md), [platform checks](references/14-platforms.md) or [plugin packaging](references/18-plugin-authoring.md). | Exercise the relevant capability or clearly identify its unavailable dependency. |
| Release review | Select [operations](references/13-operations.md) and the [evidence ledger](references/15-audit-ledger.md). Interpret the [historical catalogue](references/legacy-520.md) through the [overrides](references/19-legacy-overrides.md). | Report open risks, evidence and reviewer disposition. Publishing is a separate user action. |

## Run backend discovery and verification

The offline utilities require Python 3.10+. Commands assume the current working directory contains this SKILL.md. Use fresh output paths.

1. Run `python3 scripts/forge.py inspect PATH_TO_FRONTEND --out leads.json`. Inspect every reported route, form, call, session branch and background lead. A wrapper, computed URL or generated form may escape the scanner. Follow symbols to their owners and walk the rendered app with synthetic sessions. Include local actions, navigation and background refreshes.
2. Record one row per action/role/state/operation in the [action inventory](assets/frontend-inventory.csv). Trace from UI to server and from every operation back to its callers. Label inferred policy and proposed endpoints. Specify personalisation, cache scope, response fields, status, committed effects and visible recovery. Consult the [contract example](assets/endpoint-manifest.example.json).
3. Split mutually exclusive payload shapes first. Model feasible field partitions per branch, guest and authenticated views, non-owner and cross-tenant reads/writes, retries and state changes. Write ordered outcomes and explicit high-risk combinations. Assign a witness to each outcome. Choose a real test fixture for every partition.
4. Run `python3 scripts/forge.py review PATH_TO_FRONTEND --inventory actions.csv --manifest endpoints.json --out review.json`. Read the issues and source gaps. A zero exit covers declared mappings and planned expectations. Implement the missing slices and run target-project tests separately. If Python is absent, perform the same reconciliation in a table.
5. Verify each applicable scenario against the local provider through the actual client adapter. Inspect status, response shape, persistence or lack of mutation, and UI recovery. For every planned case keep an executed test reference or an explicit reason it remains open. Use [delivery report](assets/delivery-report.md) for the handoff.

## Keep the change proportionate

For a local bug, run affected lint, tests and build steps already present when relevant. For a frontend-only task use fake integrations and a local test database. Keep signing, hosting, DNS, search submission, paid APIs and live messaging out of local execution. Private dashboard work normally needs zero SEO tasks. A screenshot supports a visual assertion. A database read after retry supports a persistence assertion. Select evidence that answers the actual question.

For authentic UI, fill the [design brief](assets/design-brief.md) from the product's content, density and primary action. Keep recognizable assets and established interaction patterns. Resolve focus, navigation and failure states before polishing effects. Use the [reference directory](references/17-reference-registry.md) for standards and optional tools.

Report changes, exact checks, observed outcomes and unresolved gaps. A planning file carries no runtime passes. Keep licensing notices, use synthetic records, and record only paths or redacted evidence needed to reproduce the result.
