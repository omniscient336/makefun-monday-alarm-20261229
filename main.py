"""One-line excuse for the Monday morning everything went wrong.

Draft pick: the clock escalation 6, 6:10, 6:15 beat the keys-in-the-fridge
template because timed specificity makes the disaster feel lived, and the
shower negotiation lands last.
Verified locally after a run: 89 characters, inside the 160-character cap.
"""

import os

LINE = "Monday ate my alarm at 6, my keys at 6:10, and by 6:15 I was negotiating with the shower."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
