# Example: Oracle Always Free ARM allowance

**Claim:** Oracle Cloud Always Free includes 4 OCPU and 24 GB of RAM.

**Verdict: False.**

**Deciding quote** (Oracle's own Free Tier documentation, primary source):

> "To continue using your existing Arm-based instances as an Always Free
> user, before your trial ends, ensure that you have no more than 2 OCPUs
> and 12 GB of memory in total across all the OCI Ampere A1 Compute
> instances in your tenancy."

Corroborated by InfoQ (July 2026):

> "Oracle has reduced the Always Free Ampere A1 Compute allowance on
> Oracle Cloud Infrastructure from 4 OCPUs and 24 GB of RAM to 2 OCPUs
> and 12 GB of RAM."

**Why the claim exists:** the old figure is still repeated in tutorials.
One guide from June 2026 still says "up to 4 OCPUs and 24 GB RAM" —
it was published right around the change and never corrected. That is
the "quota changed" pattern: the claim was true, then the vendor
halved the allowance, and stale tutorials kept the old number alive.

**What would change the verdict:** Oracle restoring the old allowance
and updating its FAQ.

Full retrieved evidence: [`oracle-free-tier-arm-evidence.md`](oracle-free-tier-arm-evidence.md)
(retrieved 2026-12-06 with `scripts/check_claim.py`).
