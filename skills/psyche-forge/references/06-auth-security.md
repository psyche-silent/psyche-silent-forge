# Trust boundaries, security and privacy
Threat model assets, actors, entry points, trust boundaries, data flows, abuse cases and mitigations. Use OWASP ASVS/API guidance and the legacy catalogue as applicable. Every protected server action authenticates principal, validates runtime input, checks function-level access and object ownership/tenant scope, then performs authorized state change. Default deny; centralized policy plus resource checks; frontend visibility is only UX. Cover direct server tests with synthetic principals, no external probing.

## Identity and sessions
Prefer mature framework/IdP. Use vetted password hashing (Argon2id or supported equivalent), secure reset with short-lived single-use tokens, session rotation/revocation, MFA for sensitive admin if appropriate, and anti-enumeration responses. Cookies HttpOnly, Secure in HTTPS, suitable SameSite plus CSRF controls; exact origin allowlist where needed, not wildcard with credentials. OAuth/OIDC use state, nonce, PKCE when applicable; validate issuer/audience/expiry/signature. Never log session tokens. Native storage uses platform secure stores. DPoP/attestation only when risk and platform support justify; no promise that public endpoints cannot be discovered or called by legitimate clients.

## Application and API safety
Use parameterized queries, context-sensitive encoding, safe file handling, explicit size/rate limits, safe redirects, egress allowlists for server-side URL fetch, vetted parsers and schema validation. Minimize response fields. Protect admin with authorization and audit, not hidden paths. Set headers appropriate to deployment and test CSP before enforcement. Do not leak traces, secret values, internal topology or private source maps. Public API URLs and open-source credits are not secrets. Keep license notices and required attribution.

## Supply chain and data
Review lockfile, dependencies, install scripts, permissions, artifact integrity, secrets in current source and history with local approved scanners; never print candidate secrets. No auto-upgrades or remote scanners unless permitted. Classify data, collect minimum, enforce retention, deletion/export and access auditing. Use TLS where deployed, encryption/key management based on risk. Assess applicable privacy/regulatory obligations without claiming legal compliance. Test abuse prevention locally with bounded synthetic inputs.

## Finding protocol
Evidence: exact source location, trust boundary, preconditions, affected data, expected policy, actual behaviour, severity and confidence separately, smallest fix, regression evidence. Do not label regex matches as confirmed vulnerabilities. Independent verification for high-risk claims. Report unavailable checks and compensating controls.
