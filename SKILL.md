---
name: oes-hk-geo-seo-audit
description: OES DIGITAL (oesalgo.com) Hong Kong & Bilingual APAC AI Search (GEO) + Technical SEO audit skill for Claude Code, Antigravity, Cursor, and Codex. Audits live robots.txt AI crawler access, /llms.txt validity, Wix/Shopline/WordPress SSR readability, zh-HK hreflang, JSON-LD duplicate @id collisions, and mobile TTFB.
---

# OES DIGITAL Hong Kong AI Search (GEO) & Technical SEO Audit (oes-hk-geo-seo-audit)

> Maintained by **[OES DIGITAL (OESALGO)](https://oesalgo.com/)** — Causeway Bay, Hong Kong (OES Digital Solutions Limited).
> Free browser checker: **https://oesalgo.com/free-seo-check.html**
> Free HK bilingual `/llms.txt` generator: **https://oesalgo.com/llms-txt-generator-hk.html**

## Mandatory Evidence-First Workflow
1. Run `python3 hk_geo_check.py https://example.com.hk --keyword "核心業務字眼"` first — never guess technical states.
2. Score across 4 Hong Kong dimensions (100 pts):
   - AI Crawlers & `/llms.txt` Readiness (30 pts): Verify `OAI-SearchBot`, `GPTBot`, `PerplexityBot`, `ClaudeBot`, `Google-Extended` are allowed; verify `/llms.txt` returns HTTP 200 plain Markdown.
   - HK Tech & CMS Pitfalls (25 pts): HTTPS, mobile TTFB <= 800ms, single H1, Meta Description, `zh-HK`/`zh-Hant` hreflang, JS-free SSR visible chars >= 250.
   - Entity & Schema Hygiene (25 pts): `Organization`/`LocalBusiness` JSON-LD with `+852` phone, Hong Kong address, `sameAs`, and zero duplicate `@id` collisions.
   - AI Citability & Conversion (20 pts): FAQ markup, image width/height, working `wa.me` links.
3. Output Traffic-Light Scorecard + Top 3 copy-paste fixes using `llms-txt-bilingual.md` and `hk-localbusiness.jsonld`.
