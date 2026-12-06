"""One Line, 2027 — make.fun entry.

Writes a single sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. The call is grounded in the live Bitcoin price at
build time (Hyperliquid allMids, 2026-12-06 ~07:15 WIB): BTC $43,313.
Stdlib only; no network access at run time.
"""

import os

ENTRY = (
    'Bitcoin is $43,313 today; in 2027 it prints $150,000 and the '
    'people who called it dead will call it "a prudent 2% allocation."'
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
