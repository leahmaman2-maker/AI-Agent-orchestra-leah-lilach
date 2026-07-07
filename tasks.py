"""
Task definitions for the Startup VC Investment Committee.

Five worker tasks, each scoped to a unique analytical domain, feed into one
manager synthesis task. The synthesis task receives all five worker outputs
via CrewAI's context mechanism so the manager can compare, agree,
conflict-resolve, and decide without re-running any domain analysis.
"""

import os
from crewai import Agent, Task

# Public constants so crew.py and main.py can reference the same paths.
OUTPUTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
REPORT_PATH = os.path.join(OUTPUTS_DIR, "report.md")

# Shared format constraint appended to every worker task description.
_WORKER_FORMAT = (
    "\n\nREPLY FORMAT — exactly 4 labeled lines, one sentence each:\n"
    "Key Findings: <sentence>\n"
    "Main Risks: <sentence>\n"
    "Score: <integer>/10\n"
    "Recommendation: <sentence>"
)

_WORKER_EXPECTED_OUTPUT = (
    "Exactly four labeled lines — Key Findings, Main Risks, Score (X/10), "
    "Recommendation — one sentence each, no additional text."
)


def _header(startup_idea: str) -> str:
    return f"Startup under review: {startup_idea}\n\n"


def create_market_task(agent: Agent, startup_idea: str) -> Task:
    return Task(
        description=(
            _header(startup_idea)
            + "MARKET ANALYSIS ONLY. Cover:\n"
            "- TAM/SAM with a size estimate and rationale\n"
            "- Target customer and severity of their pain\n"
            "- Top 3 competitors and this startup's differentiation\n"
            "- Market timing: too early, optimal, or late?"
            + _WORKER_FORMAT
        ),
        expected_output=_WORKER_EXPECTED_OUTPUT,
        agent=agent,
    )


def create_financial_task(agent: Agent, startup_idea: str) -> Task:
    return Task(
        description=(
            _header(startup_idea)
            + "FINANCIAL ANALYSIS ONLY. Cover:\n"
            "- Revenue model and estimated gross margin\n"
            "- Unit economics: CAC, LTV, and LTV:CAC ratio\n"
            "- Burn rate estimate and runway on the stated seed amount\n"
            "- Realistic path to break-even"
            + _WORKER_FORMAT
        ),
        expected_output=_WORKER_EXPECTED_OUTPUT,
        agent=agent,
    )


def create_technical_task(agent: Agent, startup_idea: str) -> Task:
    return Task(
        description=(
            _header(startup_idea)
            + "TECHNICAL ANALYSIS ONLY. Cover:\n"
            "- MVP build feasibility: can a small team ship in 6-12 months?\n"
            "- Core ML/AI requirements and data dependencies\n"
            "- Scalability risks at 10x and 100x user growth\n"
            "- Technical moat: proprietary and defensible, or easily replicated?"
            + _WORKER_FORMAT
        ),
        expected_output=_WORKER_EXPECTED_OUTPUT,
        agent=agent,
    )


def create_marketing_task(agent: Agent, startup_idea: str) -> Task:
    return Task(
        description=(
            _header(startup_idea)
            + "MARKETING AND GTM ANALYSIS ONLY. Cover:\n"
            "- Ideal Customer Profile (ICP): how clearly defined is it?\n"
            "- Product-market fit signals: evidence of genuine customer pull\n"
            "- Primary acquisition channels and their feasibility\n"
            "- Messaging clarity and competitive positioning"
            + _WORKER_FORMAT
        ),
        expected_output=_WORKER_EXPECTED_OUTPUT,
        agent=agent,
    )


def create_risk_task(agent: Agent, startup_idea: str) -> Task:
    return Task(
        description=(
            _header(startup_idea)
            + "RISK AND COMPLIANCE ANALYSIS ONLY. Cover:\n"
            "- Legal and regulatory exposure (GDPR, CCPA, EU AI Act, sector rules)\n"
            "- Data privacy and cybersecurity risks\n"
            "- Operational risks and single points of failure\n"
            "- Any risk severe enough to block investment or require funding conditions\n"
            "Score 10 = lowest risk (safest investment)."
            + _WORKER_FORMAT
        ),
        expected_output=_WORKER_EXPECTED_OUTPUT,
        agent=agent,
    )


def create_synthesis_task(
    agent: Agent,
    startup_idea: str,
    context_tasks: list[Task],
) -> Task:
    return Task(
        description=(
            _header(startup_idea)
            + "You are the Chair. You have received five expert analyst reports via context.\n"
            "Write the final VC Investment Memo directly yourself. Do not delegate this task.\n\n"
            "SYNTHESIS RULES:\n"
            "- Synthesise; do not copy analyst text verbatim.\n"
            "- Name every conflict between analysts. For each: state both positions in one "
            "sentence, weigh the evidence, and give your explicit ruling. Never hedge.\n"
            "- The Investment Decision must be one of: INVEST / PASS / INVEST WITH CONDITIONS.\n"
            "- Keep every section to 1-3 lines to stay within the output limit.\n\n"
            "REQUIRED SECTIONS (all ten must appear, in order):\n"
            "1. EXECUTIVE SUMMARY\n"
            "2. EXPERT SCORECARD (markdown table: Analyst | Score /10 | One-line finding)\n"
            "3. KEY AGREEMENTS\n"
            "4. CONFLICT RESOLUTION (for each: Conflict | Both sides | Your ruling)\n"
            "5. TOP BUSINESS RISKS (3 bullets, each labelled High / Medium / Low)\n"
            "6. INVESTMENT DECISION\n"
            "7. FUNDING RECOMMENDATION\n"
            "8. REQUIRED MILESTONES BEFORE FUNDING (numbered list, max 4)\n"
            "9. CONFIDENCE SCORE (percentage + one-sentence justification)\n"
            "10. NEXT ACTIONS (3 bullets for the investment team)\n\n"
            "All ten sections must appear. Be decisive."
        ),
        expected_output=(
            "A complete VC Investment Memo containing all ten required sections in order: "
            "Executive Summary, Expert Scorecard, Key Agreements, Conflict Resolution, "
            "Top Business Risks, Investment Decision, Funding Recommendation, "
            "Required Milestones Before Funding, Confidence Score, Next Actions."
        ),
        output_file=REPORT_PATH,
        agent=agent,
        context=context_tasks,
    )
