"""Funniest Robot Vacuum Dating Bio entry.

Writes one dating-app bio, in the voice of a robot vacuum cleaner,
to /output/entry.txt for the make.fun judge.
"""

from pathlib import Path

BIO = (
    "6 inches tall, quiet, knows where every crumb lives. "
    "I only beep when I'm stuck \u2014 usually on you."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(BIO + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
