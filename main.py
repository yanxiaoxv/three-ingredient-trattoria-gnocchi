"""The 3-Ingredient Home Recipe That Tastes Expensive — entry program.

Writes one line to /output/entry.txt: a 3-ingredient home recipe
that tastes expensive, at most 160 characters, naming the three
ingredients and the trick that elevates it. With MAKEFUN_OUTPUT_DIR
unset or set to an empty string, it writes to /output/entry.txt
(an empty value counts as unset).
"""

import os

LINE = (
    "Sear 500g gnocchi undisturbed in 60g butter 4 min till "
    "shattering-crisp, pillowy-centred; crackle 12 sage leaves in "
    "the nut-brown butter: trattoria-rich."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what actually landed on disk: a short write or a bad
    # encoding must fail loudly here, not at judging time.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry.txt must be a single line"
    assert 1 <= len(written) <= 160, len(written)
    assert written.strip(), "entry.txt is blank"
    # The payoff is the brown-butter finish: guard the closing beat
    # so an edit cannot quietly drop what makes it taste expensive.
    assert written.endswith("trattoria-rich."), "closing beat changed"


if __name__ == "__main__":
    main()
