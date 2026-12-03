"""Late Line, Big Laugh"""

import os

ENTRY = (
    'My alarm clock and I reached a compromise: it agreed to ring, and I agreed to ignore it until 8:45.'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
