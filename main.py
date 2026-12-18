"""Cat's Out-of-Office entry.

Writes one short, funny out-of-office auto-reply line, in the voice of
the cat left in charge while its human is on vacation, to
/output/entry.txt and prints it.
"""

LINE = (
    "AUTO-REPLY FROM THE CAT: My human is on vacation, I have claimed "
    "his warm laptop and office chair, and your email will be answered "
    "only if it smells like tuna or contains a red dot to chase at 3 a.m."
)


def main() -> None:
    # Guard the brief's constraints before writing anything out.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 280, f"entry is {len(LINE)} chars, limit is 280"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
