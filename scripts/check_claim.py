#!/usr/bin/env python3
"""check_claim.py — retrieval half of the fact-check-skill.

Given a claim, this script searches the web (no API key needed), fetches the
most relevant pages, and prints a markdown *evidence pack*: source URLs plus
the sentences most relevant to the claim, quoted verbatim.

It does NOT judge the claim. Judging is the agent's job (see SKILL.md):
compare the claim against the evidence, prefer primary sources, and give one
verdict per claim with quotes.

Usage:
    python3 check_claim.py "Epic's first mystery game unlocks Dec 10, 2026"
    python3 check_claim.py --claim "..." --num 5 --out evidence.md
    python3 check_claim.py --claim "..." --query "epic mystery game 2026 date"

Standard library only. No API keys, no accounts.
"""

import argparse
import html as html_mod
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "of", "to", "in", "on", "for", "with", "by", "at", "from", "as",
    "and", "or", "not", "no", "it", "its", "this", "that", "these",
    "those", "will", "would", "can", "could", "has", "have", "had",
    "does", "do", "did", "than", "then", "so", "if", "but", "what",
    "when", "where", "which", "who", "how", "all", "any", "per",
    "de", "la", "el", "en", "y", "que", "los", "las", "un", "una",
}


def terms_of(text):
    """Split text into matchable terms. CJK characters become single terms."""
    terms = set()
    for token in re.findall(r"[A-Za-z0-9]+|[\u4e00-\u9fff]+", text.lower()):
        if re.match(r"^[\u4e00-\u9fff]+$", token):
            terms.update(token)  # each CJK character is a term
        elif token not in STOPWORDS and len(token) > 1:
            terms.add(token)
    return terms


def ddg_search(query, num=5):
    """Search DuckDuckGo Lite (no key). Returns [{title, url}]."""
    url = "https://lite.duckduckgo.com/lite/?q=" + urllib.parse.quote_plus(query)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        page = resp.read().decode("utf-8", "ignore")
    results = []
    seen = set()
    # Lite markup: <a rel="nofollow" href="//duckduckgo.com/l/?uddg=<target>&amp;rut=..." class='result-link'>Title</a>
    # (href before class, mixed quote styles, redirect-wrapped target URL)
    for href, title in re.findall(
        r"""<a[^>]*href=["']([^"']+)["'][^>]*class=['"]result-link['"][^>]*>(.*?)</a>""",
        page, re.S,
    ):
        title = re.sub(r"<[^>]+>", "", title).strip()
        title = html_mod.unescape(title)
        href = html_mod.unescape(href)
        if "uddg=" in href:
            href = urllib.parse.unquote(href.split("uddg=", 1)[1].split("&")[0])
        elif href.startswith("//"):
            href = "https:" + href
        if not href.startswith("http") or "duckduckgo.com" in href:
            continue
        if href in seen:
            continue
        seen.add(href)
        results.append({"title": title or href, "url": href})
        if len(results) >= num:
            break
    return results


def fetch_text(url, max_bytes=200_000):
    """Fetch a page and return (title, plain text). Raises on failure."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read(max_bytes)
        charset = resp.headers.get_content_charset() or "utf-8"
    page = raw.decode(charset, "ignore")
    title = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
    if m:
        title = html_mod.unescape(re.sub(r"\s+", " ", m.group(1))).strip()
    page = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", page, flags=re.S | re.I)
    page = re.sub(r"<[^>]+>", " ", page)
    text = html_mod.unescape(re.sub(r"\s+", " ", page)).strip()
    return title, text


def best_sentences(text, terms, limit=3):
    """Score sentences by how many claim terms they contain."""
    sentences = re.split(r"(?<=[.!?。！？])\s+", text)
    scored = []
    for s in sentences:
        s = s.strip()
        if len(s) < 40 or len(s) > 600:
            continue
        low = s.lower()
        hits = sum(1 for t in terms if t in low)
        if hits:
            scored.append((hits, s))
    scored.sort(key=lambda x: -x[0])
    out, seen = [], set()
    for _, s in scored:
        if s not in seen:
            seen.add(s)
            out.append(s)
        if len(out) >= limit:
            break
    return out


def main():
    parser = argparse.ArgumentParser(
        description="Retrieve web evidence for a claim (no judgement)."
    )
    parser.add_argument("claim", nargs="?", help="the claim to check")
    parser.add_argument("--claim", dest="claim_opt", help="the claim to check")
    parser.add_argument("--query", help="search query (default: the claim)")
    parser.add_argument("--num", type=int, default=5, help="pages to fetch (default 5)")
    parser.add_argument("--out", help="also write the evidence pack to this file")
    args = parser.parse_args()

    claim = args.claim_opt or args.claim
    if not claim:
        parser.error("provide a claim, e.g. check_claim.py \"the sky is blue\"")
    query = args.query or claim
    terms = terms_of(claim)

    lines = [f"# Evidence pack", "", f"**Claim:** {claim}", "",
             f"**Search query:** {query}", ""]
    try:
        results = ddg_search(query, num=args.num)
        if not results:
            # DuckDuckGo sometimes returns an empty page on a first hit;
            # one retry after a short pause usually fixes it.
            time.sleep(3)
            results = ddg_search(query, num=args.num)
    except Exception as e:  # noqa: BLE001 - report, don't crash
        print(f"Search failed: {e}", file=sys.stderr)
        return 2
    if not results:
        lines.append("_No search results._")
    for i, r in enumerate(results, 1):
        lines.append(f"## {i}. {r['title']}")
        lines.append(f"{r['url']}")
        lines.append("")
        try:
            title, text = fetch_text(r["url"])
            quotes = best_sentences(text, terms)
            if quotes:
                for q in quotes:
                    lines.append(f"> {q}")
            else:
                lines.append("_No sentence on this page matched the claim's terms._")
        except Exception as e:  # noqa: BLE001
            lines.append(f"_Could not fetch this page: {e}_")
        lines.append("")
    lines.append("---")
    lines.append("_End of evidence pack. The agent judges the claim against "
                 "these sources; this script makes no verdict._")
    pack = "\n".join(lines)
    print(pack)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(pack + "\n")
        print(f"Saved to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
