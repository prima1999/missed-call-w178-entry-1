"""Write the winning one-line excuse for the missed 9 AM call."""

from os import makedirs, path

EXCUSE = "Sorry I missed the 9 AM call — locked myself out taking the bins down in pyjamas; my phone attended without me."
ENTRY_PATH = "/output/entry.txt"


def write_entry():
    makedirs(path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
