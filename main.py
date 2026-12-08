"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to entry.txt: a streak
milestone badge that mints only on the day a check-in streak hits
7, 30 or 100 days, turning the passport's rising streak counter into
a daily reason to check in and mint.
"""

import os

ENTRY = (
    "Add a streak milestone badge that mints only on the day a "
    "check-in streak hits 7, 30 and 100 days, so the passport's "
    "rising streak counter turns each daily check-in into a badge "
    "mint users refuse to break."
)


def main():
    if not 1 <= len(ENTRY) <= 240 or not ENTRY.strip():
        raise ValueError("entry must be 1-240 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
