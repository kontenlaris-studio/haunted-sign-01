#!/usr/bin/env python3
"""The funniest sign for the door of a haunted server room.

Entry for make.fun bounty "Funniest Sign on a Haunted Server Room Door"
(u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a).

The line is the sign itself: deadpan facility wording about a ghost who
has quietly become the night-shift operator. One scene, one twist, and
the punch lands in the final clause. 107 characters, under the 120 cap.
"""

import os

ENTRY = (
    "SERVER ROOM: Haunted since 2019. The ghost still runs the nightly "
    "backup \u2014 do not thank him, he hates that."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
