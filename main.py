#!/usr/bin/env python3
"""Apakah semua air sama? — writes the one-line entry to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the entry is a fixed
string, so every run produces byte-identical output.
"""

ENTRY = (
    "Tidak, airnya sama \u2014 yang beda cuma botol dan ceritanya, "
    "makanya yang satu gratis, yang satu sepuluh ribu."
)


def entry_text() -> str:
    """The one-line answer, in Indonesian, with its reason built in."""
    return ENTRY


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


def main() -> None:
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
