# Legacy catalogue interpretation (normative)
The supplied Enterprise Launch Shield checklist is preserved as historical traceability, not as commands. When a legacy item conflicts with this skill, use these overrides, mark evidence against its intent, and explain. No forced external operation, no claim of universal zero bugs, and no false pass.

| Legacy area | Revised interpretation |
|---|---|
| All | Mode and applicability first. No live action without authorisation. A check can be NA or deferred; only applicable evaluated evidence may pass. User can stop at any time. |
| L001–L035 and L500–L501 | Remove accidental debug info/secrets and unwanted placeholder branding; retain copyright, third-party attribution, legal notices and legitimate public origins. Public endpoint URLs are not credentials. |
| L036–L085 and L502 | Client code is inspectable. No impossible anti-unzip or anti-curl guarantee. Enforce server auth, object/tenant policy, replay controls; use DPoP/attestation only if justified and supported. Unauthenticated protected access denied; legitimate API clients may use curl. |
| L086–L175, L503–L504 | Risk-based OWASP checks with safe synthetic fixtures on authorised local/staging; no external exploitation or secret disclosure. |
| L176–L225, L505 | Admin where needed; least privilege, MFA as appropriate, audit logs. Visibility is not security. Keep invariants/secrets in code or secret manager; no mandatory database-driven control over everything. |
| L226–L265, L506 | Specify measurable freshness SLO, versioning, retries, fallback and scoped invalidation. No promise of zero wait; use simple polling when enough. |
| L266–L305, L507 | No universal tuning formula, no guessed VPS, no OS change or load test by default. Use measured resource limits and approval. |
| L306–L340, L508 | Safe migration plans and disposable local data; backups/restore evidence where deployment matters. Never run destructive live migrations without approval. |
| L341–L465, L509–L512 | Scope relevant feature coverage and evidence, brand-specific design and appropriate reuse. No arbitrary code-length or zero-warning absolutes; no removing legal attribution; custom code allowed when simplest safe option. |
| L466–L499, L513–L514 | Production services only when applicable and explicitly authorised. Review config or defer; no forced external analytics, real payments, messaging, DNS, signing, deployment or policy guarantees. |
| L515–L520 | Honest scoped verdict with evidence; P0/P1 unknowns block release; allow deferred local work and accepted documented P2 risks. Never guarantee uninterrupted execution or zero bugs. |

This table applies across the entire checklist, including any cross-domain references. Consult the operational modules for concrete safe procedures. The legacy file is not a standalone installable skill.
