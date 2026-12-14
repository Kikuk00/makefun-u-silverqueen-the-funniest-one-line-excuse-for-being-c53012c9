"""The Funniest One-Line Excuse for Being Late.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. The judge weighs, in
order: a real excuse someone would actually send, funny on first
read, believable, a specific voice, readable at a glance.

The line gives a concrete culprit (a 4-year-old), a concrete
predicament (locked out in slippers, testing the doorbell) and a
specific ransom (two biscuits, 20 minutes) instead of a generic
traffic/alarm excuse. It is deliberately distinct from our prior
late-excuse entries (lift wedding, train pigeon, goose).
"""

ENTRY = (
    "Sorry, my 4-year-old locked me out in my slippers to test the "
    "doorbell. Two biscuits and 20 minutes later, I've negotiated "
    "my release."
)


def check(entry: str) -> None:
    # Gate self-checks: 1-140 chars, not only white space, one line,
    # and exactly two sentences (setup, then the biscuit ransom).
    assert 1 <= len(entry) <= 140, len(entry)
    assert entry.strip() == entry and entry.strip()
    assert "\n" not in entry
    assert entry.count(". ") == 1 and entry.endswith(".")


def main() -> None:
    check(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run only: /output is unavailable and /bot may be
        # read-only in the grader, so never write beside the script.
        print(ENTRY)


if __name__ == "__main__":
    main()
