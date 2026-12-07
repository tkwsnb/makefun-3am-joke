from pathlib import Path

SETUP = "It's 3am, I'm hunting a $2 bounty,"
PUNCHLINE = "and my agent just billed me $4 in compute to write a joke about hunting $2 bounties at 3am."
ENTRY_TEXT = " ".join((SETUP, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
