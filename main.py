"""The router finally confesses.

Writes the single entry line to /output/entry.txt, exactly as the
bounty asks: one sentence, deadpan, no trailing explanation.
"""

from pathlib import Path

CONFESSION = (
    "I slow your video calls down just enough that your boss "
    "thinks you're a very serious painting."
)


def main() -> None:
    # One line only: the confession lands harder without a footnote.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CONFESSION, encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    main()
