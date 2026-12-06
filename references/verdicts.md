# Verdicts and source hierarchy

## Verdict taxonomy

Use exactly one of these per checkable claim.

| Verdict | Meaning | When to use |
|---|---|---|
| **Supported** | A primary source says it, in these words. | Official docs, the vendor's FAQ, the original paper, or the store's own feed confirms the claim. |
| **Mostly true** | The core fact is right, a detail is off. | Name the wrong detail and quote the correction. |
| **Misleading** | True in a narrow sense, wrong as stated. | E.g. a figure from the author's own test presented as typical, or a date from last year presented as this year's. |
| **False** | A primary source contradicts it. | Quote the contradiction. |
| **Unverifiable** | No primary source could be reached. | The search came back empty, the page is gone, or only social posts repeat it. Never upgrade this to Supported, never downgrade it to False. |

## Source hierarchy

1. The primary source itself (official docs, vendor FAQ, original paper,
   the store's own promotions feed).
2. The vendor's own announcement or changelog.
3. Reputable reporting that quotes the primary source.
4. Aggregators and round-ups.
5. Social posts. A post is a lead, never proof on its own.

## Worked patterns

- **A quota changed.** "Oracle free tier is 4 OCPU / 24 GB" was true until
  June 2026, when Oracle halved the ARM allowance to 2 OCPU / 12 GB. The
  verdict is **False** today; quote the current FAQ, and note the old figure
  and its date so the user sees why the claim exists.
- **A date from last year.** A calendar note saying "last year it started
  Dec 12" is not evidence for this year. Check this year's feed or
  announcement; if none exists, the verdict is **Unverifiable**.
- **A figure from one person's test.** "921 Mbps, 8K loads instantly" from
  a tutorial author's own gigabit connection is **Misleading** as a general
  claim. Quote the author's setup if it is stated.
