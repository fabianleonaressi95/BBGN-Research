"""Manual connectivity check; sends only a fixed, non-sensitive test prompt."""
from __future__ import annotations

from integrations.groq.client import GroqClient


def main() -> int:
    client = GroqClient()
    answer = client.ask(
        "Reply with exactly: GROQ_CONNECTION_OK",
        system="You are a connectivity test. Do not request or reveal secrets.",
    )
    print(answer.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
