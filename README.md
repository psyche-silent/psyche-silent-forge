# Psyche Forge

A software engineering skill for turning an existing interface into a working backend, improving product UI and verifying the changes in the right environment.

**Version 2.0.0** · **Developer** [psyche.silent](https://github.com/psyche-silent) · [License](LICENSE)

## Start with a task

> Use Psyche Forge on this frontend. Follow each action from the screen to its handler, distinguish guest and member behaviour, build the missing backend and verify it against a disposable local database.

> Refine this project queue. Preserve the team's current workflow. Make pending work, failed saves and keyboard navigation clear at narrow and wide widths.

The skill entry is [skills/psyche-forge/SKILL.md](skills/psyche-forge/SKILL.md). The plugin identifier and skill name are `psyche-forge`; the repository name is `psyche-silent-forge`. Its [Claude Code manifest](.claude-plugin/plugin.json) uses the standard skills directory. The playbooks and offline tools are self-contained.

## What the offline tools do

| Command | Input | Result |
|---|---|---|
| `inspect` | Local frontend folder | File/line leads for routes, network calls, forms, state and background work. Reports skipped unreadable sources and truncation. |
| `coverage` | Action CSV and operation JSON | Checks the declared action-to-operation map in both directions. Unresolved or orphaned entries fail. |
| `scenarios` | Operation JSON | Builds baseline, boundary partitions, high-risk and pairwise cases. Supports exclusions, ordered expectations and bounded exhaustive enumeration. |
| `review` | Frontend folder, action CSV and operation JSON | Runs the three checks together, verifies referenced source lines exist and records gaps. |
| `ledger` / `gate` | Environment and reviewed audit evidence | Generate or evaluate the 560-control ledger for a broad audit. A focused local fix uses the relevant project tests. |

The worked [project-board exercise](skills/psyche-forge/references/20-worked-contract.md) includes a frontend, bidirectional action inventory and expectations for public reads, sign-in and versioned writes. A plan always distinguishes generated scenarios from executed application tests. Python 3.10+ is sufficient for the CLI.

From repository root, with fresh output filenames:

```sh
cd skills/psyche-forge
python3 scripts/forge.py inspect assets/board-frontend --out leads.json
python3 scripts/forge.py review assets/board-frontend --inventory assets/frontend-inventory.csv --manifest assets/endpoint-manifest.example.json --out review.json
python3 scripts/forge.py scenarios assets/endpoint-manifest.example.json --strategy exhaustive --out exhaustive.json
python3 scripts/validate_package.py
python3 -m unittest discover -s tests -v
```

With Node.js 18+ available, run `node --test tests/test_board.cjs` from the skill folder for the synthetic client-handler regressions.

Exit 0 means the named check succeeded. Exit 1 from review, coverage or gate identifies gaps. Exit 2 reports invalid input, an insufficient planning budget or an unavailable output path. Use the target application's runner for provider, persistence and browser verification.

## Other playbooks

Use [design](skills/psyche-forge/references/08-design-system.md), [visual QA](skills/psyche-forge/references/09-visual-qa.md) and the [portfolio breakdown](skills/psyche-forge/references/16-portfolio-study.md) for product-specific design, responsive states and motion. Use [SEO](skills/psyche-forge/references/11-seo.md) for public pages and [plugin references](skills/psyche-forge/references/18-plugin-authoring.md) for host contracts and optional capabilities. [Execution modes](skills/psyche-forge/references/01-execution-modes.md) keep local evidence separate from release operations.

## Updating from 1.0

Keep the same skill path, plugin identifier and control IDs. Version 1 operation manifests continue to generate plans; add ordered `outcomes` to make expectations machine-checkable. Add the `disposition` column and align consumer IDs before running the new mapping commands. Source pointers for combined review are relative to the scanned project. Local deferrals for critical controls now consult the bundled registry. Reassess old ledgers that supplied a release-only label by hand.
