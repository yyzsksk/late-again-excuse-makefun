"""Late Again: Funniest One-Line Excuse - make.fun entry (v2).

Writes a single line (under 160 characters) to /output/entry.txt: the
funniest excuse for being late to work, told deadpan to the boss.

The premise: aliens abducted the speaker, took one look at his
performance review, and gave him back. The self-deprecation does the
work: even the aliens didn't want him. The line is 107 characters, one
line, no trailing newline; the program is deterministic and writes
exactly that line every time it runs. No alarm, no traffic, no dog,
and a completely different premise from the v1 entry in this repo's
history (the self-driving car that went to work without its owner).
"""

EXCUSE = "Sorry I'm late, boss — I was abducted by aliens, but they gave me back when they saw my performance review."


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
