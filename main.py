"""Entry program for the make.fun bounty "Funniest Error Message
for Real Life Wins".

Writes the error message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY_TEXT = (
    "ERR_THERMAL_SKEW (E-120): Heating leftovers for 120 seconds "
    "produced a 212-degree ceramic bowl around a 36-degree "
    "lasagna core."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 180, "line must fit the 180-character gate"
    assert len(ENTRY_TEXT.split()) <= 25, "one sentence, 25 words or fewer"
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
