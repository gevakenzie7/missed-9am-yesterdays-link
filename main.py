"""One-line excuse for missing the 9 AM call, for make.fun.

Mechanism memo (survey 15 Dec, playbook sections 16/20/21): the
brief bans the usual alarm and traffic lines and wants believable
first. So: literal apology voice, one remote-work scene anyone has
lived, causal times that lock the consequence (joined 8:58, twenty
minutes presenting to nobody), and the reveal last — it was
yesterday's link. Beat two escalates: he did not skip the call, he
performed it for an empty room.
"""

import os

LINE = (
    "Sorry I missed 9am — I joined at 8:58, presented to nobody for "
    "20 minutes, then saw it was yesterday's link."
)


def main():
    assert 1 <= len(LINE) <= 120, "entry must fit the 120-character cap"
    assert LINE.startswith("Sorry I missed 9am"), "literal excuse voice"
    assert LINE.endswith("link."), "reveal stays last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
