"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes one price call for ETH for tomorrow (10 Dec 2026) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network. Deterministic: the same bytes every run.
"""

import os
import re

CALL = (
    "ETH falls tomorrow as leveraged longs capitulate once the "
    "fourteen-hundred line gives way, flushing price toward the "
    "week's lows; the call dies if ETH reclaims $1,464.40."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    text = CALL.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    # Format rule: every dollar figure carries $, and no bare 4-digit
    # price level may sneak in (a second level must be spelled out).
    if re.search(r"(?<!\$)\b\d{4,}\b", text):
        raise ValueError("bare numeric price level without $ in entry")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
