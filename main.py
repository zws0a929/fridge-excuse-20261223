"""The 2 AM Fridge Excuse.

A smart fridge, caught empty at 2 AM, offers its defence.
Draft one: keep it short, give the fridge a voice, land a turn.
"""

import os

# First candidates, kept here while the line is sharpened:
# - "The snacks filed a restraining order; I cannot discuss their location."
# - "I defrosted emotionally and ate everything; stop opening me for closure."
# - "Technically, you ate them yesterday; I merely kept the crime scene cold."
# Round two: "yesterday" is vague; a midnight raid puts the fridge in
# the scene as the victim, and "merely" gives it dry, injured dignity.
# Round four: one added word, "again", makes the human a repeat
# offender and the fridge the long-suffering witness. That is the joke.
EXCUSE = "You raided me at midnight, again; I merely kept the crime scene cold."


def main():
    # The gate wants 1-100 UTF-8 characters; the brief caps the line
    # at 15 words. Guard both here so a later edit cannot break them.
    assert 1 <= len(EXCUSE) <= 100
    assert len(EXCUSE.split()) <= 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
