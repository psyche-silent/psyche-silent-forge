# Plugin packaging and capability contracts

The distributable contains one portable skill at `skills/psyche-forge/`. The repository root contains `.claude-plugin/plugin.json`. Claude Code can discover skills in the standard directory. Keep SKILL.md and its resources together when exporting the standalone skill. Preserve the accompanying legal notices for redistribution.

| Capability the job needs | Source of truth | Local fallback and verification |
|---|---|---|
| Discover an agent skill | [Agent Skills spec](https://agentskills.io/specification), [Codex skills](https://developers.openai.com/codex/skills) | Check YAML frontmatter and the relative resource paths from the skill directory. |
| Package a Claude Code plugin | [Manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference) | Compare the plugin identifier, author, version, default skills path and README. Use host validation when the host CLI is present. |
| Register a catalogue entry if publication is requested | [Marketplace authoring](https://code.claude.com/docs/en/plugins/create-marketplace) | Verify the source path is relative to the marketplace root and the entry resolves to the same plugin name. |
| Exercise a local interaction | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Use an already-authorized local browser or existing E2E runner. If neither exists, report the unverified interaction. |
| Diagnose rendering or long tasks | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Reproduce on a synthetic local fixture and compare browser evidence before and after. |
| Describe an application-owned MCP service | [MCP server concepts](https://modelcontextprotocol.io/docs/learn/server-concepts) | Create a typed local adapter and a fake provider. Test shape, timeout, cancellation and safe errors. |

## Design a small plugin boundary

For example, a project board may expose a resource for board summaries and a separately named tool to rename an owned project. Give the tool an explicit input schema for project ID, name and version. Resolve identity from the authenticated connection. A client-provided role cannot grant write permission. Declare the output shape, what changes, whether it is idempotent and what a retry does after a timeout. Surface a conflict with the current safe version or a refresh action. If the server offers only a read capability, route a write request to the ordinary approved application flow.

At startup discover actual capabilities once and use stable IDs from the host. If a tool is absent use the local implementation or mark that branch unavailable. Test success, invalid input, permission denied, revoked access, stale version, provider timeout and cancellation through synthetic adapters. A mock response is evidence for client wiring only. A host-specific smoke test is required to claim that a host discovered or invoked the plugin.

For an archive review, extract to an empty folder. Check hidden manifest files, license, entry point, relative resources, version agreement and the offline example through the same commands shown in the README. The Forge CLI does not call external plugins, install packages or perform publication.
