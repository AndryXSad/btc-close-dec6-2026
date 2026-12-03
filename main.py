"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short forecast to /output/entry.txt: a specific Bitcoin price
in US dollars for the close of 6 December 2026 (the day after entries
close on 5 Dec 2026 14:20 UTC), plus two sentences of reasoning.

The call: $55,850, the 61.8% Fibonacci retracement of the 3 Dec 2026 flush
($58,935 -> $50,855, -12% in a day). The sell-off was panic over
NSA/Cloudflare post-quantum cryptography warnings, not a protocol break,
so dip buyers have three sessions (4, 5 and 6 Dec) to reclaim that level,
stopping short of $57,300 broken support. The call is wrong if $52,000
breaks again.

Stdlib only. No network, no secrets, no input files.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin closes 6 Dec at $55,850, the 61.8% retracement of the "
    "$58,935 to $50,855 flush. The sell-off was panic over post-quantum "
    "warnings, not a broken protocol, so buyers reclaim that level over "
    "three sessions, stopping short of $57,300 support. "
    "Wrong if $52,000 breaks again."
)


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry must be 1-280 characters, got {len(text)}",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate requires UTF-8 text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(out_path, encoding="utf-8") as fh:
        if fh.read() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
