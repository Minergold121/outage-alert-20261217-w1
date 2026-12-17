"""Emit the outage alert the on-call channel deserves."""

from pathlib import Path

ALERT = "Cache Cleared Itself (now every user is the load test)"
CHAR_LIMIT = 140


def render_alert() -> str:
    headline = ALERT.split(" (", 1)[0]
    assert len(headline.split()) == 3, headline
    assert 0 < len(ALERT) <= CHAR_LIMIT
    assert ALERT.endswith(")")
    return ALERT


def publish() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_alert(), encoding="utf-8")


if __name__ == "__main__":
    publish()
