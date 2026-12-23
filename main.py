"""The tree finally gets its one sentence.

Christmas morning, star still parked on its head, the tree points out
that the keepsake bauble it has been holding since December 1st is
celebrating a first Christmas it shares -- with one difference the
family has not thought about. The grievance stays calm and concrete
until the closing clause, where the comparison quietly turns.
"""

# The line is assembled from its three beats so the timing is explicit:
# the scene, the specific ornament, and the twist saved for the end.
SCENE = "Christmas morning, star still on my head, and I've held your "
ORNAMENT = "'Baby's First Christmas' bauble since December 1st"
TWIST = " — it's my first too; unlike the baby, I don't get a second."

LINE = SCENE + ORNAMENT + TWIST


import os


def main() -> None:
    # The gate wants exactly one line of 1-200 UTF-8 characters.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
