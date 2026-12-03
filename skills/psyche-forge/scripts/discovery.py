"""Collect local frontend leads without executing source or recording source lines."""
import os
import re
from collections import Counter
from pathlib import Path

EXTENSIONS = {
    ".astro", ".cjs", ".dart", ".html", ".js", ".jsx", ".kt", ".mjs",
    ".svelte", ".swift", ".ts", ".tsx", ".vue", ".cshtml", ".razor",
}
SKIP = {
    "node_modules", "vendor", "dist", "build", "coverage", "out", "target",
    "DerivedData", "Pods", "__pycache__", "storybook-static", "venv",
}
PATTERNS = {
    "route": r"\b(?:createBrowserRouter|createHashRouter|GoRoute|NavigationStack|NavHost|Route)\b|\bpath\s*:",
    "action": r"<(?:form|button|select)\b|\b(?:onClick|onSubmit|onPress|onPressed|handleSubmit)\s*[:=(]|@(?:click|submit)\b|\bon:(?:click|submit)\b",
    "network": r"\b(?:fetch|useQuery|useMutation|useSWR|useFetcher|useFetch|useAsyncData|useLoaderData)\s*[(<]|\baxios[.(]|\b(?:URLSession|HttpClient|ApolloClient|XMLHttpRequest)\b|\b(?:query|mutation)\s+[A-Za-z_]",
    "session": r"\b(?:useAuth|useSession|currentUser|isAuthenticated|isLoggedIn|requireUser|getSession)\b",
    "state": r"\b(?:localStorage|sessionStorage|indexedDB|SharedPreferences|UserDefaults|useOptimistic)\b",
    "background": r"\b(?:WebSocket|EventSource|serviceWorker|setInterval|subscribeTo|WorkManager)\b",
    "mock": r"\b(?:setupWorker|setupServer|MockProvider|fixture|msw|MirageJS)\b",
    "variant": r"\b(?:featureFlag|isLoading|isPending|isError|emptyState|isOffline|AbortController)\b",
}
COMPILED = {key: re.compile(value, re.I) for key, value in PATTERNS.items()}


def inventory(root, limit=2000):
    root = Path(root).resolve(strict=True)
    if not root.is_dir() or not 1 <= limit <= 50000:
        raise ValueError("provide a project directory and a limit from 1 to 50000")
    leads, gaps = [], []
    counts = Counter()
    files = 0

    def unreadable(exc):
        path = Path(exc.filename).relative_to(root).as_posix()
        gaps.append({"file": path, "reason": "directory unreadable"})

    def record(path, line, kind):
        counts[kind] += 1
        if len(leads) < limit:
            leads.append({"file": path, "line": line, "kind": kind})

    for base, dirs, names in os.walk(root, onerror=unreadable):
        here = Path(base)
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in SKIP
                         and not (here / d).is_symlink())
        for name in sorted(names):
            path = here / name
            if name.startswith(".") or path.suffix.lower() not in EXTENSIONS:
                continue
            rel = path.relative_to(root)
            if path.is_symlink() or not path.is_file():
                gaps.append({"file": str(rel), "reason": "non-regular source"})
                continue
            if name.endswith((".min.js", ".bundle.js", ".d.ts")):
                continue
            try:
                with path.open("rb") as stream:
                    raw = stream.read(1_048_577)
                if len(raw) > 1_048_576:
                    gaps.append({"file": str(rel), "reason": "source exceeds 1 MiB"})
                    continue
                lines = raw.decode("utf-8-sig").splitlines()
            except (OSError, UnicodeError):
                gaps.append({"file": str(rel), "reason": "unreadable UTF-8 source"})
                continue
            files += 1
            if (path.stem in {"page", "layout", "route", "+page", "+layout", "+server"}
                    or "pages" in rel.parts or "routes" in rel.parts):
                record(rel.as_posix(), 1, "route-file")
            for lineno, line in enumerate(lines, 1):
                for kind, pattern in COMPILED.items():
                    if pattern.search(line):
                        record(rel.as_posix(), lineno, kind)

    return {"status": "STATIC_LEADS_ONLY", "mode": "LOCAL", "files_read": files,
            "counts": dict(sorted(counts.items())), "leads": leads, "gaps": gaps,
            "omitted_leads": sum(counts.values()) - len(leads),
            "next": "Trace handlers to consumers, routes and mocks. Reconcile runtime and local-only actions in the action ledger."}
