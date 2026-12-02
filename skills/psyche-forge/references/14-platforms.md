# Platform-specific surfaces
Web: SSR/CSR hydration, routing, deep links, cache/service worker updates, forms, browser compatibility, CSP and accessibility. Public bundles are inspectable. Avoid sensitive source maps and secret values in distributed artefacts, not public URLs.

Mobile: real fresh-install and upgrade paths; permission denied/revoked, offline/reconnect, lifecycle/background, deep links, push token changes, touch, dynamic text and safe area. Test on actual device/emulator if available, record OS/build and synthetic accounts. Use secure OS stores, app attestation only where supported and useful. Store compliance/signing only at release when applicable. No universal iOS/macOS attestation claim.

Desktop/Electron: context isolation, sandbox, no unnecessary Node integration, validate IPC sender and message schema, safe navigation and file path scope, signed updates, least privilege. Native desktop installer and clean upgrade tests, platform accessibility and multi-window behaviour. Keep secrets out of archives; signing does not prove backend authorization. App package can be inspected by user. Test server guards directly using approved synthetic sessions.

Other stacks: select framework-specific established docs, preserve native conventions, use project test runner. For data/ML, reproducible dataset splits and lineage, evaluation and resource budgets. For workflow systems, idempotency, retries, backfills, cancellation and failure handling. No blanket requirement to install all frameworks.
