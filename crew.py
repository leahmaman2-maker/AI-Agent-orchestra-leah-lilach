"""
Crew assembly for the Startup VC Investment Committee.

Wires together one manager agent, five worker agents, six tasks, and the
CrewAI hierarchical process. The manager delegates each domain task to the
appropriate worker, then synthesises all five reports into the final
VC Investment Memo. The memo is printed to the terminal and saved to
outputs/report.md via the synthesis task's output_file parameter.
"""

import os
from crewai import Crew, Process

from agents import (
    create_market_analyst,
    create_financial_analyst,
    create_technical_advisor,
    create_marketing_strategist,
    create_risk_expert,
    create_investment_manager,
)
from tasks import (
    OUTPUTS_DIR,
    create_market_task,
    create_financial_task,
    create_technical_task,
    create_marketing_task,
    create_risk_task,
    create_synthesis_task,
)


class StartupAnalysisCrew:
    """Hierarchical CrewAI crew that analyses a startup idea as a VC investment committee."""

    def __init__(self, startup_idea: str) -> None:
        self.startup_idea = startup_idea

    def run(self) -> str:
        """
        Assemble and run the crew. Returns the final VC Investment Memo as a string.
        The memo is also written to outputs/report.md by the synthesis task.

        Raises RuntimeError with a user-readable message on any execution failure.
        """
        os.makedirs(OUTPUTS_DIR, exist_ok=True)

        # Five specialist worker agents — each covers one analytical domain.
        market_analyst = create_market_analyst()
        financial_analyst = create_financial_analyst()
        technical_advisor = create_technical_advisor()
        marketing_strategist = create_marketing_strategist()
        risk_expert = create_risk_expert()

        # One manager agent — chairs the committee, delegates, resolves, decides.
        manager = create_investment_manager()

        # Worker tasks — one per domain, each assigned to its specialist.
        market_task = create_market_task(market_analyst, self.startup_idea)
        financial_task = create_financial_task(financial_analyst, self.startup_idea)
        technical_task = create_technical_task(technical_advisor, self.startup_idea)
        marketing_task = create_marketing_task(marketing_strategist, self.startup_idea)
        risk_task = create_risk_task(risk_expert, self.startup_idea)
        worker_tasks = [
            market_task,
            financial_task,
            technical_task,
            marketing_task,
            risk_task,
        ]

        # Synthesis task — manager receives all five worker outputs via context.
        synthesis_task = create_synthesis_task(manager, self.startup_idea, worker_tasks)

        crew = Crew(
            name="VC Investment Committee",
            agents=[
                market_analyst,
                financial_analyst,
                technical_advisor,
                marketing_strategist,
                risk_expert,
            ],
            tasks=[*worker_tasks, synthesis_task],
            manager_agent=manager,
            process=Process.hierarchical,
            verbose=True,
        )

        try:
            result = crew.kickoff()
            return result.raw
        except Exception as exc:
            raise RuntimeError(
                f"Crew execution failed: {exc}\n"
                "Check your API key, model name, and network connection."
            ) from exc
