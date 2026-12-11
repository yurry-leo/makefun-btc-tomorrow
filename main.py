"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (155 characters, cap is 160) to /output/entry.txt:
an exact BTC/USD close call for tomorrow and the catalyst behind it.
"""

import os

CALL = (
    "BTC/USD closes tomorrow at $44,850: expiring-options gamma unwind "
    "plus a third day of spot ETF outflows drag it through $46,000 "
    "support into weekend books."
)


def main() -> None:
    # Gate: UTF-8 text of 1-160 characters, not only whitespace.
    # Keep it one sentence: a single terminal period, no newlines, so a
    # trailing newline can never push the file past the 160-char cap.
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert CALL == CALL.strip() and "\n" not in CALL
    assert CALL.endswith(".") and CALL.count(". ") == 0
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(f"wrote {len(CALL)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
