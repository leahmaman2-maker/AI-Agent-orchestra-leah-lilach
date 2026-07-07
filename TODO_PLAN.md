# Development Plan — Startup VC Investment Committee

**Authors:** Lilach Grad, Leah Maman
**Date:** July 2026

All items below reflect the complete development history of the project from initial planning through final submission.

---

## Phase 1 — Initial Planning

- [x] Define the investment committee concept (simulate a VC committee with domain experts)
- [x] Identify the five specialist domains: Market, Financial, Technical, Marketing, Risk & Compliance
- [x] Decide on a single CLI entry point (`python main.py "<startup idea>"`)
- [x] Confirm CrewAI as the orchestration framework
- [x] Confirm Anthropic Claude as the LLM provider
- [x] Select `Process.hierarchical` as the required process type
- [x] Define output format: structured 10-section VC Investment Memo

---

## Phase 2 — Architecture Decisions

- [x] Choose `manager_agent` parameter (not `manager_llm`) for explicit manager control
- [x] Decide to keep manager outside the `agents=[]` list
- [x] Decide on `context=worker_tasks` for the synthesis task — inject all 5 reports
- [x] Plan module split: `agents.py` / `tasks.py` / `crew.py` / `main.py`
- [x] Decide on `output_file=REPORT_PATH` for automatic report persistence
- [x] Decide on deferred import pattern: `from crew import ...` inside `main()` after `load_dotenv()`
- [x] Choose `python-dotenv` for environment variable management
- [x] Design import flow: `main.py` → `crew.py` → `agents.py` + `tasks.py` (no circular imports)
- [x] Decide public constants `OUTPUTS_DIR` / `REPORT_PATH` in `tasks.py` (single source of truth)

---

## Phase 3 — Agent Design

- [x] Define `create_market_analyst()` — 12-year veteran, TAM skepticism, market timing focus
- [x] Define `create_financial_analyst()` — former CFO + investment banker, LTV:CAC and burn focus
- [x] Define `create_technical_advisor()` — former CTO, 200+ startup reviews, moat assessment
- [x] Define `create_marketing_strategist()` — former VP Marketing, 3 B2B SaaS companies, ICP and channel focus
- [x] Define `create_risk_expert()` — 150+ startup guide, GDPR/CCPA/EU AI Act specialist
- [x] Define `create_investment_manager()` — Senior Partner, 20 years, 12 unicorns, synthesis and conflict resolution focus
- [x] Set `allow_delegation=False` on all 5 workers
- [x] Set `allow_delegation=True` on manager
- [x] Set `max_iter=1` on workers (one shot — no retry loops)
- [x] Set `max_iter=2` on manager (may self-correct once)
- [x] Set `temperature=0.1` on workers (consistent, focused)
- [x] Set `temperature=0.2` on manager (synthesis headroom)
- [x] Set `max_tokens=500` on workers (structured 4-line format)
- [x] Set `max_tokens=2500` on manager (full 10-section memo budget)
- [x] Set `verbose=False` on workers (reduce terminal noise)
- [x] Set `verbose=True` on manager (show delegation flow and final answer)
- [x] Implement `_worker_llm()` and `_manager_llm()` factory functions
- [x] Support `MODEL` and `MANAGER_MODEL` env vars for model override

---

## Phase 4 — Task Design

- [x] Define `create_market_task()` — TAM/SAM, customer pain, top 3 competitors, timing
- [x] Define `create_financial_task()` — revenue model, unit economics, burn, break-even
- [x] Define `create_technical_task()` — MVP feasibility, ML/AI requirements, moat
- [x] Define `create_marketing_task()` — ICP, PMF signals, acquisition channels, positioning
- [x] Define `create_risk_task()` — GDPR, CCPA, EU AI Act, cybersecurity, operational risk
- [x] Define `_WORKER_FORMAT` — shared 4-line reply format appended to all worker task descriptions
- [x] Define `_WORKER_EXPECTED_OUTPUT` — shared expected_output string for all worker tasks
- [x] Extract `_header()` helper — eliminates repeated `f"Startup under review: {startup_idea}\n\n"` across 6 functions
- [x] Define `create_synthesis_task()` — all 10 sections listed, `context=worker_tasks`, `output_file=REPORT_PATH`
- [x] Add "Do not delegate this task." to synthesis task description (prevents manager from delegating the memo)
- [x] Add "Synthesise; do not copy analyst text verbatim." to synthesis task description

---

## Phase 5 — Crew Implementation

- [x] Implement `StartupAnalysisCrew` class with `__init__(startup_idea)` and `run() -> str`
- [x] Assemble crew: 5 workers in `agents=[]`, manager in `manager_agent=`
- [x] Pass `[*worker_tasks, synthesis_task]` as the full task list
- [x] Set `process=Process.hierarchical`
- [x] Set `verbose=True` on the Crew object
- [x] Call `crew.kickoff()` and return `result.raw`
- [x] Wrap execution in `try/except Exception` → raise `RuntimeError` with user-readable message
- [x] Call `os.makedirs(OUTPUTS_DIR, exist_ok=True)` before kickoff
- [x] Import `OUTPUTS_DIR` from `tasks.py` (not duplicated in `crew.py`)

---

## Phase 6 — Entry Point and UX

- [x] Implement `main.py` module-level UTF-8 wrapper (`io.TextIOWrapper`) for Windows CP1252 compatibility
- [x] Call `load_dotenv()` before any import that reads env vars
- [x] Implement `_validate_input()` — minimum 30 chars, clear error and `sys.exit(1)` on failure
- [x] Implement `_check_api_key()` — checks `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`, clear error on failure
- [x] Implement `--help` / `-h` flag — prints module docstring
- [x] Print startup banner (`_BANNER`) with agent counts and model
- [x] Print final memo with separator lines
- [x] Print report path: `Report saved to: {REPORT_PATH}`
- [x] Handle `RuntimeError` from crew — print `[ERROR]` and `sys.exit(1)`
- [x] Handle `KeyboardInterrupt` — print `[INFO]` and `sys.exit(0)`
- [x] Introduce `_SEP = "=" * 68` constant — single source of truth for separator width (eliminates 66 vs 68 inconsistency)

---

## Phase 7 — Configuration Files

- [x] Create `requirements.txt` with exact pins: `crewai[anthropic]==1.15.1`, `python-dotenv==1.0.1`
- [x] Create `.env.example` with safe template (no real keys)
- [x] Create `.gitignore` with `.env`, `outputs/`, `__pycache__`, `.venv`, `.crewai`, OS artefacts
- [x] Verify `outputs/` is git-ignored (generated reports are runtime artefacts)

---

## Phase 8 — Testing and Validation

- [x] Run structural audit — verify all agents/tasks/crew properties without LLM calls
- [x] Run end-to-end validation with food waste startup idea
- [x] Confirm 5/5 worker delegations visible in verbose output
- [x] Confirm all 10 sections present in manager synthesis output
- [x] Confirm `outputs/report.md` written with complete content
- [x] Confirm exit code 0 on success
- [x] Verify 20/20 runtime checks pass
- [x] Verify 39/39 assignment requirements pass

---

## Phase 9 — Bug Fixes and Performance Improvements

- [x] **Fix: synthesis memo truncated at section 4** — raised manager `max_tokens` from 1200 → 2500
- [x] **Fix: manager delegates synthesis task** — added "Do not delegate this task." to synthesis description
- [x] **Fix: CP1252 crash on Windows** — added UTF-8 wrapper on stdout/stderr before any import
- [x] **Fix: env vars not available when agents initialise** — deferred `from crew import ...` inside `main()` after `load_dotenv()`
- [x] **Fix: `_OUTPUTS_DIR` / `_REPORT_PATH` were private** — made them public constants (`OUTPUTS_DIR`, `REPORT_PATH`) in `tasks.py`
- [x] **Fix: `outputs/` not in `.gitignore`** — added `outputs/` entry
- [x] **Fix: banner width inconsistency** — introduced `_SEP = "=" * 68`; banner was 66 wide, separator was 68
- [x] **Fix: repeated header string in 6 task functions** — extracted `_header()` helper

---

## Phase 10 — Extra Improvements Beyond Assignment Requirements

- [x] **`max_iter` caps** — assignment did not specify iteration limits; added `max_iter=1` (workers) and `max_iter=2` (manager) to prevent infinite loops and control cost
- [x] **`temperature` tuning** — assignment did not specify temperature; set 0.1 (workers) for consistency, 0.2 (manager) for synthesis headroom
- [x] **`max_tokens` budget** — assignment did not specify token limits; sized 500 (workers) and 2500 (manager) for appropriate scope
- [x] **Structured 4-line worker format** — assignment did not specify worker output format; added `_WORKER_FORMAT` and `_WORKER_EXPECTED_OUTPUT` to enforce structured, comparable outputs
- [x] **Input minimum length validation** — assignment did not require this; added 30-char minimum with clear error message
- [x] **API key pre-flight check** — assignment did not require this; added `_check_api_key()` before crew starts
- [x] **Graceful Ctrl+C handling** — assignment did not require this; added `KeyboardInterrupt` handler
- [x] **`output_file` persistence** — assignment did not require disk persistence; added `output_file=REPORT_PATH` on synthesis task
- [x] **Report path notification** — assignment did not require this; prints exact path after run completes
- [x] **Windows UTF-8 compatibility** — assignment did not require this; added wrapper to prevent crashes on Windows terminals
- [x] **Deferred import pattern** — added to ensure env vars are loaded before any module that reads them

---

## Phase 11 — Documentation

- [x] Write `README.md` — architecture, agents, setup, design decisions, security
- [x] Write `DEMO.md` — 9 sections including actual live run output
- [x] Write `ASSIGNMENT_CHECKLIST.md` — 39 requirements with file/function/code evidence
- [x] Write `FINAL_REPORT.pdf` — complete project report for submission
- [x] Write `PRD.md` — product requirements document
- [x] Write `TODO_PLAN.md` — this file
- [x] Write `PROJECT_SUMMARY.md` — 2-page instructor summary
- [x] Write `CHANGELOG.md` — version history of all major changes
