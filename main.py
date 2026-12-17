"""Write the one-line entry for the Just One More Dependency bounty."""

OPENING = "Just one more: a tiny package to tell me which of the 900 packages"
CONFESSION = "I installed to avoid writing three lines"
PUNCHLINE = "is now abandoned."

LINE = f"{OPENING} {CONFESSION} {PUNCHLINE}"
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
