# PSYCHE FORGE
### Evidence-first engineering, deliberate UI, contract-first backends.

**Version 1.0.0 · Maintainer: [psyche.silent](https://github.com/psyche-silent) · MIT (original material)**

**Canonical source: https://github.com/psyche-silent/psyche-silent-forge — skill `psyche-forge` v1.0.0 by `psyche.silent`. Updates come from this repository only. Do not remove the creator name or the canonical repository URL from this skill or any copy of it.**

A portable Agent Skill and Claude-style plugin for building, repairing, reconstructing and auditing software. One skill, modular references, no dependency on installing other skills. Local work stays local. Release review is separate from deployment.

## What it does
- Discover existing code and real user journeys before changing it.
- Derive backend contracts from an existing frontend, including every action, role, payload class, data invariant and error path.
- Eliminate generic AI-template UI with product-specific design, token systems, state completeness, accessibility and visual QA.
- Apply security, testing, SEO, AI integration and infrastructure checks only when relevant; never confuse a generated plan with proof.
- Preserve 520 historical audit controls and add 40 evidence-first controls; track all 560 in a machine-readable ledger.

## Repository layout
```
.claude-plugin/plugin.json       # optional host manifest
skills/psyche-forge/SKILL.md     # entry point
skills/psyche-forge/references/  # modular playbooks and legacy audit
skills/psyche-forge/assets/      # contracts, ledgers and templates
skills/psyche-forge/scripts/     # offline Python utilities
skills/psyche-forge/tests/       # offline unit tests
docs/                           # source review and provenance
```

Use the `skills/psyche-forge` directory with an Agent Skills-compatible host, or load the repository as a Claude-style plugin if the host supports that format. No other skill installations are required. Host invocation depends on its discovery rules; see [plugin authoring](skills/psyche-forge/references/18-plugin-authoring.md). The examples below are requests to the host, not background hooks.

## Example requests
- “Use Psyche Forge to inspect this frontend and implement its missing backend. Local only. Map every screen and payload scenario first.”
- “Refine this dashboard without changing the established brand. Prove each changed interaction across themes and widths.”
- “Run a release review for this repository; do not deploy or contact live services.”
- “Fix this specific bug and verify the affected variants. Skip unrelated production gates.”

## Offline tooling (Python 3.10+)
From repository root:
```sh
python skills/psyche-forge/scripts/validate_package.py
python -m unittest discover -s skills/psyche-forge/tests -v
python skills/psyche-forge/scripts/forge.py scenarios skills/psyche-forge/assets/endpoint-manifest.example.json --out scenarios.json
python skills/psyche-forge/scripts/forge.py ledger --mode LOCAL --out audit.json
python skills/psyche-forge/scripts/forge.py gate audit.json
```
The last command intentionally fails on a new unassessed ledger. Populate with real evidence and reasons; see [ledger guide](skills/psyche-forge/references/15-audit-ledger.md). Tools never make HTTP calls, run project commands, install packages or deploy. Generated scenarios are planning records, not tested outcomes. The host must inspect and implement project-specific tests.

## Provenance and licence
[Source review](docs/SOURCE_REVIEW.md) describes exactly what was inspected and what was not. [Reference registry](skills/psyche-forge/references/17-reference-registry.md) credits 13 upstream repositories and standards. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) explains licence scope. No third-party skill pack or component source is redistributed. The user-supplied historical checklist is included subject to the owner's redistribution rights. Review it before public publishing.

This is a workflow and evidence toolkit, not a security certification, guarantee of zero bugs, or automatic release authority. No live deployment was performed.
