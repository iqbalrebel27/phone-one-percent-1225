"""Phone at 1%: the funniest excuse, in one line.

The phone tells it plainly: a toddler handed it to the dog, the dog
buried it, and its owner dug it back up for the pettiest possible
reason. The last clause is the punchline, so nothing follows it.
"""

from pathlib import Path

LIMIT = 140

# The entry itself. One line, first person, the excuse up front and
# the twist saved for the final words.
EXCUSE = (
    "I'm at 1% because your toddler handed me to the dog, "
    "the dog buried me in the garden, and you dug me up "
    "just to check the time."
)


def fallbacks():
    """Four ways to find where the line should land."""
    here = Path(__file__).resolve().parent
    yield here / "entry.txt"
    yield Path.cwd() / "entry.txt"
    yield Path("entry.txt")
    yield here.parent / "entry.txt"


def main():
    line = " ".join(EXCUSE.split())
    assert "\n" not in line
    assert len(line) <= LIMIT, f"{len(line)} chars over the {LIMIT} gate"
    assert "1%" in line
    assert line.endswith("check the time."), "twist must land last"
    for target in fallbacks():
        try:
            target.write_text(line + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(line)


if __name__ == "__main__":
    main()
