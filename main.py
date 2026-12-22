"""Write the mosquito's one line to the entry file."""

import os

LINE = "3:12 a.m., in the tinsel on your tree, I bit your earlobe—mistletoe, but make the kiss itchy."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
