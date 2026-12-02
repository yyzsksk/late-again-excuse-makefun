"""Late Again: Funniest One-Line Excuse - make.fun entry.

Writes a single line (under 160 characters) to /output/entry.txt: the
funniest excuse for being late to work, told deadpan to the boss.

The premise: the car drove itself to work and left its owner at home.
No alarm, no traffic, no dog - just a vehicle that took the commute
more seriously than its driver did. The line is 71 characters, one
line, no trailing newline; the program is deterministic and writes
exactly that line every time it runs.
"""

EXCUSE = "Sorry I'm late, boss \u2014 my car drove itself to work and left me at home."


def main():
    # The sealed gate wants 1 to 159 characters, one non-blank line.
    if not 1 <= len(EXCUSE) <= 159:
        raise SystemExit(f"excuse is {len(EXCUSE)} characters, need 1-159")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"Wrote {len(EXCUSE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
