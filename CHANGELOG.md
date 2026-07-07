# Changelog — Startup VC Investment Committee

All notable changes to the project implementation are documented here in reverse chronological order.

---

## [Final] — July 2026

### Documentation
- Added `FINAL_REPORT.pdf` — complete professional project report for university submission
- Added `PRD.md` — full product requirements document
- Added `TODO_PLAN.md` — phased development plan with all completed checkboxes
- Added `PROJECT_SUMMARY.md` — concise 2-page instructor summary
- Added `CHANGELOG.md` — this file
- Updated `README.md` — comprehensive GitHub-quality README replacing the original

---

## [1.4] — Code Quality Review

### Changed — `tasks.py`
- Extracted `_header(startup_idea: str) -> str` private helper
- Replaced 6 repeated `f"Startup under review: {startup_idea}\n\n"` literals with `_header()` calls
- **Why:** Single definition; prevents silent divergence across 6 task functions

### Changed — `main.py`
- Introduced `_SEP = "=" * 68` module-level constant
- Replaced hardcoded 66-`=` in `_BANNER` with `{_SEP}` (f-string)
- Replaced `print("=" * 68)` with `print(_SEP)`
- Removed local `separator = "=" * 68` variable from `main()` — used `_SEP` directly
- **Why:** `_BANNER` used 66 characters; all separator prints used 68. Inconsistent. Now one source of truth.

---

## [1.3] — Performance and Robustness

### Changed — `agents.py`
- Raised manager `max_tokens` 1200 → 2500
- **Why:** Synthesis memo was truncated at section 4 with 1200 tokens; 10-section memo requires approximately 1,400 tokens; 2500 provides headroom

### Changed — `tasks.py`
- Made `_OUTPUTS_DIR` → `OUTPUTS_DIR` and `_REPORT_PATH` → `REPORT_PATH` (public constants)
- Added `os.path.abspath(__file__)` in `OUTPUTS_DIR` construction
- Added "Do not delegate this task." to synthesis task description
- Added "Synthesise; do not copy analyst text verbatim." to synthesis task description
- **Why:** Private constants caused import errors in `crew.py` and `main.py`; manager was delegating the synthesis task causing a tool validation error

### Changed — `crew.py`
- Updated to import public `OUTPUTS_DIR` (not `_OUTPUTS_DIR`)
- Added `os.makedirs(OUTPUTS_DIR, exist_ok=True)` before kickoff
- **Why:** Directory must exist before `output_file` writes

### Changed — `.gitignore`
- Added `outputs/` entry
- **Why:** Generated reports are runtime artefacts and must not be committed

### Changed — `main.py`
- Added `from tasks import REPORT_PATH` (deferred, inside `main()`)
- Added `print(f"  Report saved to: {REPORT_PATH}")` after memo display
- **Why:** User had no way to know where the report was saved

---

## [1.2] — Agent and Task Tuning

### Changed — `agents.py`
- Set `temperature=0.1` on all workers (was unset, defaulted to 0.7)
- Set `temperature=0.2` on manager (was unset)
- Set `max_iter=1` on all workers (was 3)
- Set `max_iter=2` on manager (was 5)
- Set `verbose=False` on all workers
- Raised worker `max_tokens` 400 → 500
- **Why:** Workers were slow (3 iterations, verbose logging, high temperature); setting 1 iteration, low temperature, and a token cap made each worker fast and focused

### Changed — `tasks.py`
- Added `_WORKER_FORMAT` — structured 4-line reply format appended to all worker task descriptions
- Added `_WORKER_EXPECTED_OUTPUT` — shared expected_output for all worker tasks
- Added 10 required sections to synthesis task description (numbered list in prompt)
- Added `context=context_tasks` to synthesis task
- Added `output_file=REPORT_PATH` to synthesis task
- Renamed internal vars `_WORKER_SUFFIX` → `_WORKER_FORMAT`, `_WORKER_EXPECTED` → `_WORKER_EXPECTED_OUTPUT`

---

## [1.1] — Initial Implementation

### Added — `agents.py`
- `create_market_analyst()` — Market Research Analyst, 12-year VC veteran
- `create_financial_analyst()` — Financial Analyst, former CFO + investment banker
- `create_technical_advisor()` — Technical Advisor, former CTO
- `create_marketing_strategist()` — Marketing Strategist, former VP Marketing
- `create_risk_expert()` — Risk and Compliance Expert, startup risk consultant
- `create_investment_manager()` — Senior Investment Partner, 20 years, 12 unicorns
- `_worker_llm()` and `_manager_llm()` factory functions
- `_DEFAULT_MODEL = "anthropic/claude-sonnet-4-6"`

### Added — `tasks.py`
- `create_market_task()`, `create_financial_task()`, `create_technical_task()`, `create_marketing_task()`, `create_risk_task()`
- `create_synthesis_task()` with `context=` and `output_file=`
- `OUTPUTS_DIR` and `REPORT_PATH` public constants

### Added — `crew.py`
- `StartupAnalysisCrew` class with `__init__(startup_idea)` and `run() -> str`
- `Process.hierarchical` with `manager_agent=`
- `try/except` wrapping `crew.kickoff()`

### Added — `main.py`
- UTF-8 wrapper on stdout/stderr (Windows CP1252 compatibility)
- `load_dotenv()` before crew import
- `_validate_input()` with 30-char minimum
- `_check_api_key()` pre-flight guard
- `--help` / `-h` flag
- `KeyboardInterrupt` handler
- Deferred `from crew import StartupAnalysisCrew`

### Added — Configuration
- `requirements.txt` with `crewai[anthropic]==1.15.1` and `python-dotenv==1.0.1`
- `.env.example` with safe template
- `.gitignore` with `.env`, Python, venv, OS artefacts

---

## [1.0] — Project Initialisation

- Created project directory `orchestration-AI-agents/`
- Defined investment committee concept and 5-domain structure
- Selected `Process.hierarchical`, `manager_agent`, `context` mechanism
- Decided on 4-module structure: `agents.py`, `tasks.py`, `crew.py`, `main.py`
- Decided on 10-section VC Investment Memo as the output format
