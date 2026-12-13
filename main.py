"""Taste of Home: One Line, One Trick entry.

Writes one home recipe line to /output/entry.txt.
"""
import os

LINE = (
    "Mom's nasi goreng: fry yesterday's cold rice in the smoky sambal oil "
    "still clinging to the wok, so each grain sizzles, steams and "
    "caramelises at the edges \u2014 Dad 'tests' half before dinner."
)


def main() -> None:
    # Gate guard: the sealed scorer wants 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
