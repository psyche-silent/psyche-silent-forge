# Technical reference directory

Use the documentation for the particular decision under review. All entries are optional reading. The skill works offline with its bundled guides, examples and tools.

## Specifications and official documentation

| Decision | Primary reference | What to verify |
|---|---|---|
| Portable skill discovery and file layout | [Agent Skills specification](https://agentskills.io/specification), [Codex skills](https://developers.openai.com/codex/skills) | Directory name, frontmatter, loading and resource paths. |
| Claude Code plugin and distribution | [Manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Marketplace authoring](https://code.claude.com/docs/en/plugins/create-marketplace) | Plugin root, discovery rules, manifest version and component paths. |
| MCP capability selection | [Server concepts](https://modelcontextprotocol.io/docs/learn/server-concepts) | Tools for actions, resources for data and prompts for reusable interactions. |
| HTTP/JSON contract | [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html), [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110), [Problem Details](https://www.rfc-editor.org/rfc/rfc9457) | Schemas, unions, status precedence, response fields and client recovery. |
| Access control and defensive review | [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [API Security](https://owasp.org/www-project-api-security/) | Select verifiable controls for the affected trust boundaries. |
| Accessible interaction | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [ARIA patterns](https://www.w3.org/WAI/ARIA/apg/), [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing) | Verify the actual keyboard, focus and announcement behaviour. |
| Search pages and performance | [Google Search guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [Web Vitals](https://web.dev/articles/vitals) | Content, index intent, schema eligibility and field measurement. |
| Native trust boundaries | [Electron security](https://www.electronjs.org/docs/latest/tutorial/security), [Android](https://developer.android.com/), [Apple Developer](https://developer.apple.com/documentation/) | Inspect bridge permissions, storage and lifecycle in the actual platform. |

## Tools and design references

| Use | Direct project documentation |
|---|---|
| Inspect a local rendered flow or diagnose layout instability | [Playwright MCP](https://github.com/microsoft/playwright-mcp) · [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| Choose a design direction, audit information density and plan component states | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/9ef93c0d87e466c23a5352ca0bc59f10c5fcca9f) · [Unslop](https://github.com/heydamir/unslop/tree/620163eedb3529d9cd23a3994ed8d287d06f760d) · [Astryx](https://github.com/meta/astryx) |
| Study interactive component behaviour and motion | [Animata](https://github.com/codse/animata) · [React Bits](https://github.com/DavidHDev/react-bits) · [Jakub Krehel skills](https://github.com/jakubkrehel/skills) |
| Evaluate semantics for complex accessible controls | [Radix Primitives](https://www.radix-ui.com/) · [Headless UI](https://headlessui.com/) · [shadcn/ui](https://ui.shadcn.com/) |
| Technical SEO by template | [Claude SEO](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f) |
| Tighten engineering scope, assumptions and acceptance criteria | [Karpathy guidelines](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) · [Ponytail](https://github.com/dietrichgebert/ponytail) |
| Project architecture, code review and native platform conventions | [ECC](https://github.com/affaan-m/ECC) · [wshobson/agents](https://github.com/wshobson/agents) · [Android skills](https://github.com/android/skills) |
| Source-level defensive review or authorized behaviour mapping | [Cloudflare security audit](https://github.com/cloudflare/security-audit-skill) · [REA](https://github.com/morluto/rea) |
| Editorial hierarchy and scroll transitions | [Public portfolio](https://www.iamnamang.in/) · [Design study](16-portfolio-study.md) |

Check the exact version and license before redistributing a component. For example, React Bits' referenced license includes the Commons Clause; the Unslop guide uses CC BY 4.0. A reference URL does not make an asset part of the repository's MIT license.
