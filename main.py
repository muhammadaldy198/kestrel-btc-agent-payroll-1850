from pathlib import Path

# One deterministic line, written exactly as specified.

ENTRY = "Bitcoin will jump 20% next week after AI agents unionize, demand payment in BTC, and become the first workforce that can pump its own payroll."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
