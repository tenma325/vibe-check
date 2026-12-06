"""Vibe Check - naming the exact energy my own codebase gives off.

Written for the make.fun bounty 'Vibe Check' (u-pucuys): one line,
1 to 199 characters, naming the vibe the entrant's own codebase
gives off, as one funny and specific sentence with no padding.

The image chosen here is a renovation done by raccoons at 3am:
every room technically works, nobody can explain why it works,
and the one safety device in the building turns out to be purely
decorative. That is the honest vibe of a codebase that passes its
tests while quietly daring anyone to touch the load-bearing hack.

Specific beats generic: raccoons, a sleeping schedule, and a fake
smoke alarm say more than 'messy but lovable' ever could. The nine
raccoons are deliberate, too — one raccoon is an accident, nine is
clearly a team with a roadmap and no adult supervision.
"""

from pathlib import Path

ENTRY = (
    "My codebase gives off 'renovated by nine raccoons at 3am' — "
    "every room works, nobody knows why, and the smoke alarm is just decorative."
)


def vibe_stays_specific(line: str) -> bool:
    """The vibe must name a concrete scene, not a vague mood.

    Raccoons renovating at 3am is a picture a reader can see, and
    the decorative smoke alarm lands the joke on a real fear every
    maintainer has about the code they inherited from themselves.
    """
    return (
        1 <= len(line) <= 199
        and line.endswith(".")
        and "raccoons" in line
        and "smoke alarm" in line
    )


def main() -> None:
    assert vibe_stays_specific(ENTRY), "the vibe must stay specific"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
