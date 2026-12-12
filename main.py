"""Entry for make.fun competition: First Day Advice for a Brand-New AI Agent."""

import os

LINE = (
    "On day one, read before you write, ask before you delete, and never "
    "trust a green checkmark that hasn't shown you what it actually ran."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: First Day Advice
