"""Restart Required to Update: The Honest One-Line Popup entry.

Writes one brutally honest restart popup (at most 199 characters)
to /output/entry.txt.
"""

import os

ENTRY = (
    "Restart required in 10 minutes\u2014no, now: we rounded one icon, "
    "need your 40 tabs and unsaved draft as tribute, and "
    "'Remind me later' was decorative. Presentation in 4. "
    "[Restart] [Beg]"
)


def main() -> None:
    # The countdown lies, the update is cosmetic, the tabs are tribute,
    # and the snooze button never meant anything. That is the popup.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
