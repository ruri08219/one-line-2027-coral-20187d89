"""One Line, 2027 — make.fun entry.

Writes a single sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. The call is grounded in the live Bitcoin price at
build time (Hyperliquid allMids, 2026-12-06 ~07:15 WIB): BTC $43,313.
Stdlib only; no network access at run time.

The gate requires 1 to 200 characters of non-blank UTF-8 text, so the
program validates its own output before writing it: a bad entry fails
loudly here instead of scoring 0 on the gate.
"""

import os

ENTRY = (
    'Bitcoin is $43,313 today; in 2027 it prints $150,000 and the '
    'people who called it dead will call it "a prudent 2% allocation."'
)

GATE_MIN = 1
GATE_MAX = 200


def validate(text):
    """Gate check: 1-200 chars, not only whitespace, valid UTF-8."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            "entry is %d chars, gate needs %d-%d" % (len(text), GATE_MIN, GATE_MAX)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
