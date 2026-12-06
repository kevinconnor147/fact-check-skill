# fact-check-skill

[中文版](README.zh-CN.md)

Check a claim against primary sources on the web, and give a verdict per
claim with verbatim quotes. Built for AI assistants (Claude Code, Grok, and
any agent that can read a `SKILL.md`).

## What it does

1. Splits a claim into checkable facts.
2. Retrieves evidence — a search API when the agent has one, otherwise the
   bundled script (`scripts/check_claim.py`, standard library only, no key).
3. Judges each fact against the source hierarchy (primary source first) and
   returns one of: **Supported / Mostly true / Misleading / False /
   Unverifiable**, each with a quote and a source URL.

It never asserts a verdict the retrieved sources do not support, and an
empty search is reported as **Unverifiable**, never as proof the claim is
false.

## Install

**Claude Code:**

```bash
cp -r fact-check-skill ~/.claude/skills/fact-check-skill
```

**Other agents:** copy the folder into your agent's skills directory. The
only requirement is that the agent can read `SKILL.md` and run Python 3.

## Use

Ask the agent to check something:

```
fact-check "Epic's first holiday mystery game unlocks Dec 10, 2026"
```

Or run the retrieval half directly:

```bash
python3 scripts/check_claim.py --claim "Oracle free tier is 4 OCPU 24GB" --num 5
```

The script prints a markdown evidence pack (sources + quoted sentences).
The agent judges the claim against it.

## Example

Claim: "Oracle Cloud Always Free includes 4 OCPU and 24 GB of RAM."

Verdict: **False.** Oracle halved the ARM allowance in June 2026; the
current FAQ allows 2 OCPU / 12 GB. See
[`examples/oracle-free-tier-arm.md`](examples/oracle-free-tier-arm.md) for
the full evidence pack and quotes.

## Files

- `SKILL.md` — the skill definition: workflow, source hierarchy, rules.
- `scripts/check_claim.py` — retrieval script (stdlib only, no API key).
- `references/verdicts.md` — verdict taxonomy and worked patterns.
- `examples/` — two worked checks with real retrieved evidence.

## License

MIT. See [LICENSE](LICENSE).
