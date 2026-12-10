"""Entry for Wi-Fi Password Punchline Sprint.

One line of comedy about Wi-Fi passwords: the password taped under
the router, and what the guests end up photographing instead. The
program validates a 200-character gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "The Wi-Fi password lives on a sticky note under the router, so "
    "guests photograph the router like a tourist attraction, and it "
    "now has more followers than I do."
)


def build_entry() -> str:
    """Return the Wi-Fi line: sticky note, photographed router.

    Revised draft: "lives on a sticky note" instead of "taped under"
    (the note is the joke's home, not the tape), and the router is
    now a tourist attraction, which earns the followers punchline.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one line, within the limit."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
