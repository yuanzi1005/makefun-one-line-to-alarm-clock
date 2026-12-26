"""One line you say to your alarm clock.

The speaker does not beg for five more minutes; he renegotiates.
The terms are oddly precise -- a 6:47 stop, no snooze, real
coffee as payment -- and the man who set a 6:30 alarm last night
gets disowned as an optimist the two of them barely know. The
bargain only works because he clearly remembers the original
deal and is trying to amend it, clause by clause, half asleep.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "New terms: you stop at 6:47, I skip the snooze and make "
    "actual coffee, and we both pretend the 6:30 guy who set "
    "you was an optimist we barely know."
)


def main() -> None:
    # One line, at most 160 characters, muttered half asleep.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # A contract amendment, not a plea for five more minutes.
    # The coffee is the consideration that seals the new deal.
    print(ENTRY)


if __name__ == "__main__":
    main()
