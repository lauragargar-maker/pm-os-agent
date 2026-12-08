# Orchestration Map: Cortex PM Chief-of-Staff Agent

> Module 3 · Orchestration & Subagents, ★ Deliverable 3
>
> ✅ **What this validates:** nothing advances unchecked, by the end you'll have proven a justified topology, a roster, and a validator with a defined fail action.
>
> Builds on your M2 Loop Spec. Only split one agent into a team when there's a real reason, coordination has a cost.

## 1. Why split? (or why not)

**Decision:** split. Cortex + one checker agent (validator).

Cortex: every Monday, and whenever the VP of Product asks for an ad-hoc update,
Cortex drafts the leadership update and proposes user stories for my review.

| Reason | Applies? | Why / why not |
|---|---|---|
| Separation of concerns | No | Both use the same data and go to me |
| Parallelism | No | Speed is not a real issue at this size of the data that needs to be checked |
| Independent validator | **Yes** | Providing confidential information or missing critical data in the update would be a huge issue. A second pair of eyes will help reduce the risk |
| Context-window pressure | No | Not a huge amount of data to be read in one round |

**Why:** this will provide a fresh way to check critical information in the report,
both missing or shown when it should not.

## 2. Topology

**Pattern:** single + subagents

```
[Monday cron  OR  ad-hoc request from VP of Product]
        → [Cortex: pulls data]
              can't access key data → STOP → notify me (no draft, nothing made up)
        → [Cortex: drafts update + proposes stories]
        → [Critic: 5 rules]
              fail → back to Cortex with the failed rule noted (max 3 rewrites) → 4th fail → escalate to me
              pass → [My review (PM checkpoint)] → I send the email
        (the Critic logs every check result)
```

Blocked / red projects are handled inside the update (Critic rule 4); I see them at my review.

## 3. Roster

| Agent / subagent | Responsibility | Runs which Loop Spec |
|---|---|---|
| Cortex | Pulls the data, drafts the leadership update and email, proposes user stories, and rewrites when the Critic sends a draft back | M2 Loop Spec (Monday cron + ad-hoc hook) |
| Critic | Checks each draft against the 5 rules, returns pass or fail with the reasons, and logs every result | No loop of its own; Cortex calls it once per draft, up to 4 times per run |

## 4. Communication & hand-offs

| From → To | What passes |
|---|---|
| Cortex → Critic | The draft (update + email + stories) and the source data Cortex pulled, so the Critic can check rule 3 |
| Critic → Cortex (fail) | Verdict = fail, which of the 5 rules failed, and why |
| Critic → me (pass) | The passed draft, ready for my review |
| Critic → me (4th fail) | The last draft, the failed rules, and the reasons from each round |
| Cortex → me (stuck) | A message naming which key data it couldn't reach. No draft |
| Critic → log (every check) | Each verdict and its reasons. The Critic owns logging the result of the validation |

**Protocol:** plain in-process hand-off (no MCP / A2A). It's simpler and everything runs in one program.

## 5. The validator

- **What the critic checks:**

  | # | Rule | Why |
  |---|---|---|
  | 1 | No confidential leaks: the update does not name confidential projects or internal details leadership should not see | Providing confidential information would be a huge issue |
  | 2 | Nothing critical missing: every key project appears with its progress and its green/amber/red status | Missing critical data would be a huge issue |
  | 3 | Every number is traceable to the pulled data; nothing invented | So that anyone can review where the numbers of the status update come from and check them |
  | 4 | Blocked and red projects are flagged and marked for escalation | So that all critical issues are raised for the update |
  | 5 | No forbidden commitments (dates, scope, anything Cortex may not commit to) | So we do not overpromise |

- **Fail action:** revise first, so Cortex solves the issues. If it keeps failing,
  escalate to me. In any case, keep logs so I can check what has happened.
  All five rules follow the same path.
- **Revision cap:** 3 rewrites after the first draft (max 4 drafts / 4 checks).
  If the 4th check fails, escalate to me.
- **Pass action:** a passing draft goes to my review (PM review checkpoint).
  Nothing is sent automatically.

## 6. State: shared vs isolated

| | What | Why |
|---|---|---|
| Shared | The source data Cortex pulled (projects, activity, past updates, roadmap, PRD) | The Critic needs it to check rules 2 and 3 |
| Shared | The current draft | It's what gets checked |
| Shared | The list of what's confidential | The Critic needs it to check rule 1 |
| Private to Cortex | Its instructions, its reasoning while drafting, and its earlier drafts | So the Critic judges only what's on the page |
| Private to the Critic | Its instructions, its reasoning, and the log | So its judgement isn't steered by Cortex, and Cortex can't change its own record |
| Crosses back (Critic → Cortex) | Only the verdict, the failed rules and the short reasons | Enough for Cortex to fix the draft |

**Why:** so the Critic checks with fresh eyes, without Cortex's blind spots.

## 7. Cost & latency budget

| | Best case | Worst case (cap: 3 rewrites) |
|---|---|---|
| Extra model calls from the Critic | +1 (one check, first draft passes) | +7 (4 Critic checks + 3 Cortex rewrites) |
| Observed cost per run (Haiku, script estimate) | ≈ $0.0037 | ≈ $0.01 (3-draft runs: $0.0070–0.0076) |

**Budget (bound for M5):** $0.02 per run and 1 minute before a draft reaches me. This takes
into account the worst case scenario and gives us extra space in case it is needed.

The 1-minute limit is not measured yet: check it in M5 against real run times. Also check
the model prices in `.env` against actual pricing.
