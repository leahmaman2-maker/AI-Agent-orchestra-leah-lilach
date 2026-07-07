# Startup VC Investment Committee

> A hierarchical multi-agent AI system that simulates a real venture capital investment committee — built with CrewAI 1.15.1 and Anthropic Claude.

One **manager agent** (Senior Investment Partner) chairs the session, delegates domain analysis to five specialist **worker agents**, receives all five reports, detects agreements and conflicts, resolves every conflict with explicit reasoning, and issues a decisive 10-section **VC Investment Memo** — printed to the terminal and saved to `outputs/report.md`.

---

## Features

- **True hierarchical delegation** — manager delegates via CrewAI's `delegate_work_to_coworker` tool; workers never orchestrate each other
- **Five specialist domains** — Market, Financial, Technical, Marketing, Risk & Compliance
- **Conflict detection and resolution** — manager names every analyst disagreement, states both sides, weighs evidence, and gives an explicit ruling
- **10-section structured memo** — Executive Summary through Next Actions, including a quantified Confidence Score
- **Automatic report persistence** — `outputs/report.md` written by CrewAI's `output_file` parameter
- **Single command interface** — one `python main.py` call, no manual steps
- **Input validation and graceful error handling** — clear messages for bad input, missing API key, and Ctrl+C

---

## Architecture

```
python main.py "<startup idea>"
         │
         ▼
┌─────────────────────────────────────┐
│       Senior Investment Partner      │  Manager Agent
│       allow_delegation = True        │  max_iter = 2
│       max_tokens = 2500              │  temperature = 0.2
└──────────────┬──────────────────────┘
               │  delegates via Process.hierarchical
               │
    ┌──────────┼──────────┬───────────┬──────────┐
    ▼          ▼          ▼           ▼          ▼
┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│Market  │ │Finance │ │Techni- │ │Market- │ │Risk &  │
│Research│ │Analyst │ │cal     │ │ing     │ │Compli- │
│Analyst │ │        │ │Advisor │ │Strate- │ │ance    │
│        │ │        │ │        │ │gist    │ │Expert  │
└───┬────┘ └───┬────┘ └───┬────┘ └───┬────┘ └───┬────┘
    └──────────┴──────────┴───────────┴──────────┘
                           │
              all 5 reports passed via context
                           │
               ┌───────────▼──────────┐
               │  10-Section VC Memo  │
               │  outputs/report.md   │
               └──────────────────────┘
```

**Architecture properties:**
- Workers: `allow_delegation=False` — enforce a strict one-level hierarchy
- Manager: `manager_agent` parameter — sits above the `agents` list, not inside it
- Context: `context=worker_tasks` on synthesis task — all 5 reports injected before memo is written
- Output: `output_file=REPORT_PATH` on synthesis task — CrewAI writes `outputs/report.md` automatically

---

## Folder Structure

```
orchestration-AI-agents/
├── main.py              # Entry point — one command to run
├── agents.py            # Agent definitions (1 manager + 5 workers)
├── tasks.py             # Task definitions (5 worker + 1 synthesis)
├── crew.py              # Crew assembly with Process.hierarchical
├── requirements.txt     # Pinned Python dependencies
├── .env.example         # API key template (copy to .env)
├── .env                 # Your local secrets (git-ignored)
├── .gitignore           # Keeps .env and outputs/ out of version control
├── outputs/
│   └── report.md        # Auto-generated VC Investment Memo (git-ignored)
├── README.md
├── DEMO.md
├── ASSIGNMENT_CHECKLIST.md
├── FINAL_REPORT.pdf
├── PRD.md
├── TODO_PLAN.md
├── PROJECT_SUMMARY.md
└── CHANGELOG.md
```

---

## Installation

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure your API key

```bash
cp .env.example .env
```

Edit `.env`:

```env
ANTHROPIC_API_KEY=sk-ant-...
```

### 3. Run

```bash
python main.py "<startup idea>"
```

---

## Environment Variables

All variables are optional except one API key. Defaults work out of the box with an Anthropic key.

| Variable | Default | Description |
|----------|---------|-------------|
| `ANTHROPIC_API_KEY` | — | **Required** for Anthropic/Claude (default provider) |
| `OPENAI_API_KEY` | — | Required only if switching to OpenAI models |
| `MODEL` | `anthropic/claude-sonnet-4-6` | LLM for all five worker agents |
| `MANAGER_MODEL` | same as `MODEL` | LLM for the manager agent |

---

## Running the Project

### Standard run

```bash
python main.py "An AI platform that helps supermarkets reduce food waste by predicting product expiration, suggesting smart discounts, and optimizing inventory. The startup asks for $1M seed investment."
```

### Help

```bash
python main.py --help
```

### What you will see

1. Banner with agent and model configuration
2. Verbose delegation log — manager delegating to each worker in sequence
3. Final 10-section VC Investment Memo printed to terminal
4. Report path confirmation: `Report saved to: .../outputs/report.md`

---

## Example Input

```
An AI platform that helps supermarkets reduce food waste by predicting product
expiration, suggesting smart discounts, and optimizing inventory.
The startup asks for $1M seed investment.
```

---

## Example Output (actual results from live run)

### Expert Scorecard

| Analyst | Score /10 | One-Line Finding |
|---------|-----------|-----------------|
| Market Research | 7/10 | Strong TAM and regulatory demand signal, but enterprise sales cycles threaten capital efficiency at seed stage. |
| Financial Analyst | 6/10 | Unit economics are theoretically attractive but entirely unvalidated, and $1M cannot bridge a 12–24 month sales cycle. |
| Technical Advisor | 5/10 | ML stack is buildable but replicable, and integration complexity will consume engineering bandwidth before moat is established. |
| Marketing Strategist | 5/10 | ICP is well-defined but zero customer pull exists, and the GTM motion is too slow and expensive for the runway available. |
| Risk & Compliance | 4/10 | EU AI Act conformity costs of $150–400K are entirely absent from the financial model and represent a pre-revenue market entry blocker. |
| **Composite** | **5.4/10** | Genuine market need; structurally flawed raise at current terms. |

### Investment Decision

```
INVEST WITH CONDITIONS

Deploy $1M in two tranches: $600K at close, $400K on signed LOI.
Ring-fence minimum $150K for GDPR / EU AI Act compliance.
Confidence Score: 62%
```

---

## Technologies Used

| Technology | Version | Purpose |
|-----------|---------|---------|
| CrewAI | 1.15.1 | Multi-agent orchestration framework |
| crewai[anthropic] | extra | Native Anthropic LLM provider routing |
| Anthropic Claude | claude-sonnet-4-6 | LLM for all agents |
| python-dotenv | 1.0.1 | Environment variable management |
| Python | 3.10+ | Runtime |

---

## CrewAI Architecture Details

### Manager Agent

| Property | Value | Reason |
|----------|-------|--------|
| `allow_delegation` | `True` | Enables `delegate_work_to_coworker` tool |
| `max_iter` | 2 | May self-correct once if first memo attempt is incomplete |
| `temperature` | 0.2 | Slight creativity headroom for synthesis |
| `max_tokens` | 2500 | Budget for the full 10-section memo |
| `verbose` | `True` | Shows delegation calls and final answer |
| Position | `manager_agent=` param | Sits above the `agents` list — not a peer |

### Worker Agents (×5)

| Property | Value | Reason |
|----------|-------|--------|
| `allow_delegation` | `False` | Cannot orchestrate others — strict hierarchy |
| `max_iter` | 1 | One shot — workers answer once, no retry loops |
| `temperature` | 0.1 | Consistent, focused domain analysis |
| `max_tokens` | 500 | Concise structured 4-line response |
| `verbose` | `False` | Reduces noise; delegation flow shown at crew level |

### Design Decisions

| Decision | Value | Reason |
|----------|-------|--------|
| `process` | `Process.hierarchical` | Manager orchestrates workers; workers never orchestrate each other |
| `context` on synthesis task | all 5 worker tasks | Manager reads every specialist report before writing the memo |
| `output_file` | `outputs/report.md` | Persists final memo automatically without manual file writes |
| Deferred import in `main.py` | `from crew import ...` inside `main()` | Ensures `load_dotenv()` runs before any env var is read by the crew |
| UTF-8 wrapper | `io.TextIOWrapper` on stdout/stderr | CrewAI's emoji event bus crashes on Windows CP1252 terminals |
| `OUTPUTS_DIR` / `REPORT_PATH` | public constants in `tasks.py` | Single source of truth for the output path across all modules |

---

## Worker Agent Responsibilities

| Agent | Domain | Score Produced |
|-------|--------|---------------|
| Market Research Analyst | TAM/SAM sizing, competitors, market timing | Market score /10 |
| Financial Analyst | Revenue model, LTV:CAC, burn rate, break-even | Financial score /10 |
| Technical Advisor | MVP feasibility, ML/AI requirements, technical moat | Technical score /10 |
| Marketing Strategist | ICP, PMF signals, acquisition channels, GTM | GTM score /10 |
| Risk and Compliance Expert | GDPR, CCPA, EU AI Act, operational risk | Risk score /10 |

---

## Assignment Requirements Satisfied

39 of 39 requirements verified — all PASS. See `ASSIGNMENT_CHECKLIST.md` for full evidence.

| Category | Requirements | Status |
|----------|-------------|--------|
| Process type | `Process.hierarchical` | ✅ |
| Agent count | 1 manager + 5 workers | ✅ |
| Agent quality | Unique role, goal, backstory per agent | ✅ |
| Delegation | Manager delegates; workers cannot | ✅ |
| Context passing | All 5 reports injected into synthesis | ✅ |
| Output sections | All 10 sections required and produced | ✅ |
| Entry point | Single `python main.py` command | ✅ |
| Verbosity | Delegation flow visible in terminal | ✅ |
| Robustness | Input validation, API key guard, Ctrl+C | ✅ |
| Security | `.env` never committed, `.env.example` provided | ✅ |
| Persistence | Report auto-saved to `outputs/report.md` | ✅ |
| Documentation | README, DEMO, ASSIGNMENT_CHECKLIST, FINAL_REPORT | ✅ |

---

## Future Improvements

- **Web interface** — serve the memo via a simple FastAPI endpoint
- **Multi-startup comparison** — accept multiple ideas and rank them
- **Async execution** — run all 5 worker tasks in parallel using `kickoff_async`
- **Sector-specific agents** — swap in domain specialists based on startup category (fintech, healthtech, etc.)
- **Persistent memory** — store past memos and reference comparable analyses across runs

---

## Authors

Lilach Grad · Leah Maman

## Security

- API keys live in `.env` — never hardcoded, never committed
- `.env` is listed in `.gitignore`
- `outputs/` (generated reports) is also git-ignored
- `.env.example` is the safe, key-free sharing template
