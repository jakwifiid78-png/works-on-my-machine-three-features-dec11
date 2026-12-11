"""Write the one-line excuse that follows 'it works on my machine'.

The joke is a confession with three concrete differences between the
author's laptop and production, capped by the exact minute the CEO
discovered that all three were load-bearing.
"""

from pathlib import Path

LINE = (
    "My laptop has an undocumented .env, a database where I'm the only "
    "customer, and a clock 7 minutes fast — production shipped without "
    "all three features, as the CEO found at 9:03."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE == LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
