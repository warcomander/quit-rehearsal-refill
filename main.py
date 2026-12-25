"""Empty Mug, 3 PM: The Refill Text.

The mug sat through the owner's 2pm resignation rehearsal, twice,
hand gestures and all. It trades its silence for a refill and
writes that one text to /output/entry.txt.
"""

import os

ENTRY = (
    "It's 3. You rehearsed 'I quit' to me at 2, twice, "
    "with hand gestures. I'm empty. Refill me, I won't tell. Yet."
)


def write_entry() -> str:
    """Write the mug's one text where the grader reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return ENTRY


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
