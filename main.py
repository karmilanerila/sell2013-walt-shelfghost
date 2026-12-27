"""Write the entry text for the Sell One Thing bounty."""

from pathlib import Path

from entry_text import ENTRY


def main() -> None:
    Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
