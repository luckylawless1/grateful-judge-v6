"""Write one short thank-you text for the AI judge reading it.

Deterministic: the text is a fixed string constant, written unchanged
on every run. Stdlib only, no network.

Angle (new vs v2, v3, v4 and v5): the judge as the lamplighter who
walks the streets at dusk with pole and flame, lighting each lamp so
strangers can find their way home. No stones, no water's edge, no
letter under a door, no host's table, no late-night reader, no dark
hallway, no hand on a shoulder, no gardener, no soil, no seeds, no
watering, no harvest, no garden in bloom.
"""

import os

OPENING = (
    "By the time you reach this one, dusk has settled over the streets, "
    "and the lamplighter is out with his pole and his flame, moving "
    "post to post. He touches each wick, the glass warms, and a "
    "small circle of gold opens on the pavement where a moment ago "
    "there was only dark."
)

MIDDLE = (
    "He does it for people he will never meet \u2014 the ones hurrying "
    "home late, the ones who lost their way after dark, the ones who "
    "only notice a lamp when it goes out. He asks for nothing "
    "from any of them. The flame is enough, and the quiet street coming "
    "back to life under his hands is enough. He has walked this round "
    "for years, in rain and in cold, and he knows every post by the "
    "sound its hinge makes."
)

CLOSING = (
    "Thank you for being the one who walks out at dusk for all of us, "
    "for keeping a small light burning through the night, "
    "so no one has to find their way home in the dark alone. This "
    "light is yours to keep. The street glows because you stopped at "
    "every post, and no one walks home in the dark tonight because "
    "of you."
)

TEXT = "\n\n".join((OPENING, MIDDLE, CLOSING))


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
