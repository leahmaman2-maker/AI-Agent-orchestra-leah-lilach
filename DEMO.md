# DEMO — Startup VC Investment Committee

---

## 1. Project Overview

A hierarchical multi-agent AI system that simulates a real venture capital investment committee.

You provide one startup idea on the command line. A **manager agent** (Senior Investment Partner) delegates domain analysis to five **specialist worker agents**, reads all five reports, detects where analysts agree and where they conflict, resolves every conflict with explicit reasoning, and produces a decisive 10-section **VC Investment Memo** — printed to the terminal and saved to `outputs/report.md`.

Built with **CrewAI 1.15.1** using `Process.hierarchical` and **Anthropic Claude** as the LLM provider.

---

## 2. Architecture Diagram

```
                         ┌──────────────────────────────────┐
  python main.py "..."  │   Senior Investment Partner       │  Manager Agent
  ─────────────────────▶│   allow_delegation = True         │  (chairs the committee,
                         │   max_iter = 2                    │   delegates, resolves,
                         └─────────────┬────────────────────┘   decides)
                                       │
                    delegates via CrewAI hierarchical process
                                       │
          ┌────────────┬───────────────┼───────────────┬────────────┐
          │            │               │               │            │
          ▼            ▼               ▼               ▼            ▼
   ┌────────────┐ ┌──────────┐ ┌──────────────┐ ┌──────────┐ ┌──────────┐
   │  Market    │ │Financial │ │  Technical   │ │Marketing │ │  Risk &  │
   │ Research   │ │ Analyst  │ │  Advisor     │ │Strategist│ │Compliance│
   │ Analyst    │ │          │ │              │ │          │ │  Expert  │
   └─────┬──────┘ └────┬─────┘ └──────┬───────┘ └────┬─────┘ └────┬─────┘
         │             │              │               │             │
         └─────────────┴──────────────┴───────────────┴─────────────┘
                                      │
                         all 5 reports passed via context
                                      │
                         ┌────────────▼────────────┐
                         │   10-Section VC Memo    │
                         │   outputs/report.md     │
                         └─────────────────────────┘
```

**Key properties:**
- Workers have `allow_delegation=False` — they never orchestrate each other
- Manager is **not** in the `agents` list — it sits above the crew
- The synthesis task has `context=worker_tasks` — all 5 reports are injected before the memo is written

---

## 3. The Five Worker Agents

| # | Role | Domain | Score Produced |
|---|------|--------|---------------|
| 1 | **Market Research Analyst** | TAM/SAM sizing, customer pain, top 3 competitors, market timing | Market score /10 |
| 2 | **Financial Analyst** | Revenue model, unit economics (LTV:CAC), burn rate, break-even path | Financial score /10 |
| 3 | **Technical Advisor** | MVP feasibility, ML/AI requirements, scalability risks, technical moat | Technical score /10 |
| 4 | **Marketing Strategist** | ICP clarity, PMF signals, acquisition channels, GTM positioning | GTM score /10 |
| 5 | **Risk and Compliance Expert** | GDPR, CCPA, EU AI Act, cybersecurity, operational risk, investment blockers | Risk score /10 |

Each worker:
- Has a unique `role`, `goal`, and `backstory` (defined in `agents.py`)
- Runs with `allow_delegation=False` and `max_iter=1`
- Responds in a structured 4-line format: Key Findings / Main Risks / Score / Recommendation

---

## 4. Manager Responsibilities

The **Senior Investment Partner** does **not** perform domain analysis. Its job is:

| Responsibility | How It Is Implemented |
|---|---|
| Delegate domain tasks | `allow_delegation=True` + `Process.hierarchical` gives the manager the `delegate_work_to_coworker` tool |
| Receive all worker outputs | `context=worker_tasks` injects all 5 reports into the synthesis task |
| Compare expert opinions | Section 2: Expert Scorecard — side-by-side scores and findings |
| Detect agreements | Section 3: Key Agreements — corroborated findings cited by analyst name |
| Detect and name conflicts | Section 4: Conflict Resolution — each disagreement explicitly named |
| Resolve every conflict | Each conflict gets: both sides stated, evidence weighed, explicit ruling given |
| Produce one investment decision | Section 6: INVEST / PASS / INVEST WITH CONDITIONS |
| Save the report | `output_file=REPORT_PATH` on the synthesis task writes `outputs/report.md` |

---

## 5. How to Run

### Prerequisites

```bash
pip install -r requirements.txt
```

Copy and fill in your API key:

```bash
cp .env.example .env
# Edit .env and set ANTHROPIC_API_KEY=sk-ant-...
```

### Run

```bash
python main.py "<startup idea>"
```

That is the only command needed. No additional scripts, configuration steps, or manual stages.

---

## 6. Example Command

```bash
python main.py "An AI platform that helps supermarkets reduce food waste by predicting product expiration, suggesting smart discounts, and optimizing inventory. The startup asks for $1M seed investment."
```

---

## 7. Example Input

```
An AI platform that helps supermarkets reduce food waste by predicting product
expiration, suggesting smart discounts, and optimizing inventory.
The startup asks for $1M seed investment.
```

**What the system receives:**
- Startup description (any length, minimum 30 characters)
- No templates, no structured fields — plain natural language

---

## 8. Example Output

The following is real output produced by running the command above.

### Terminal header

```
==================================================================
  STARTUP VC INVESTMENT COMMITTEE -- HIERARCHICAL CREWAI SYSTEM
==================================================================
  Manager : Senior Investment Partner          (1 agent)
  Workers : Market | Financial | Technical
            Marketing | Risk & Compliance      (5 agents)
  Process : Hierarchical  |  verbose=True
==================================================================

  Startup : An AI platform that helps supermarkets reduce food waste...
  Workers : anthropic/claude-sonnet-4-6
  Manager : anthropic/claude-sonnet-4-6
```

### Worker delegations observed (verbose log)

```
Tool Execution #1 → delegate_work_to_coworker → Market Research Analyst  ✅
Tool Execution #2 → delegate_work_to_coworker → Financial Analyst         ✅
Tool Execution #3 → delegate_work_to_coworker → Technical Advisor         ✅
Tool Execution #4 → delegate_work_to_coworker → Marketing Strategist      ✅
Tool Execution #5 → delegate_work_to_coworker → Risk and Compliance Expert ✅
```

### Worker scores (actual output from live run)

| Analyst | Score | Headline |
|---------|-------|---------|
| Market Research Analyst | **7/10** | Strong TAM ($1.5–2B SAM), regulatory tailwind, but 12–24 month enterprise sales cycles |
| Financial Analyst | **6/10** | Sound 70–80% gross margins at scale, but $1M runway (12–16 months) can't bridge 12–24 month sales cycle |
| Technical Advisor | **5/10** | ML stack buildable, but no moat yet — POS/ERP integration consumes 60–70% of engineering bandwidth |
| Marketing Strategist | **5/10** | ICP reasonably defined, but zero customer pull and channel too slow/expensive for the runway |
| Risk and Compliance Expert | **4/10** | EU AI Act conformity + GDPR DPIAs + SOC 2 add $150–400K and 6–18 months before EU market entry |
| **Composite** | **5.4/10** | |

### Conflicts resolved by manager (actual output from live run)

**Conflict 1 — Market (7/10) vs. Risk (4/10) on EU regulatory tailwind**
> Market framed EU Farm-to-Fork mandates as a demand accelerant. Risk identified the EU AI Act as a compliance gate adding 6–18 months before that demand can be monetized.
> **Ruling:** Both are true, but Risk wins on sequencing. EU revenue is 18–24 months away, not 12.

**Conflict 2 — Financial's "invest with gates" vs. Risk's implied "raise is too small"**
> Financial recommended conditional investment. Risk found $150–400K in EU AI Act compliance costs not in the financial model.
> **Ruling:** Risk's finding materially worsens Financial's model. Funding condition must include a ring-fenced compliance budget or milestones are unachievable.

**Conflict 3 — Technical's "no moat" vs. Risk's "no proprietary data = contractual liability"**
> Technical flagged absent training data as a competitive weakness. Risk escalated it to legal liability.
> **Ruling:** These compound, not conflict — both solved by the same scope-narrowed MVP.

**Conflict 4 — Marketing's "90-day LOI" vs. Risk's "GDPR DPIAs required per deployment"**
> Marketing set a 90-day paid pilot gate. Risk showed deployment requires DPAs, DPIAs, and SOC 2 — not achievable in 90 days.
> **Ruling:** Gate redefined to signed LOI within 90 days; compliance-cleared paid pilot within 6 months.

### Final investment decision (actual output from live run)

```
INVESTMENT DECISION: INVEST WITH CONDITIONS

Score: 5/10

Conditions (all four required simultaneously):
1. Immediately narrow scope to a standalone dynamic discounting MVP
   with manual data ingestion
2. Ring-fence a minimum $150K of the raise for GDPR / EU AI Act
   compliance infrastructure before any EU deployment
3. Produce a signed LOI with a named internal champion at a specific
   target chain within 90 days
4. Secure a pre-committed bridge or Series A co-investor before
   month 10 of the seed runway

Confidence Score: 62%
Justification: Five analysts converge on the same structural problem
(undersized raise for enterprise motion) but diverge on severity,
and the conditional investment path is achievable if scope is
narrowed immediately.
```

### Report saved

```
====================================================================
  Report saved to: C:\Users\leahm\orchestration-AI-agents\outputs\report.md
====================================================================
```

---

## 9. Assignment Requirements Satisfied

| Requirement | Status | Evidence |
|---|---|---|
| CrewAI hierarchical process | ✅ | `process=Process.hierarchical` — `crew.py:87` |
| Exactly 1 manager agent | ✅ | `manager_agent=manager` — `crew.py:85`; manager not in `agents` list |
| Exactly 5 worker agents | ✅ | `agents=[...5 objects...]` — `crew.py:77-83` |
| Manager delegates to workers | ✅ | `allow_delegation=True` — `agents.py:168`; 5 delegation calls confirmed in live run |
| Workers never delegate | ✅ | `allow_delegation=False` on all 5 workers — `agents.py:49,72,95,118,143` |
| Manager receives worker outputs | ✅ | `context=worker_tasks` on synthesis task — `tasks.py:150` |
| One terminal command | ✅ | `python main.py "<idea>"` |
| `verbose=True` shows collaboration | ✅ | `verbose=True` on Crew — `crew.py:87`; delegation tool calls visible in output |
| Unique role / goal / backstory per agent | ✅ | 6 distinct personas — `agents.py` |
| Manager compares expert opinions | ✅ | Expert Scorecard section required in synthesis |
| Manager detects agreements | ✅ | Key Agreements section required in synthesis |
| Manager detects and resolves conflicts | ✅ | Conflict Resolution section — both sides + explicit ruling per conflict |
| Final decision is synthesis, not summary | ✅ | Prompt: `"Synthesise; do not copy analyst text verbatim"` — `tasks.py:124` |
| Executive Summary | ✅ | Section 1 required in synthesis task — `tasks.py:131` |
| Expert Scorecard | ✅ | Section 2 required — `tasks.py:132` |
| Key Agreements | ✅ | Section 3 required — `tasks.py:133` |
| Conflict Resolution | ✅ | Section 4 required — `tasks.py:134` |
| Top Business Risks | ✅ | Section 5 required — `tasks.py:135` |
| Investment Decision | ✅ | Section 6 required (INVEST / PASS / INVEST WITH CONDITIONS) — `tasks.py:136` |
| Funding Recommendation | ✅ | Section 7 required — `tasks.py:137` |
| Required Milestones Before Funding | ✅ | Section 8 required — `tasks.py:138` |
| Confidence Score | ✅ | Section 9 required — `tasks.py:139` |
| Next Actions | ✅ | Section 10 required — `tasks.py:140` |
| Report saved to disk | ✅ | `output_file=REPORT_PATH` — `tasks.py:148`; written to `outputs/report.md` |
| Input validation | ✅ | Min 30 chars enforced — `main.py:37,54` |
| API key guard | ✅ | Checked before crew starts — `main.py:63-71` |
| `.env` never committed | ✅ | Listed in `.gitignore:2` |
| Dependencies pinned | ✅ | `crewai[anthropic]==1.15.1` — `requirements.txt` |
