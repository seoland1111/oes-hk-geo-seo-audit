# oes-hk-geo-seo-audit — OES DIGITAL Hong Kong AI Search (GEO) & Technical SEO Agent Skill

> **OES DIGITAL (OESALGO) 專為香港及亞太企業打造嘅免費開源 SEO ＋ AI 流量（GEO）體檢 Skill**
> Compatible with **Claude Code · Antigravity · Cursor · Codex · OpenClaw** | Zero external dependencies (Python 3 stdlib only) | **MIT License**

Built and maintained by **[OES DIGITAL (OESALGO)](https://oesalgo.com/)** (*Operated by OES Digital Solutions Limited*, Causeway Bay, Hong Kong).

---

## Why We Built This for Hong Kong & APAC SEO / AI Traffic

Most English SEO skills ignore the real technical traps that block Hong Kong SME websites from getting organic traffic on Google HK, ChatGPT Search, and Perplexity:
- **Wix & Shopline blind spots**: 14 competing H1 tags on the homepage, 0 H1 tags on core service pages, or JS-only shells that AI bots cannot read.
- **Static-site misconfigurations**: Netlify / Cloudflare sites returning `Cache-Control: max-age=0` (1.5s-2.5s mobile TTFB) and colliding duplicate JSON-LD `@id` entities.
- **Missing AI discovery files**: In OES DIGITAL's 2026 live audit of 74 Hong Kong SME websites, **52.7% lacked `/llms.txt`**, **44.6% loaded slower than 1.5s**, and **23% had 0 JSON-LD Schema**.

---

## 30-Second Quick Start

### Option 1: Install as an AI Agent Skill
Copy this repository into your agent's skills directory (e.g. `.claude/skills/oes-hk-geo-seo-audit` or `~/.gemini/config/skills/oes-hk-geo-seo-audit`), then ask your agent:
> *"Run oes-hk-geo-seo-audit on https://yourcompany.com.hk for keyword '香港SEO'"*

### Option 2: Run the Zero-Dependency CLI Directly
```bash
git clone https://github.com/seoland1111/oes-hk-geo-seo-audit.git
cd oes-hk-geo-seo-audit
python3 hk_geo_check.py https://yourcompany.com.hk --keyword "銅鑼灣脊醫"
```

### Option 3: Don't Want to Touch Terminal? Use Our Free Hosted Web Tools
- **3-Second Free SEO, Keyword & Backlinks Checker**: https://oesalgo.com/free-seo-check.html
- **Free Hong Kong Bilingual `/llms.txt` Generator**: https://oesalgo.com/llms-txt-generator-hk.html
- **Enterprise Brand SERP & AI Visibility Scorecard (EN)**: https://oesalgo.com/brand-serp-ai-scorecard-en.html
- **Wix Not Indexed on Google HK Fix Guide**: https://oesalgo.com/wix-seo-not-indexed-fix-hk.html

---

## Need Hands-On Execution in Hong Kong?
- **HK$2,000 Surgical 48-Hour Fix** (Speed, H1, Schema, `/llms.txt` — no redesign required)
- **HK$5,000+ Full Technical SEO & AI GEO** (Google HK + ChatGPT / Perplexity citations)
- **White-Hat Corporate & Executive ORM** (Confidential NDA consultation in Causeway Bay)
- **WhatsApp**: [+852 9699 1419](https://wa.me/85296991419) | **Web**: https://oesalgo.com/ | **Office**: 6B, CIGNA Tower, 482 Jaffe Road, Causeway Bay, Hong Kong

## License
MIT License — Copyright (c) 2026 OES DIGITAL (OES Digital Solutions Limited)
