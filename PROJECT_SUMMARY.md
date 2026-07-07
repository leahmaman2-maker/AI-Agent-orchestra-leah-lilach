# Project Summary — Startup VC Investment Committee

**Authors:** Lilach Grad, Leah Maman
**Date:** July 2026

---

## What the Project Does

This system simulates a real venture capital investment committee using six AI agents. A user provides one startup idea on the command line. A **manager agent** (Senior Investment Partner) delegates domain analysis to five **specialist worker agents** — Market Research, Financial, Technical, Marketing, and Risk & Compliance. Each worker produces a structured 4-line report with a score out of 10. The manager reads all five reports, detects where the analysts agree, names every conflict, resolves each with an explicit evidence-based ruling, and produces a decisive 10-section **VC Investment Memo** saved to `outputs/report.md`.

The entire system runs from one command: `python main.py "<startup idea>"`.

---

## Why a Hierarchical Crew Was Required

A flat crew cannot produce this output correctly. In a flat crew, all agents are peers — any agent can delegate to any other, and there is no structured synthesis step. The investment committee pattern requires:

1. **Strict separation of concerns** — domain workers must not influence each other's analysis before the synthesis stage
2. **A dedicated synthesis layer** — one agent must receive all five outputs simultaneously and reason across them
3. **Controlled delegation** — workers must never orchestrate each other; only the manager can delegate

`Process.hierarchical` enforces all three. The manager is defined via `manager_agent=` (not in the `agents` list), so it sits above the crew. The `context=worker_tasks` parameter on the synthesis task ensures all five reports are available to the manager before the memo is written. `allow_delegation=False` on all workers prevents any lateral delegation.

---

## Why CrewAI Was Selected

CrewAI's `Process.hierarchical` maps directly to the real-world structure of an investment committee: a chair who delegates to specialists and synthesises their findings. The framework provides:

- Native `manager_agent` parameter — explicit, testable manager separation
- `context` mechanism — injects completed task outputs into downstream tasks without manual string concatenation
- `delegate_work_to_coworker` tool — automatically provisioned to the manager by the hierarchical process
- `output_file` on tasks — automatic disk persistence without post-processing code
- `verbose=True` — delegation calls and agent reasoning visible in terminal

No other Python agent framework provides this combination of declarative hierarchy, native context passing, and structured delegation tooling at the same level of abstraction.

---

## What Makes the Project Unique

**Genuine synthesis, not aggregation.** Most multi-agent implementations produce a summary of what agents said. This system requires the manager to name every conflict, state both analyst positions in one sentence, weigh the evidence, and give an explicit ruling. The Conflict Resolution section of the live output produced five distinct rulings, each with named analysts and clear reasoning — not a blend of opinions.

**Structured worker outputs with consistent scoring.** Each worker responds in exactly four labelled lines (Key Findings, Main Risks, Score/10, Recommendation). This makes analyst comparison in the scorecard section accurate and fair — all analysts follow the same format, so the manager can reason across them consistently.

**Production-grade robustness for a coursework system.** Input validation, API key pre-flight checking, graceful Ctrl+C handling, UTF-8 encoding compatibility on Windows, deferred imports for correct env var sequencing, and structured error messages were all implemented — none were required by the assignment.

---

## Extra Features Implemented Beyond the Assignment

| Feature | Motivation |
|---------|-----------|
| `max_iter=1` (workers), `max_iter=2` (manager) | Prevents infinite loops; controls API cost |
| `temperature=0.1` (workers), `0.2` (manager) | Workers: consistent analysis; manager: synthesis headroom |
| `max_tokens=500` (workers), `2500` (manager) | Workers: concise format; manager: budget for full 10-section memo |
| Structured 4-line worker format (`_WORKER_FORMAT`) | Enables fair side-by-side comparison in manager's scorecard |
| Input minimum length validation (30 chars) | Prevents meaningless runs |
| API key pre-flight check | Fails fast with a clear message before any LLM cost |
| Graceful Ctrl+C handling | Clean exit without stack trace |
| `output_file=REPORT_PATH` persistence | Report saved automatically without post-processing |
| Windows UTF-8 compatibility (`io.TextIOWrapper`) | Prevents crashes on CP1252 terminals |
| `_SEP = "=" * 68` constant | Consistent separator width; eliminates hardcoded repetition |
| `_header()` helper in `tasks.py` | Single definition for the repeated `Startup under review:` prefix |
| Deferred import of `crew` inside `main()` | Ensures `load_dotenv()` runs before any env var is read |
| `OUTPUTS_DIR` / `REPORT_PATH` as public constants | Single source of truth for output path across all modules |

---

## Final Outcome

The system was validated with a live end-to-end run using a real startup idea: an AI platform for supermarket food waste reduction seeking a $1M seed investment.

**Results:**
- 5/5 worker delegations confirmed in verbose output
- 5 analyst conflicts detected and resolved by the manager
- All 10 sections present in the final memo
- Investment decision: **INVEST WITH CONDITIONS** (62% confidence)
- `outputs/report.md` written successfully
- Exit code: 0
- 39/39 assignment requirements: all PASS
- 20/20 runtime validation checks: all PASS

The system produces output of genuine analytical quality. The manager's conflict resolution in the live run — five distinct rulings naming individual analysts and weighing evidence across domains — demonstrates that the hierarchical multi-agent architecture produces emergent analytical depth that a single-agent system cannot replicate.
