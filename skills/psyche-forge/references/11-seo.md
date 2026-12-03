# Search, discoverability and content quality
Apply to public indexable websites, not private dashboards or local-only work. LOCAL: inspect templates, status/redirect rules, canonical generation, semantic HTML, link paths, structured data and sitemap generation offline. Do not require Google accounts, Search Console, remote crawl, paid keyword tools or publishing. STAGING: protected/noindex and never submit sitemap. RELEASE: verify live crawl/index settings and external tools only with permission.

1. Inventory intended indexable URLs by template and purpose. Map user search intent, unique title/description, primary heading, canonical, internal links, breadcrumbs, useful content, correct status and redirect chains. Avoid duplicate doorway pages or keyword stuffing. Robots directives are not access control; keep sensitive pages authenticated.
2. Validate robots.txt, XML sitemap (only canonical indexable URLs, appropriate lastmod), canonical/hreflang consistency, pagination, rendering/hydration, 404/410, redirects and mixed content. Do not accidentally block required assets or canonical pages. Test generated output for each template and locale.
3. Structured data: use applicable Schema.org types with facts visible on page; no fabricated reviews, ratings, prices or authors. Validate syntax and eligibility separately; no guaranteed rich results. Include business identity and clear editorial/contact info where relevant. Content should answer user intent with credible sources, date and ownership where relevant.
4. Performance: measure LCP, INP, CLS with field data where available; lab results are diagnostics. Common good thresholds LCP <=2.5s, INP <=200ms, CLS <=0.1 at 75th percentile; do not claim field performance from Lighthouse only. Optimize real bottlenecks (image sizes, fonts, JS, caching, server response). Respect accessibility.
5. GEO/AEO: clear factual content, crawlable semantic structure, transparent authorship, useful citations and consistent entities. Optional emerging mechanisms such as llms.txt are not guaranteed ranking factors or universal requirements. Do not manufacture backlinks or scrape personal information. Search Console and analytics are optional approved sources, not necessary for local checks.

Output per template: URL/pattern, intended indexability, evidence, issue, severity, fix, regression test, deferred live verification. Distinguish SEO health heuristic from actual ranking or search traffic.

## Template-specific sampling

| Page family | Questions to answer locally | Release-only evidence if requested |
|---|---|---|
| Editorial | Does the rendered page answer the query, identify the author where useful and link to the next relevant page? Check title, heading, image alternatives and publication/update dates against visible facts. | Actual queries and landing-page clicks, compared over a stated period. |
| Catalogue | Compare category, filtered, sorted, paginated, empty and retired URLs. Check internal links and consistent canonical targets. | Search engine selection of representative canonical URLs. |
| Product | Reconcile visible price, currency, availability and variants with generated structured data and server response. Check an unavailable variant and a removed product. | Sample rich-result eligibility and Search Console reports. |
| Local or multilingual | Check locale-specific content, reciprocal hreflang where used, consistent public business details and a reachable fallback locale. | Verified listing data or field performance by region if available. |
| Signed-in/private | Verify access boundaries and absence of private URLs from the public sitemap. | No search submissions for private content. |

For a static generation or SPA change, compare initial HTML, hydrated headings, link hrefs, meta robots and status codes. A JavaScript-rendered error at HTTP 200 can look like a soft 404. Test a nonexistent route. Report field metrics by device and observation window when they actually exist. A single lab trace cannot establish real-user INP or search traffic. Validate JSON-LD syntax, page-to-markup agreement and eligibility as three separate questions.
