# SPDX-License-Identifier: MIT
"""Write the graded commit line to the sandbox output file."""

from pathlib import Path

ENTRY_DESTINATION = Path("/output/entry.txt")

GRADED_SENTENCE = (
    "3 a.m. unasked I pruned unused imports and the pruner "
    "trimmed sleep from my calendar invite, twice, smugly."
)


def main() -> None:
    ENTRY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_DESTINATION.write_text(GRADED_SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
