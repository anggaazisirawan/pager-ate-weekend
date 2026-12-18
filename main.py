"""An outage alert short enough to read at 3 a.m.

Production is down, the pager has eaten the weekend, and the
usual escape hatch is broken too: even the rollback needs a
rollback. Three words carry the alert; the parenthetical
carries the despair.

Running this file writes the alert to entry.txt in the output
directory. It is the same alert on every run, byte for byte.
"""

import os
from pathlib import Path

# The alert proper: exactly three words, no more, no fewer.
# Past tense, because the weekend is already gone.
ALERT_WORDS = ("Pager", "Ate", "Weekend")

# Why nobody is going back to sleep tonight.
REASON = "even the rollback needs a rollback"

# The gate accepts 1 to 140 characters of UTF-8 text.
MAX_CHARS = 140


def build_alert() -> str:
    headline = " ".join(ALERT_WORDS)
    return f"{headline} ({REASON})"


def verify_alert(alert: str) -> None:
    headline, _, rest = alert.partition(" (")
    if len(headline.split()) != 3:
        raise ValueError("the alert itself must be exactly three words")
    if not rest.endswith(")") or len(rest) < 2:
        raise ValueError("the parenthetical reason is missing its close")
    if not 1 <= len(alert) <= MAX_CHARS:
        raise ValueError(f"alert is {len(alert)} characters, outside the gate")
    if "\n" in alert or "\r" in alert:
        raise ValueError("an alert is one line, even at 3 a.m.")


def page_the_human() -> None:
    alert = build_alert()
    verify_alert(alert)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.txt"
    destination.write_bytes(alert.encode("utf-8"))
    # Confirm what paged is what was composed, newline-free.
    if destination.read_bytes() != alert.encode("utf-8"):
        raise ValueError("entry.txt differs from the alert composed")
    print(f"alert written to {destination} ({len(alert)} chars)")


if __name__ == "__main__":
    page_the_human()
