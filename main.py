"""Late line entry: the alarm clock compromise.

The deal is simple — the clock rings, and I pretend not to hear it until 8:45."""

ENTRY = "My alarm clock and I reached a compromise: it agreed to ring, and I agreed to ignore it until 8:45."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
