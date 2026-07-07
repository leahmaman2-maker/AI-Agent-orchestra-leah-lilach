"""
Startup VC Investment Committee -- Hierarchical CrewAI System

Usage:
    python main.py "<startup idea>"

Example:
    python main.py "An AI platform that helps supermarkets reduce food waste
    by predicting product expiration, suggesting smart discounts, and
    optimizing inventory. The startup asks for $1M seed investment."

Environment variables (.env file or shell export):
    ANTHROPIC_API_KEY  -- required for Anthropic/Claude models (default provider)
    OPENAI_API_KEY     -- required if switching to OpenAI models
    MODEL              -- LLM for all five worker agents  (default: anthropic/claude-sonnet-4-6)
    MANAGER_MODEL      -- LLM for the manager agent       (default: same as MODEL)

Supported model strings:
    Anthropic : anthropic/claude-sonnet-4-6 | anthropic/claude-haiku-4-5-20251001
    OpenAI    : gpt-4o | gpt-4o-mini
"""

import sys
import os
import io

from dotenv import load_dotenv

# Force UTF-8 on Windows CP1252 terminals so CrewAI's emoji event bus never crashes.
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

load_dotenv()

_MIN_CHARS = 30
_SEP = "=" * 68

_BANNER = f"""
{_SEP}
  STARTUP VC INVESTMENT COMMITTEE -- HIERARCHICAL CREWAI SYSTEM
{_SEP}
  Manager : Senior Investment Partner          (1 agent)
  Workers : Market | Financial | Technical
            Marketing | Risk & Compliance      (5 agents)
  Process : Hierarchical  |  verbose=True
{_SEP}
"""


def _validate_input(text: str) -> str:
    """Return stripped input, or exit with a helpful message if it is too short."""
    text = text.strip()
    if len(text) < _MIN_CHARS:
        print(
            f"\n[ERROR] Description too short ({len(text)} chars; minimum {_MIN_CHARS}).\n"
            "Provide enough detail for the agents to produce meaningful analysis.\n"
        )
        sys.exit(1)
    return text


def _check_api_key() -> None:
    """Exit with a clear message when no supported API key is configured."""
    if not os.getenv("ANTHROPIC_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print(
            "\n[ERROR] No API key found.\n"
            "Set ANTHROPIC_API_KEY or OPENAI_API_KEY in your .env file.\n"
            "See .env.example for a template.\n"
        )
        sys.exit(1)


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)

    startup_idea = _validate_input(" ".join(sys.argv[1:]))
    default_model = os.getenv("MODEL", "anthropic/claude-sonnet-4-6")

    print(_BANNER)
    print(f"  Startup : {startup_idea}")
    print(f"  Workers : {default_model}")
    print(f"  Manager : {os.getenv('MANAGER_MODEL', default_model)}")
    print(_SEP)
    print()

    _check_api_key()

    # Deferred import: crew.py must load after dotenv so all env vars are present.
    from crew import StartupAnalysisCrew
    from tasks import REPORT_PATH

    try:
        result = StartupAnalysisCrew(startup_idea).run()
    except RuntimeError as exc:
        print(f"\n[ERROR] {exc}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n[INFO] Analysis interrupted by user.")
        sys.exit(0)

    print(f"\n{_SEP}")
    print("  FINAL VC INVESTMENT MEMO")
    print(f"{_SEP}\n")
    print(result)
    print(f"\n{_SEP}")
    print(f"  Report saved to: {REPORT_PATH}")
    print(f"{_SEP}\n")


if __name__ == "__main__":
    main()
