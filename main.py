"""Needed Inside — a one-sentence excuse from the keys' point of view.

Writes the entry to /output/entry.txt.
"""

ENTRY = (
    "Your thumbprint gets welcomed, the door code gets texted to the "
    "neighbour, and we get forgotten in a drawer—so we locked ourselves "
    "inside, where tonight, juggling rain-soaked groceries with a thumb "
    "too wet to scan, you will finally need us again."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    words = len(ENTRY.split())
    print(f"{words} words, {len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
