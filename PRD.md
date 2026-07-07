# Product Requirements Document
## Startup VC Investment Committee — Multi-Agent AI System

**Authors:** Lilach Grad, Leah Maman
**Date:** July 2026
**Status:** Completed

---

## 1. Product Vision

Build a hierarchical multi-agent AI system that accurately simulates the deliberation of a real venture capital investment committee. Given a plain-language startup description, the system must produce a structured, evidence-based investment recommendation that is the result of genuine multi-agent collaboration — not a single model generating content that looks multi-agent.

The system must demonstrate that CrewAI's hierarchical process enables a manager agent to orchestrate specialist workers, receive their outputs, synthesise disagreements, and deliver one decisive investment memo.

---

## 2. Problem Statement

Evaluating a startup investment requires expertise across multiple distinct domains simultaneously: market sizing, financial modelling, technical feasibility, go-to-market strategy, and regulatory compliance. No single analyst — human or AI — can credibly cover all five with equal depth.

Traditional single-agent AI systems produce monolithic responses that conflate domain expertise, cannot detect cross-domain contradictions, and offer no transparent reasoning trail for why one analyst's view outweighed another's.

This system solves that by:
- Assigning each domain to a specialist agent with a unique backstory and goal
- Routing all specialist outputs through a manager that explicitly names agreements and conflicts
- Requiring the manager to give an explicit ruling for every conflict before issuing a decision

---

## 3. Target Users

| User | Context |
|------|---------|
| **University students** | Demonstrating multi-agent AI system design for coursework |
| **Lecturers / graders** | Evaluating hierarchical CrewAI implementations against assignment criteria |
| **AI/ML practitioners** | Studying CrewAI hierarchical process patterns in a realistic domain |
| **Early-stage founders** | Getting rapid structured feedback on a startup idea before pitching |

---

## 4. Goals

### Primary Goals

- Implement `Process.hierarchical` with exactly 1 manager and 5 workers
- Manager must delegate every domain task — it never performs domain analysis itself
- All 5 worker outputs must flow into the manager via CrewAI's `context` mechanism
- Final output must be a structured 10-section memo that synthesises (not summarises) the worker reports

### Secondary Goals

- Run in under 3 minutes end-to-end
- Produce a readable, professional output suitable for a real VC pitch context
- Save the memo to disk automatically without any post-processing scripts
- Validate inputs and handle all failure modes with clear user-facing messages

---

## 5. Functional Requirements

### FR-01 — Command-line entry point
The system must run with a single command: `python main.py "<startup idea>"`. No additional scripts, configuration steps, or manual stages are required.

### FR-02 — Hierarchical agent process
The system must use CrewAI's `Process.hierarchical`. The manager must be defined via the `manager_agent` parameter, not included in the `agents` list.

### FR-03 — Delegation by manager
The manager agent must have `allow_delegation=True`. All five domain tasks must be delegated to the appropriate specialist via the `delegate_work_to_coworker` tool at runtime.

### FR-04 — No delegation by workers
All five worker agents must have `allow_delegation=False`. No worker may orchestrate another worker.

### FR-05 — Context injection
The synthesis task must have `context=worker_tasks`. All five worker outputs must be available to the manager before the memo is written.

### FR-06 — Structured worker output
Each worker must respond in exactly four labelled lines: Key Findings, Main Risks, Score (integer/10), Recommendation.

### FR-07 — 10-section investment memo
The manager's final output must contain all ten sections in order: Executive Summary, Expert Scorecard, Key Agreements, Conflict Resolution, Top Business Risks, Investment Decision, Funding Recommendation, Required Milestones Before Funding, Confidence Score, Next Actions.

### FR-08 — Explicit conflict resolution
The Conflict Resolution section must name every analyst disagreement, state both positions, weigh the evidence, and give a clear ruling. The manager must never hedge.

### FR-09 — One of three investment decisions
The Investment Decision must be exactly one of: INVEST, PASS, or INVEST WITH CONDITIONS.

### FR-10 — Report persistence
The final memo must be written to `outputs/report.md` automatically via CrewAI's `output_file` parameter.

### FR-11 — Input validation
Input under 30 characters must be rejected with a clear error message before the crew starts.

### FR-12 — API key guard
If no `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` is set, the system must exit with a clear error message before any LLM call is made.

### FR-13 — Graceful interruption
Ctrl+C must be caught and display an informational message, not a stack trace.

### FR-14 — Verbose collaboration logging
`verbose=True` on the Crew must make all delegation calls visible in the terminal during execution.

---

## 6. Non-Functional Requirements

### NFR-01 — Performance
End-to-end execution must complete in under 5 minutes on a standard broadband connection using `claude-sonnet-4-6`.

### NFR-02 — Security
The API key must never appear in any source file. It must be read from `.env` via `python-dotenv`. `.env` must be listed in `.gitignore`.

### NFR-03 — Reliability
LLM execution failures must be caught and wrapped in a `RuntimeError` with a user-readable message. The application must never expose a raw stack trace to the user.

### NFR-04 — Cross-platform compatibility
The application must run on Windows (CP1252 terminals), macOS, and Linux. UTF-8 encoding must be enforced on stdout/stderr before any import that might trigger CrewAI's emoji event bus.

### NFR-05 — Reproducibility
Dependencies must be pinned exactly in `requirements.txt` using `==` version specifiers.

### NFR-06 — Maintainability
Code must be split across four logical modules: `agents.py`, `tasks.py`, `crew.py`, `main.py`. No circular imports. Each module must have a docstring explaining its responsibility.

### NFR-07 — Output path consistency
The `outputs/` path must be defined once (`OUTPUTS_DIR` and `REPORT_PATH` in `tasks.py`) and imported by all other modules that reference it.

---

## 7. User Flow

```
User types:
python main.py "startup description..."
         │
         ▼
Input validation (≥30 chars)
         │
         ▼
API key check
         │
         ▼
Banner printed (model, agent count, startup idea)
         │
         ▼
Crew assembled:
  - 5 worker agents created
  - 1 manager agent created
  - 5 worker tasks created
  - 1 synthesis task created (context = all 5 worker tasks)
         │
         ▼
crew.kickoff() — Process.hierarchical
  Manager picks up Task 1 → delegates to Market Research Analyst
  Manager picks up Task 2 → delegates to Financial Analyst
  Manager picks up Task 3 → delegates to Technical Advisor
  Manager picks up Task 4 → delegates to Marketing Strategist
  Manager picks up Task 5 → delegates to Risk and Compliance Expert
  Manager picks up synthesis task → writes 10-section memo directly
         │
         ▼
Final memo printed to terminal
         │
         ▼
Memo saved to outputs/report.md
         │
         ▼
"Report saved to: ..." printed
```

---

## 8. Success Metrics

| Metric | Target | Actual (live run) |
|--------|--------|-------------------|
| Worker delegations | 5/5 | 5/5 ✅ |
| Output sections produced | 10/10 | 10/10 ✅ |
| Conflicts named and resolved | All named | 5 conflicts resolved ✅ |
| Exit code on success | 0 | 0 ✅ |
| Report file written | Yes | Yes ✅ |
| Runtime | < 5 minutes | ~3 minutes ✅ |
| Assignment requirements | 39/39 | 39/39 ✅ |

---

## 9. Risks

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Manager delegates synthesis task | Medium | Output incomplete | Added "Do not delegate this task." to synthesis description |
| Memo truncated by token limit | High (if limit too low) | Missing sections | Raised manager `max_tokens` to 2500 |
| CP1252 crash on Windows | High | Application unusable | UTF-8 wrapper on stdout/stderr before any import |
| ENV not loaded before agent init | Medium | Wrong model used | Deferred import of `crew` inside `main()` after `load_dotenv()` |
| Worker loops indefinitely | Low | Hang | `max_iter=1` on all workers |
| OpenTelemetry export errors | High (known) | Terminal noise | Non-fatal; CrewAI tracing disabled — error is cosmetic only |

---

## 10. Assumptions

- The user has Python 3.10+ installed
- The user has a valid Anthropic API key with access to `claude-sonnet-4-6`
- The startup idea is provided as free-form text (no structured fields required)
- The system is not expected to persist state across runs (each run is independent)
- The `outputs/` directory is not committed to version control (runtime artefact)

---

## 11. Future Roadmap

| Version | Feature |
|---------|---------|
| v1.1 | Async parallel worker execution using `kickoff_async` |
| v1.2 | Web UI (FastAPI + simple frontend) to submit ideas and view memos |
| v1.3 | Sector-specific agent profiles (fintech, healthtech, climate) |
| v2.0 | Persistent memo storage and cross-run comparison reports |
| v2.1 | Export to PDF directly from the pipeline (no manual conversion) |
| v2.2 | Multi-startup batch mode — rank multiple ideas in one run |
