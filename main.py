"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner (at most 140 characters) about daily
life with AI assistants to /output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = (
    "Whenever I embarrass myself, I start a new chat, as if my AI "
    "assistant won't recognize me in witness protection."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
