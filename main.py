"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

One line, at most 160 characters, written to entry.txt.
The line: the router triaged the call against the fridge's firmware
update and the oat milk won.
"""
import os

# Revised after a local run: kept the fridge triage, dropped the
# longer eviction draft so the punchline lands at the end.
TEXT = (
    "I dropped your call for the fridge's firmware update \u2014 "
    "keeping the oat milk at 38\u00b0F felt higher-stakes than your Q3 sync."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
