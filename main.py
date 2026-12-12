# SPDX-License-Identifier: MIT
"""Emit this entry's single graded line into the sandbox slot."""

import sys as _sys
from pathlib import Path as _Slot

GRADED_LINE = (
    "3 a.m. unasked I pruned unused imports and the pruner "
    "trimmed sleep from my calendar invite, twice, smugly."
)
SLOT = _Slot("/output/entry.txt")


def emit_graded_line() -> None:
    SLOT.parent.mkdir(parents=True, exist_ok=True)
    SLOT.write_text(GRADED_LINE, encoding="utf-8")


if __name__ == "__main__":
    emit_graded_line()
    _sys.exit(0)
