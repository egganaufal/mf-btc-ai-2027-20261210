"""One line for 2027: Bitcoin and AI agents.

Writes a single honest, checkable prediction to entry.txt in the
output directory. Deterministic, standard library only, no network.
"""

import os
import sys
from pathlib import Path

# The prediction, built to the brief: confidence stated plainly (65%),
# a dated event the end of 2027 can prove right or wrong (a 1M-user
# platform letting agents spend over Lightning unsupervised), and an
# honest counterweight (stablecoins, not Bitcoin, settle most agent
# payments) so it reads as a forecast, not promotion. The mechanism is
# the point: agents cannot open bank accounts, so a permissionless
# wallet reaches them first, while volatility keeps everyday agent
# spending in stablecoins.
LINE = (
    "65% call: by 31 Dec 2027, AI agents get Bitcoin wallets before "
    "bank accounts — a 1M-user platform lets them spend over Lightning "
    "unsupervised — yet stablecoins settle most agent payments."
)

MAX_CHARS = 200


def check_gate(text: str) -> None:
    """Refuse to write anything the competition gate would reject."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    # The file carries one trailing newline, so count it too.
    if len(text) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(text) + 1} chars, over {MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> int:
    check_gate(LINE)
    out = output_dir()
    try:
        out.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        # The grader mounts the output dir ready-made; if we cannot
        # create it but it already exists, writing may still work.
        if not out.is_dir():
            raise
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
