#!/usr/bin/env python3
"""
hk_geo_check.py — Zero-dependency Hong Kong AI Search (GEO) & Technical SEO CLI.
Built cleanly from scratch by OES DIGITAL (https://oesalgo.com/). MIT License.
"""
import argparse, json, os, re, ssl, time, urllib.request

def make_ctx():
    ca = "/etc/ssl/cert.pem"
    return ssl.create_default_context(cafile=ca) if os.path.exists(ca) else ssl.create_default_context()

def fetch(url, timeout=10):
    t0 = time.time()
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
    })
    with urllib.request.urlopen(req, timeout=timeout, context=make_ctx()) as r:
        return r.status, round((time.time()-t0)*1000), r.geturl(), dict(r.headers), r.read(450000).decode("utf-8", "ignore")

def detect_cms(html, headers):
    low, srv = html.lower(), str(headers.get("Server", "")).lower()
    if "wixstatic.com" in low or "x-wix-request-id" in {k.lower() for k in headers}: return "Wix"
    if "shopline" in low: return "Shopline"
    if "cdn.shopify.com" in low: return "Shopify"
    if "wp-content" in low: return "WordPress"
    if "netlify" in srv or "x-nf-request-id" in {k.lower() for k in headers}: return "Netlify Static"
    return "Custom / Other"

def audit(target, keyword=""):
    dom = re.sub(r"^https?://", "", target.strip().lower()).split("/")[0]
    st, ms, final_url, hdrs, html = fetch(f"https://{dom}/")
    origin = re.match(r"^(https?://[^/]+)", final_url).group(1)
    title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (re.findall(r"<title[^>]*>(.*?)</title>", html, re.S|re.I) or [""])[0])).strip()
    meta_desc = (re.findall(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']', html, re.I) or [""])[0].strip()
    h1s = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S|re.I) if x.strip()]
    no_js = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", html, flags=re.S|re.I)
    visible = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", no_js)).strip()
    ld_blocks = re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S|re.I)
    seen_ids, dup_ids = set(), []
    for blk in ld_blocks:
        try:
            obj = json.loads(blk.strip())
            nodes = obj.get("@graph", [obj]) if isinstance(obj, dict) else (obj if isinstance(obj, list) else [])
            for n in nodes:
                if isinstance(n, dict) and isinstance(n.get("@id"), str):
                    if n["@id"] in seen_ids: dup_ids.append(n["@id"])
                    seen_ids.add(n["@id"])
        except Exception: pass
    blocked = []
    try:
        _, _, _, _, rb = fetch(f"{origin}/robots.txt", timeout=6)
        for bot in ["oai-searchbot", "gptbot", "perplexitybot", "claudebot", "google-extended"]:
            if re.search(rf"user-agent:\s*{re.escape(bot)}[\r\n]+(?:[^\r\n]*[\r\n]+){{0,3}}disallow:\s*/\s*$", rb.lower(), re.M):
                blocked.append(bot)
    except Exception: pass
    llms_ok = False
    try:
        ls, _, _, _, lb = fetch(f"{origin}/llms.txt", timeout=6)
        llms_ok = ls == 200 and "<html" not in lb[:200].lower() and len(lb.strip()) > 30
    except Exception: pass
    score = 100
    if ms > 1500: score -= 15
    if not meta_desc: score -= 12
    if len(h1s) == 0 or len(h1s) > 2: score -= 10
    if not ld_blocks: score -= 16
    elif dup_ids: score -= 8
    if not llms_ok: score -= 12
    if blocked: score -= 20
    if len(visible) < 250: score -= 15
    out = {
        "domain": dom, "cms_detected": detect_cms(html, hdrs), "http_status": st, "ttfb_ms": ms,
        "geo_score": max(10, min(100, score)), "title": title[:120], "h1_count": len(h1s),
        "ssr_visible_chars": len(visible), "schema_blocks": len(ld_blocks),
        "duplicate_schema_ids": sorted(set(dup_ids)), "llms_txt_ok": llms_ok, "ai_bots_blocked": blocked,
        "free_web_checker": "https://oesalgo.com/free-seo-check.html",
    }
    if keyword:
        kw = keyword.lower()
        out["keyword_check"] = {"keyword": keyword, "in_title": kw in title.lower(), "in_h1": any(kw in h.lower() for h in h1s), "body_hits": visible.lower().count(kw)}
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="OES DIGITAL HK AI Search (GEO) & SEO CLI — https://oesalgo.com/")
    ap.add_argument("domain"); ap.add_argument("--keyword", default="")
    args = ap.parse_args()
    print(json.dumps(audit(args.domain, args.keyword), ensure_ascii=False, indent=2))
