# Agent Line Map: Cortex PM Chief-of-Staff Agent

> Module 1 · The Agent Line
>
> ✅ **What this validates:** every risky action has a clear owner, by the end you'll have proven an above/below-the-line map with HITL checkpoints, scored on reversibility, blast radius, and measurability.

## The workflow, decision by decision

List every discrete decision or action in your agent's workflow, then score each one and place it **above** the line (a human owns it) or **below** (the agent owns it). Borderline calls get an HITL checkpoint.

| Decision / action | Reversibility (H/M/L) | Blast radius (H/M/L) | Measurability (H/M/L) | Above / Below | HITL? |
|---|---|---|---|---|---|
| 1. Pull project state + activity | H | L | H | Below | · |
| 2. Decide relevant context | H | M | L | Above | required |
| 3. Draft the update | H | L | M | Below | spot-check |
| 4. Decide tone / commitment level | L | H | M | Above | required |
| 5. Flag at-risk / escalation | H | L | H\* | Below | spot-check (until flagging is rule-based) |
| 6. Choose what to escalate | L | H | L | Above | required |
| 7. Propose a story batch (capped) | H | L | M | Below | required |
| 8a. Post a routine update | L | M | H† | Above | required |
| 8b. Approve a company-wide update | L | H | M‡ | Above | required |

\* Assumes flags are set in a near-deterministic way, based on rules.
† Scores the act of posting only. Content accuracy is covered by #2–#4.
‡ Approval includes judging whether the message is right for the whole company, which is harder to verify than the act of posting.

## Agent anatomy (sketch)

- **Model:** _your default fast model + when you escalate to a frontier model, and why_
- **Tools:** _project + activity lookup (read) · past-update search · roadmap · team norms · story proposal (capped) …_
- **Memory:** _what persists across runs (roadmap, decisions, norms) vs. purged_
- **Loop:** _placeholder, defined in M2 loop-spec.md_
- **Bounds:** _placeholder, defined in M5 bounds-and-evals.md_
- **Evals:** _placeholder, defined in M5 bounds-and-evals.md_

## The golden rule, applied

_One sentence per above-the-line decision: why it stays human (which of reversibility / blast radius / measurability failed)._

## Hardest call

_Your toughest "above vs below" decision and how you resolved it. (Share this in `#cohort-channel`.)_
