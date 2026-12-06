---
name: fact-check-skill
version: "0.1.0"
description: "Check a claim against primary sources on the web: extract what is actually checkable, retrieve evidence, and give a verdict per claim with verbatim quotes. Use when the user asks whether something is true, sends a post or tutorial to vet, or quotes a figure, date, or 'official' statement."
argument-hint: 'fact-check "Epic mystery games start Dec 10, 2026" | fact-check "Oracle free tier is 4 OCPU 24GB"'
allowed-tools: Bash, Read
homepage: https://github.com/kevinconnor147/fact-check-skill
repository: https://github.com/kevinconnor147/fact-check-skill
author: Kevin Connor
license: MIT
user-invocable: true
metadata:
  tags:
    - fact-check
    - verification
    - research
    - misinformation
---

# fact-check-skill

Check a claim against what primary sources actually say. The skill retrieves
evidence; the agent judges it. Never assert a verdict the retrieved sources
do not support.

## When to use

- The user asks "is this true?", "really?", or sends a post, screenshot, or
  tutorial to vet.
- A claim carries a checkable fact: a number, a date, a price, a quota, a
  named feature, or an "official" statement.
- Do NOT use it for opinions, predictions, or taste ("is this a good game?").
  Say so and stop.

## Workflow

### 1. Split the claim into checkable pieces

Break the input into one fact per line. Drop opinions, adjectives, and
predictions. If nothing checkable remains, say so and stop.

Example: "Oracle free tier gives 4 OCPU 24GB forever, the best free VPS" →
checkable: "Oracle Always Free ARM is 4 OCPU / 24 GB". The rest ("best",
"forever") is not checkable.

### 2. Retrieve evidence

Preferred order:

1. **A search API the agent already has** (for example Firecrawl search, or
   the agent's own web search) — best quality, use it first when available.
2. **The bundled script** (`scripts/check_claim.py`, stdlib only, no key):
   `python3 scripts/check_claim.py --claim "<claim>" --num 5`. It searches,
   fetches the top pages, and prints an evidence pack of quoted sentences.
   Use it when no search API is available, or to get a second, independent
   retrieval.

Always fetch the source pages, never judge from search snippets alone.
If a page cannot be fetched, say so and do not count it as evidence.

### 3. Judge against the source hierarchy

Prefer, in order:

1. The primary source itself (official docs, the vendor's FAQ, the original
   paper, the store's own feed).
2. The vendor's own announcement or changelog.
3. Reputable reporting that quotes the primary source.
4. Aggregators and round-ups.
5. Social posts. A post is a lead, never proof on its own.

A claim that matches a primary source is **Supported**. A claim that matches
only an aggregator or a post is, at best, **Unverified** — say which primary
source would settle it.

### 4. Give one verdict per claim

Use the taxonomy in `references/verdicts.md`. Every verdict needs:

- the verdict word,
- one verbatim quote that decides it, with the source URL,
- one line saying what would change the verdict (for example "if Oracle's
  FAQ is updated").

If the evidence is thin, the verdict is **Unverifiable** — never upgrade it
to Supported because the claim "sounds right", and never downgrade it to
False because the search came back empty. An empty search proves nothing.

## Rules

- Quote verbatim. Never paraphrase a number, a date, or a quota.
- Dates: state the timezone and the date the source was read. A fact that
  was true last year may not be true now; check the source's date.
- Conflicts: if sources disagree, show both and say which one is primary.
- Do not reproduce verification codes, private credentials, or paywalled
  full text. Short quotes for verification are fine.
- Keep the answer short: verdict first, quote second, caveat last.
