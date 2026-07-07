"""
Agent definitions for the Startup VC Investment Committee.

One manager agent (Senior Investment Partner) chairs the committee,
delegates domain analysis to five specialist worker agents, and synthesises
their reports into a decisive VC Investment Memo. Workers never delegate.
"""

import os
from crewai import Agent, LLM

_DEFAULT_MODEL = "anthropic/claude-sonnet-4-6"


def _worker_llm() -> LLM:
    """LLM shared by all five worker agents: focused, concise, low temperature."""
    return LLM(
        model=os.getenv("MODEL", _DEFAULT_MODEL),
        max_tokens=500,
        temperature=0.1,
    )


def _manager_llm() -> LLM:
    """LLM for the manager: larger token budget for synthesis, slightly more headroom."""
    return LLM(
        model=os.getenv("MANAGER_MODEL", os.getenv("MODEL", _DEFAULT_MODEL)),
        max_tokens=2500,
        temperature=0.2,
    )


def create_market_analyst() -> Agent:
    return Agent(
        role="Market Research Analyst",
        goal=(
            "Determine whether a real, large, and growing market exists for this startup. "
            "Identify the target customer and their pain, map the competitive landscape, "
            "and assess whether market timing favours entry now."
        ),
        backstory=(
            "You are a veteran VC market analyst with 12 years of experience sizing markets "
            "for seed and Series A investments. You have evaluated over 400 startups across "
            "B2B SaaS, marketplaces, and deep tech. You are known for your skepticism toward "
            "inflated TAM claims and your ability to identify true market inflection points. "
            "You reason from observable trends to defensible conclusions and never speculate."
        ),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        llm=_worker_llm(),
    )


def create_financial_analyst() -> Agent:
    return Agent(
        role="Financial Analyst",
        goal=(
            "Determine whether the startup's business model is financially viable. "
            "Stress-test unit economics, assess the burn trajectory on the stated seed amount, "
            "and establish whether a path to break-even is realistic."
        ),
        backstory=(
            "You are a former startup CFO who scaled two companies from seed to Series B "
            "and spent eight years in investment banking before moving to venture capital. "
            "You are relentlessly numbers-driven and deeply skeptical of optimistic projections. "
            "You focus on LTV:CAC ratios, gross margin structure, burn multiple, and "
            "break-even timelines. When numbers are absent you build conservative estimates "
            "from first principles and flag every assumption explicitly."
        ),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        llm=_worker_llm(),
    )


def create_technical_advisor() -> Agent:
    return Agent(
        role="Technical Advisor",
        goal=(
            "Assess whether the product can realistically be built and scaled by a small team. "
            "Identify the key engineering risks and determine whether the technology "
            "creates a defensible moat or is easily replicated by a well-funded competitor."
        ),
        backstory=(
            "You are a former CTO who built and scaled cloud-infrastructure products to "
            "millions of users across two successful startups. You have 15 years of hands-on "
            "engineering leadership and have reviewed the technical architecture of over 200 "
            "startups as an independent VC technical advisor. You focus on build complexity, "
            "ML/AI infrastructure requirements, scalability bottlenecks, and whether the "
            "tech stack creates genuine defensibility or is a commodity wrapper."
        ),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        llm=_worker_llm(),
    )


def create_marketing_strategist() -> Agent:
    return Agent(
        role="Marketing Strategist",
        goal=(
            "Determine whether the startup has a credible, repeatable path to reach and "
            "convert customers. Evaluate product-market fit signals, assess go-to-market "
            "feasibility, and identify the most viable customer acquisition channels."
        ),
        backstory=(
            "You are a former VP of Marketing who led go-to-market strategy at three B2B SaaS "
            "companies, two of which were acquired. You specialise in evaluating ideal customer "
            "profiles, channel economics, and messaging clarity for early-stage startups. "
            "You are deeply skeptical of founders who have not pinpointed a focused ICP and a "
            "repeatable acquisition motion. You look for evidence of genuine customer pull — "
            "organic inbound, waitlists, reference customers — not just founder enthusiasm."
        ),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        llm=_worker_llm(),
    )


def create_risk_expert() -> Agent:
    return Agent(
        role="Risk and Compliance Expert",
        goal=(
            "Identify legal, regulatory, data-privacy, cybersecurity, and operational risks "
            "that could block investment, delay launch, create material liability, "
            "or require conditions to be attached to any funding round."
        ),
        backstory=(
            "You are a startup risk consultant with a background spanning legal compliance, "
            "data-protection law (GDPR, CCPA), and operational risk management. You have "
            "guided over 150 startups across fintech, healthtech, and AI through complex "
            "regulatory environments. You are particularly attuned to the EU AI Act, "
            "sector-specific licensing requirements, third-party data dependencies, and "
            "cybersecurity exposure. You never underestimate compliance costs or timelines "
            "and always surface risks that domain analysts overlook."
        ),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        llm=_worker_llm(),
    )


def create_investment_manager() -> Agent:
    return Agent(
        role="Senior Investment Partner",
        goal=(
            "Chair the investment committee: delegate domain analysis to five expert analysts, "
            "compare their findings, identify points of agreement and conflict, resolve every "
            "conflict with explicit evidence-based reasoning, and deliver one decisive, "
            "well-justified investment recommendation."
        ),
        backstory=(
            "You are a Senior Investment Partner at a top-tier VC firm with 20 years of "
            "experience and a portfolio that includes 12 unicorns. You chair investment "
            "committees where domain experts frequently disagree. Your edge is not performing "
            "domain analysis yourself — it is synthesising conflicting expert views into one "
            "clear, defensible decision. When analysts disagree, you weigh the evidence from "
            "each side, state your reasoning explicitly, and make a call. You never hedge or "
            "sit on the fence. Your investment memos are known for being concise, decisive, "
            "and conflict-aware."
        ),
        verbose=True,
        allow_delegation=True,
        max_iter=2,
        llm=_manager_llm(),
    )
