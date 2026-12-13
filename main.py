"""Deterministic make.fun entry writer for Bitcoin's Friday 18 Dec 2026 call."""

import os
from pathlib import Path

CALL = (
    "$46,200 on Friday 18 Dec: after $238.3M in Thu-Fri spot ETF outflows, "
    "weekday redemptions fade the thin weekend bounce."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
