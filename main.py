#!/usr/bin/env python3
"""Entry for make.fun bounty: My Houseplant Died, One Sentence: Its Funniest Excuse.

Writes one sentence to /output/entry.txt: the excuse a houseplant gives its
owner for dying while the owner was away on holiday. Stdlib only.
"""

import os

SENTENCE = (
    "You left a note saying 'you've got this,' so I believed you, and then I "
    "died of thirst while the succulent next to me — unwatered since March — "
    "watched me go with a smirk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
