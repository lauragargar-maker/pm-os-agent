# Loop Spec: Cortex PM Chief-of-Staff Agent

> Module 2 · Loop Engineering, ★ Deliverable 2
>
> ✅ **What this validates:** the agent knows when to run and when to stop, by the end you'll have proven a one-page Loop Spec with a trigger, a definition of "done," and explicit stop conditions.
>
> Your one-page blueprint for how the work you handed to the agent (M1) actually *runs*.
> An agent is just a prompt that fires itself, this spec says when it fires, what "done" means, and what it needs to do the job. Living document; refine as the course progresses.

## 1. Trigger & loop type

**Chosen type:** cron + hook

Cron: every Monday morning, to get ready for the weekly leadership meeting on Tuesdays.
Hook: in case the VP of Product asks for an ad-hoc update.

## 2. Goal / definition of done

Status update including the main progress in the key projects, the green/amber/red
signal, the specific proposed user stories, and the message to share with leadership
via email (not sent until validated by a human).

## 3. Stop conditions

| Condition | What it looks like | What happens |
|---|---|---|
| **Success** | The first draft is ready, including the tone and commitments | Queued for my review; nothing sent |
| **Stuck / give up** | The agent cannot access any of the key input data | Stop and notify me. Do not write with what it has at hand, nor make things up |
| **Escalate to human** | A project is identified as blocked, or a project is signaled as red | Flag it to me (HITL checkpoint) |

## 4. State

_What persists across iterations, and what's the scope? (e.g. per-project context and last week's update; no cross-project confidential leakage.)_

## 5. The five things a loop can lean on

_`state` is always-on. `connectors` only if you already have one wired (e.g. a Jira key or Google MCP), otherwise just note it as a plan. `skills`, `subagents`, `work tree` scale with autonomy; "not needed yet, because…" is a valid answer._

| Component | For Cortex |
|---|---|
| **Work tree** (isolated workspace per run, a git worktree) | _…_ |
| **Skills** (reusable capabilities) | _…_ |
| **Plugins / connectors** (tools & access, optional if you don't have one yet) | _…_ |
| **Subagents** (independent check when the loop can't grade itself) | _placeholder → M3 orchestration-map.md_ |
| **State tracking** | _…_ |

> Context plan (M4) and the hand-off to bounds & evals (M5) come in later modules, you'll add them to their own deliverables then, not here.

## Link to live loop

_[path to your agent in `00-build/`]_
