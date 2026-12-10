"""One Line for 2027: Bitcoin and AI.

Revised prediction: irreversible Bitcoin transfers are exactly where
autonomous agents will hit a human guardrail, so BTC ends up treated
as savings to be guarded rather than cash to be spent.
"""

import os
from pathlib import Path

ENTRY = (
    "65% odds: by 31 Dec 2027, at least two major AI-agent wallets will "
    "require a human co-signer for Bitcoin transfers over $1,000 — "
    "BTC becomes the vault, not the wallet."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
