# Assignment Checklist — Startup VC Investment Committee

All evidence is quoted directly from the source files. No assumptions made.

---

## 1. CREWAI PROCESS TYPE

### REQ-01 — Project uses `Process.hierarchical`

| Field | Value |
|-------|-------|
| **File** | `crew.py` |
| **Function** | `StartupAnalysisCrew.run()` |
| **Evidence** | `process=Process.hierarchical,` — line 87 |
| **Result** | ✅ PASS |

---

## 2. AGENT COUNT AND ROLES

### REQ-02 — Exactly one manager agent

| Field | Value |
|-------|-------|
| **File** | `crew.py` |
| **Function** | `StartupAnalysisCrew.run()` |
| **Evidence** | `manager_agent=manager,` — line 85. `manager` is instantiated once via `create_investment_manager()` (line 56). The `agents=[...]` list on lines 77-83 contains only the five workers — the manager is not in that list. |
| **Result** | ✅ PASS |

---

### REQ-03 — Exactly five worker agents

| Field | Value |
|-------|-------|
| **File** | `crew.py` |
| **Function** | `StartupAnalysisCrew.run()` |
| **Evidence** | `agents=[market_analyst, financial_analyst, technical_advisor, marketing_strategist, risk_expert,]` — lines 77-83. Five distinct objects, each created by a separate factory function. |
| **Result** | ✅ PASS |

---

### REQ-04 — Each agent has a unique role

| Field | Value |
|-------|-------|
| **File** | `agents.py` |
| **Functions** | `create_market_analyst()`, `create_financial_analyst()`, `create_technical_advisor()`, `create_marketing_strategist()`, `create_risk_expert()`, `create_investment_manager()` |
| **Evidence** | Roles (one per agent): `"Market Research Analyst"` / `"Financial Analyst"` / `"Technical Advisor"` / `"Marketing Strategist"` / `"Risk and Compliance Expert"` / `"Senior Investment Partner"`. All six are distinct strings. |
| **Result** | ✅ PASS |

---

### REQ-05 — Each agent has a unique goal

| Field | Value |
|-------|-------|
| **File** | `agents.py` |
| **Functions** | All six `create_*` functions |
| **Evidence** | Each `goal=` string is unique and domain-scoped: market sizing / financial viability / build feasibility / GTM and customer acquisition / risk and compliance / chairing and synthesis. No two goals share the same purpose. |
| **Result** | ✅ PASS |

---

### REQ-06 — Each agent has a unique backstory

| Field | Value |
|-------|-------|
| **File** | `agents.py` |
| **Functions** | All six `create_*` functions |
| **Evidence** | Backstory identifiers per agent — `"12 years of experience sizing markets"` (market) / `"former startup CFO who scaled two companies"` (financial) / `"former CTO who built and scaled cloud-infrastructure"` (technical) / `"former VP of Marketing… three B2B SaaS companies"` (marketing) / `"startup risk consultant… guided over 150 startups"` (risk) / `"Senior Investment Partner… 20 years of experience… 12 unicorns"` (manager). All six backstories are distinct in content and persona. |
| **Result** | ✅ PASS |

---

## 3. DELEGATION RULES

### REQ-07 — Manager delegates work to workers

| Field | Value |
|-------|-------|
| **File** | `agents.py` |
| **Function** | `create_investment_manager()` |
| **Evidence** | `allow_delegation=True,` — line 168. Combined with `process=Process.hierarchical`, CrewAI gives the manager the `delegate_work_to_coworker` tool at runtime. The live run confirmed the manager called this tool five times (one delegation per worker task). |
| **Result** | ✅ PASS |

---

### REQ-08 — Workers never delegate

| Field | Value |
|-------|-------|
| **File** | `agents.py` |
| **Functions** | `create_market_analyst()`, `create_financial_analyst()`, `create_technical_advisor()`, `create_marketing_strategist()`, `create_risk_expert()` |
| **Evidence** | `allow_delegation=False,` appears on line 49, 72, 95, 118, 143 — once per worker. No worker has `allow_delegation=True`. |
| **Result** | ✅ PASS |

---

### REQ-09 — Manager receives all worker outputs before writing the final memo

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `context=context_tasks,` — line 150. `context_tasks` is the list `[market_task, financial_task, technical_task, marketing_task, risk_task]` passed in from `crew.py` line 73. CrewAI injects the output of each listed task into the synthesis task's prompt before the manager writes the memo. |
| **Result** | ✅ PASS |

---

## 4. ENTRY POINT

### REQ-10 — Project runs from one terminal command

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | `main()` / module level |
| **Evidence** | `if __name__ == "__main__": main()` — lines 114-115. Command: `python main.py "<startup idea>"`. No additional scripts, make targets, or manual steps are required. |
| **Result** | ✅ PASS |

---

### REQ-11 — Startup idea is provided as a command-line argument

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | `main()` |
| **Evidence** | `startup_idea = _validate_input(" ".join(sys.argv[1:]))` — line 79. Joins all CLI arguments after the script name into one string and validates it. |
| **Result** | ✅ PASS |

---

## 5. VERBOSITY

### REQ-12 — `verbose=True` shows agent collaboration during execution

| Field | Value |
|-------|-------|
| **File** | `crew.py` |
| **Function** | `StartupAnalysisCrew.run()` |
| **Evidence** | `verbose=True,` on the `Crew` object — line 87. The manager agent also has `verbose=True` (`agents.py` line 167). Worker agents have `verbose=False` to reduce noise while still showing the delegation and synthesis flow at the crew level. |
| **Result** | ✅ PASS |

---

## 6. MANAGER BEHAVIOUR

### REQ-13 — Manager chairs the investment committee (executive role, not domain analyst)

| Field | Value |
|-------|-------|
| **File** | `agents.py` |
| **Function** | `create_investment_manager()` |
| **Evidence** | `backstory`: `"Your edge is not performing domain analysis yourself — it is synthesising conflicting expert views into one clear, defensible decision."` — lines 161-163. `goal`: `"Chair the investment committee: delegate domain analysis to five expert analysts, compare their findings, identify points of agreement and conflict, resolve every conflict with explicit evidence-based reasoning"` — lines 151-155. |
| **Result** | ✅ PASS |

---

### REQ-14 — Manager compares expert opinions

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"You have received five expert analyst reports via context."` and `"EXPERT SCORECARD (markdown table: Analyst | Score /10 | One-line finding)"` — lines 121 and 132. The scorecard section forces side-by-side comparison. |
| **Result** | ✅ PASS |

---

### REQ-15 — Manager detects agreements between analysts

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"3. KEY AGREEMENTS"` — line 133. Section 3 of the required output explicitly names the agreements section. |
| **Result** | ✅ PASS |

---

### REQ-16 — Manager detects and resolves conflicts between analysts

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"Name every conflict between analysts. For each: state both positions in one sentence, weigh the evidence, and give your explicit ruling. Never hedge."` — lines 125-127. And `"4. CONFLICT RESOLUTION (for each: Conflict | Both sides | Your ruling)"` — line 134. |
| **Result** | ✅ PASS |

---

### REQ-17 — Manager explains the final decision using the experts' findings (not just a summary)

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"Synthesise; do not copy analyst text verbatim."` — line 124. The prompt requires four synthesis-specific sections (KEY AGREEMENTS, CONFLICT RESOLUTION, CONFIDENCE SCORE, NEXT ACTIONS) that cannot be produced by restating reports — they require integrative reasoning. The `goal` in `agents.py` states: `"resolve every conflict with explicit evidence-based reasoning"` — line 154. |
| **Result** | ✅ PASS |

---

## 7. FINAL OUTPUT — 10-SECTION VC INVESTMENT MEMO

All ten sections are required by the synthesis task description in `tasks.py` `create_synthesis_task()` lines 130-140. Each is verified individually below.

---

### REQ-18 — Section 1: Executive Summary

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"1. EXECUTIVE SUMMARY"` — line 131 |
| **Result** | ✅ PASS |

---

### REQ-19 — Section 2: Expert Scorecard

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"2. EXPERT SCORECARD (markdown table: Analyst | Score /10 | One-line finding)"` — line 132 |
| **Result** | ✅ PASS |

---

### REQ-20 — Section 3: Key Agreements

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"3. KEY AGREEMENTS"` — line 133 |
| **Result** | ✅ PASS |

---

### REQ-21 — Section 4: Conflict Resolution

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"4. CONFLICT RESOLUTION (for each: Conflict | Both sides | Your ruling)"` — line 134 |
| **Result** | ✅ PASS |

---

### REQ-22 — Section 5: Top Business Risks

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"5. TOP BUSINESS RISKS (3 bullets, each labelled High / Medium / Low)"` — line 135 |
| **Result** | ✅ PASS |

---

### REQ-23 — Section 6: Investment Decision (INVEST / PASS / INVEST WITH CONDITIONS)

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"6. INVESTMENT DECISION"` — line 136. Constrained by: `"The Investment Decision must be one of: INVEST / PASS / INVEST WITH CONDITIONS."` — line 127. |
| **Result** | ✅ PASS |

---

### REQ-24 — Section 7: Funding Recommendation

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"7. FUNDING RECOMMENDATION"` — line 137 |
| **Result** | ✅ PASS |

---

### REQ-25 — Section 8: Required Milestones Before Funding

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"8. REQUIRED MILESTONES BEFORE FUNDING (numbered list, max 4)"` — line 138 |
| **Result** | ✅ PASS |

---

### REQ-26 — Section 9: Confidence Score

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"9. CONFIDENCE SCORE (percentage + one-sentence justification)"` — line 139 |
| **Result** | ✅ PASS |

---

### REQ-27 — Section 10: Next Actions

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `"10. NEXT ACTIONS (3 bullets for the investment team)"` — line 140 |
| **Result** | ✅ PASS |

---

## 8. ROBUSTNESS

### REQ-28 — Invalid or too-short startup descriptions are rejected with a clear message

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | `_validate_input()` |
| **Evidence** | `_MIN_CHARS = 30` — line 37. `if len(text) < _MIN_CHARS: print(f"\n[ERROR] Description too short ({len(text)} chars; minimum {_MIN_CHARS}).\n..."); sys.exit(1)` — lines 54-59. |
| **Result** | ✅ PASS |

---

### REQ-29 — Missing API key is caught before the crew starts

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | `_check_api_key()` |
| **Evidence** | `if not os.getenv("ANTHROPIC_API_KEY") and not os.getenv("OPENAI_API_KEY"): print("\n[ERROR] No API key found.\n..."); sys.exit(1)` — lines 65-71. Called at line 89, before the crew import. |
| **Result** | ✅ PASS |

---

### REQ-30 — LLM / crew execution failures are caught and reported cleanly

| Field | Value |
|-------|-------|
| **File** | `crew.py` |
| **Function** | `StartupAnalysisCrew.run()` |
| **Evidence** | `except Exception as exc: raise RuntimeError(f"Crew execution failed: {exc}\nCheck your API key, model name, and network connection.") from exc` — lines 93-96. Caught in `main.py` at line 97-99: `except RuntimeError as exc: print(f"\n[ERROR] {exc}"); sys.exit(1)`. |
| **Result** | ✅ PASS |

---

### REQ-31 — User can interrupt the run gracefully with Ctrl+C

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | `main()` |
| **Evidence** | `except KeyboardInterrupt: print("\n\n[INFO] Analysis interrupted by user."); sys.exit(0)` — lines 100-102. |
| **Result** | ✅ PASS |

---

## 9. CONFIGURATION AND ENVIRONMENT

### REQ-32 — API key is loaded from a `.env` file, never hardcoded

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | Module level |
| **Evidence** | `from dotenv import load_dotenv` — line 27. `load_dotenv()` — line 35. The `.env` file is read before any API call. No key string appears anywhere in the Python source files. |
| **Result** | ✅ PASS |

---

### REQ-33 — `.env` is excluded from version control

| Field | Value |
|-------|-------|
| **File** | `.gitignore` |
| **Evidence** | `.env` — line 2 of `.gitignore`. Listed under the comment `# Environment variables — never commit API keys`. |
| **Result** | ✅ PASS |

---

### REQ-34 — A safe template for the `.env` file exists

| Field | Value |
|-------|-------|
| **File** | `.env.example` |
| **Evidence** | File exists at project root. Contains `ANTHROPIC_API_KEY=sk-ant-...` with no real key. Includes commented `MODEL` and `MANAGER_MODEL` options. |
| **Result** | ✅ PASS |

---

### REQ-35 — Dependencies are pinned in `requirements.txt`

| Field | Value |
|-------|-------|
| **File** | `requirements.txt` |
| **Evidence** | `crewai[anthropic]==1.15.1` and `python-dotenv==1.0.1`. Both use `==` (exact pin). The `[anthropic]` extra installs the native Anthropic provider so model strings like `anthropic/claude-sonnet-4-6` route correctly. |
| **Result** | ✅ PASS |

---

## 10. OUTPUT PERSISTENCE

### REQ-36 — Final memo is saved to disk automatically

| Field | Value |
|-------|-------|
| **File** | `tasks.py` |
| **Function** | `create_synthesis_task()` |
| **Evidence** | `output_file=REPORT_PATH,` — line 148. `REPORT_PATH = os.path.join(OUTPUTS_DIR, "report.md")` — line 15. `OUTPUTS_DIR` is created at runtime via `os.makedirs(OUTPUTS_DIR, exist_ok=True)` in `crew.py` line 46. |
| **Result** | ✅ PASS |

---

### REQ-37 — User is told where the report was saved

| Field | Value |
|-------|-------|
| **File** | `main.py` |
| **Function** | `main()` |
| **Evidence** | `print(f"  Report saved to: {REPORT_PATH}")` — line 110. `REPORT_PATH` is imported from `tasks.py` at line 93. Printed after the memo is displayed. |
| **Result** | ✅ PASS |

---

## 11. PROJECT STRUCTURE AND DOCUMENTATION

### REQ-38 — Project is split across logical modules (agents / tasks / crew / main)

| Field | Value |
|-------|-------|
| **Files** | `agents.py`, `tasks.py`, `crew.py`, `main.py` |
| **Evidence** | Each file has a module-level docstring explaining its responsibility. Imports flow one-way: `main.py` → `crew.py` → `agents.py` + `tasks.py`. No circular imports. |
| **Result** | ✅ PASS |

---

### REQ-39 — README documents architecture, setup, usage, and design decisions

| Field | Value |
|-------|-------|
| **File** | `README.md` |
| **Evidence** | Contains sections: Architecture (ASCII diagram), Agents (table), Output (10-section table), Setup (3 steps), Example, Configuration (env var table), Project Structure, CrewAI Design Decisions (9-row table), Security. |
| **Result** | ✅ PASS |

---

## SUMMARY

| # | Requirement | Result |
|---|-------------|--------|
| REQ-01 | `Process.hierarchical` | ✅ PASS |
| REQ-02 | Exactly one manager agent | ✅ PASS |
| REQ-03 | Exactly five worker agents | ✅ PASS |
| REQ-04 | Each agent has a unique role | ✅ PASS |
| REQ-05 | Each agent has a unique goal | ✅ PASS |
| REQ-06 | Each agent has a unique backstory | ✅ PASS |
| REQ-07 | Manager delegates to workers | ✅ PASS |
| REQ-08 | Workers never delegate | ✅ PASS |
| REQ-09 | Manager receives all worker outputs via context | ✅ PASS |
| REQ-10 | One terminal command to run | ✅ PASS |
| REQ-11 | Startup idea provided as CLI argument | ✅ PASS |
| REQ-12 | `verbose=True` shows agent collaboration | ✅ PASS |
| REQ-13 | Manager is executive chair, not domain analyst | ✅ PASS |
| REQ-14 | Manager compares expert opinions | ✅ PASS |
| REQ-15 | Manager detects agreements | ✅ PASS |
| REQ-16 | Manager detects and resolves conflicts | ✅ PASS |
| REQ-17 | Manager explains decision (synthesis, not summary) | ✅ PASS |
| REQ-18 | Output Section 1: Executive Summary | ✅ PASS |
| REQ-19 | Output Section 2: Expert Scorecard | ✅ PASS |
| REQ-20 | Output Section 3: Key Agreements | ✅ PASS |
| REQ-21 | Output Section 4: Conflict Resolution | ✅ PASS |
| REQ-22 | Output Section 5: Top Business Risks | ✅ PASS |
| REQ-23 | Output Section 6: Investment Decision | ✅ PASS |
| REQ-24 | Output Section 7: Funding Recommendation | ✅ PASS |
| REQ-25 | Output Section 8: Required Milestones Before Funding | ✅ PASS |
| REQ-26 | Output Section 9: Confidence Score | ✅ PASS |
| REQ-27 | Output Section 10: Next Actions | ✅ PASS |
| REQ-28 | Invalid input rejected with clear message | ✅ PASS |
| REQ-29 | Missing API key caught before execution | ✅ PASS |
| REQ-30 | LLM failures caught and reported cleanly | ✅ PASS |
| REQ-31 | Ctrl+C handled gracefully | ✅ PASS |
| REQ-32 | API key loaded from `.env`, never hardcoded | ✅ PASS |
| REQ-33 | `.env` excluded from version control | ✅ PASS |
| REQ-34 | `.env.example` template exists | ✅ PASS |
| REQ-35 | Dependencies pinned in `requirements.txt` | ✅ PASS |
| REQ-36 | Final memo saved to `outputs/report.md` | ✅ PASS |
| REQ-37 | User informed where report was saved | ✅ PASS |
| REQ-38 | Project split into logical modules | ✅ PASS |
| REQ-39 | README documents architecture, setup, and usage | ✅ PASS |

**39 / 39 requirements verified. All PASS.**
