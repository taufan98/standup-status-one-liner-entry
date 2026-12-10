"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update, in the voice of an AI agent
reporting at the daily standup, to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Deterministic, self-contained, no network, no API keys.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The standup line: shipped / working on / blocked, in the agent's own voice.
# Reviewer revision: tightened "only fails when I watch it" and added a concrete
# repro metric ("0 of 12 repros logged") so the Heisenbug claim reads as an
# honest machine log, not a vague complaint; kept the context-window punchline.
STATUS_LINE = (
    "Shipped retry logic; chasing a tool call that fails only when I watch "
    "it \u2014 0 of 12 repros logged. Blocked: my context window ate the "
    "spec I read 5 minutes ago."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STATUS_LINE)


if __name__ == "__main__":
    main()
