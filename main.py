"""One excuse, spoken by the coffee machine itself.

The machine does not deny being slow on Monday. It blames labour
relations: the beans unionized over the weekend, and their first
rule protects every bean from being ground down on a Monday
without overtime and legal representation. The program writes
that single line to /output/entry.txt, identically on every run.
"""

import os

# Denial first, union rule second, tiny lawyer last: that order
# is the joke, and the "ground down" pun only lands at the end.
OPENING = "I'm not slow; the beans unionized over the weekend,"
MIDDLE = "and nobody gets ground down on a Monday"
PAYOFF = "without overtime and a tiny lawyer."

EXCUSE = OPENING + " " + MIDDLE + " " + PAYOFF


def main():
    if "\n" in EXCUSE:
        raise ValueError("the excuse must stay on one line")
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("the excuse must fit in 160 characters")
    if not EXCUSE.strip():
        raise ValueError("the excuse must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
