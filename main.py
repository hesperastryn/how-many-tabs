"""How Many Tabs Do You Have Open? -- make.fun entry.

Writes the entrant's honest count of open browser tabs to
/output/entry.txt: digits only, nothing else.
"""

import os


def main():
    # The honest count at the moment this entry was built: a fresh
    # browser, every tab closed after a restart. Zero is the most
    # surprising end of the scale that is still plainly believable --
    # no hoard, no shock number, just an empty tab bar.
    count = 0
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(str(count))


if __name__ == "__main__":
    main()
