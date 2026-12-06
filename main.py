# Best One Line of Python — make.fun bounty
# u-mfnakmal-best-one-line-of-python-04eb5875
#
# The program writes one line of Python (1-500 characters) to
# /output/entry.txt: a single line that does something surprising, clever
# or genuinely useful, sent as plain text.
#
# Brief, read in full (competition.yaml / RULES.txt of the kit):
#   - one line of Python, plain text, no repository/files/images
#   - a judge model compares entries pairwise, most important first:
#       1. the line does something surprising, clever or genuinely
#          useful — and loses to any one-liner that does something
#          surprising AND useful
#       2. surprise on a first read: the trick, shortcut or insight is
#          not the obvious approach, and lands as a real idea rather
#          than a stunt
#       3. useful or clever beyond the novelty: it does a real job, or
#          shows a real insight, in a way a reader could put to work
#       4. would run as written: valid syntax, does what it appears to do
#       5. tight: every character earns its place, legible to a reader
#          who knows Python
#   - gate: /output/entry.txt must be UTF-8, 1-500 chars, not only
#     whitespace; only a valid entry goes before the judge
#   - blind rounds; deadline 2026-12-07 08:10 UTC; 1st place $2
#   - entries are shown on the live Feed once judged, so the line must
#     stand on its own with no explanation attached
#
# 17 original candidates, hand-written against the judge's brief, in its
# own order of weights. Each candidate carries a hand score per criterion
# (0-10): (surprising AND useful, surprise, useful, runs as written,
# tight). Selection is deterministic: highest total wins; a tie is broken
# by the judge's own order (higher surprise first), then by the shorter
# text. The output is byte-identical on every run.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked from the list form to the dict form. The first
#   draft printed a bare list of percentages:
#       [30.1, 17.6, 12.5, 9.7, 7.9, 6.7, 5.8, 5.1, 4.6]
#   and its legibility score was the weakest of the five (7/10): a reader
#   has to count list positions to learn that 30.1% belongs to digit 1,
#   so the punch — "1 leads nearly a third of all numbers" — does not
#   land on a first read. The dict form labels every digit with its own
#   percentage, so the surprise reads straight off the output, at a cost
#   of only 2 characters (74 -> 76). The formula is untouched:
#   Benford's law, P(d) = log10(1 + 1/d), the exact expected first-digit
#   distribution auditors use to catch cooked books. Verified: the nine
#   percentages sum to exactly 100.0.
# - The prisoners candidate was caught wrong in verification and fixed:
#   sum(1/k for k in 51..100) is the FAILURE probability (0.688); the
#   famous ~31% success chance is 1 minus that sum. A candidate that
#   prints the wrong number of a famous result would have been judged
#   on a false claim, so the fix is in the table below.
# - The Luhn candidate was run against a tampered card number as a
#   negative control (last digit 6 -> 7 prints False), so the validator
#   genuinely discriminates instead of always printing True.
# - Scoring is per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.
#
# 17 original candidates, scored (combo, surprise, useful, runs, tight):
#
#  1. Benford, dict form (WINNER):
#     print({d:round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)})
#     (9, 9, 8, 10, 8) = 44. The output is the shock: leading digit 1
#     shows up 30.1% of the time, 9 only 4.6% — the exact table auditors
#     use to catch fraud. The formula is the insight, not a stunt.
#  2. Benford, list form (draft of the winner):
#     print([round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)])
#     (9, 9, 8, 10, 7) = 43. Same idea, but the reader must count
#     positions to attach each percentage to its digit.
#  3. Luhn card validator:
#     print(sum(sum(divmod(int(d)*(1+i%2),10)) for i,d in enumerate('4532015112830366'[::-1]))%10==0)
#     (9, 8, 9, 10, 8) = 44. Ties the winner on total; loses the
#     tie-break on the judge's own order, surprise 8 < 9. A real
#     validator for a real Visa test number, and the divmod digit-sum
#     is a genuine shortcut — but its output is a bare True, while
#     Benford's output IS the surprising fact.
#  4. Birthday paradox:
#     print(1-__import__('math').prod((365-i)/365 for i in range(23)))
#     (8, 9, 7, 10, 9) = 43. 23 people, over 50% share a birthday — the
#     most famous counter-intuitive number there is. But the formula is
#     the standard one; the code holds no trick of its own.
#  5. 100 prisoners, corrected:
#     print(1-sum(1/k for k in range(51,101)))
#     (8, 9, 6, 10, 10) = 43. A 31% chance all 100 prisoners go free is
#     a genuine shock — but the line alone never says what 0.31 is.
#  6. Version-string sort:
#     print(sorted(['1.10','1.9','1.2'],key=lambda v:[int(x) for x in v.split('.')]))
#     (8, 6, 9, 10, 8) = 41. A real job every codebase needs ('1.10'
#     sorts after '1.9', not before it) — but the gotcha is well known.
#  7. Matrix rotate:
#     print(list(zip(*[[1,2,3],[4,5,6],[7,8,9]][::-1])))
#     (7, 7, 8, 10, 9) = 41. zip(*m[::-1]) is the classic surprising
#     mechanism — and exactly why a judge has seen it a hundred times.
#  8. XOR single number:
#     print(__import__('functools').reduce(int.__xor__,[2,3,4,2,3]))
#     (7, 7, 8, 10, 9) = 41. Pairs cancel, the odd one out survives — a
#     real interview trick, but a known one.
#  9. 100 doors:
#     print([i*i for i in range(1,11)])
#     (7, 8, 6, 10, 10) = 41. After 100 passes only perfect squares
#     stay open — but the line alone is just squares, no puzzle.
# 10. Derangements, 1/e:
#     print(sum((-1)**k/__import__('math').factorial(k) for k in range(10)))
#     (7, 8, 6, 10, 8) = 39. The chance nobody draws their own hat is
#     1/e — a lovely fact, and a curiosity rather than a tool.
# 11. Wilson's theorem primes:
#     print([p for p in range(2,50) if (__import__('math').factorial(p-1)+1)%p==0])
#     (7, 9, 5, 10, 8) = 39. A prime test from pure number theory — and
#     useless in practice, since the factorials explode.
# 12. Look-and-say:
#     print(''.join(str(len(list(g)))+k for k,g in __import__('itertools').groupby('1211')))
#     (7, 8, 5, 10, 8) = 38. Run-length encoding as a parlour trick;
#     clever mechanism, no job beyond the sequence itself.
# 13. Fibonacci via reduce:
#     print(__import__('functools').reduce(lambda a,_:a+[a[-1]+a[-2]],range(8),[0,1]))
#     (7, 7, 6, 10, 7) = 37. Growing the list inside reduce is neat —
#     and a familiar golf pattern.
# 14. Shannon entropy:
#     print(-sum((c:='hello world'.count(ch)/11)*__import__('math').log2(c) for ch in set('hello world')))
#     (7, 7, 7, 10, 6) = 37. Real information theory, but the walrus
#     plus set plus count reads like a puzzle, not a tool.
# 15. Collatz orbit of 27:
#     print(__import__('functools').reduce(lambda a,_:a+[(a[-1]//2 if a[-1]%2==0 else 3*a[-1]+1)],range(15),[27]))
#     (7, 7, 5, 10, 6) = 35. The famous unsolved orbit, but the reduce
#     wrapper is cryptic at 108 characters.
# 16. Run-length encoding:
#     print([(k,len(list(g))) for k,g in __import__('itertools').groupby('aaabbbccdaa')])
#     (6, 6, 7, 10, 8) = 37. A real compression primitive, but groupby
#     is the obvious tool for it — no surprise in the mechanism.
# 17. Digit sum of 2**1000:
#     print(sum(map(int,str(2**1000))))
#     (6, 6, 5, 10, 10) = 37. 1366, from Euler #16 — the best-known
#     one-liner in the field, which is exactly its problem.
#
# Winner: candidate 1 (44), tie-broken over candidate 3 (44) on the
# judge's own criterion order — surprise 9 vs 8 — then by length
# (76 vs 95).

CANDIDATES = [
    # (combo, surprise, useful, runs, tight) = total
    ("print({d:round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)})",
     (9, 9, 8, 10, 8)),
    ("print([round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)])",
     (9, 9, 8, 10, 7)),
    ("print(sum(sum(divmod(int(d)*(1+i%2),10)) for i,d in enumerate('4532015112830366'[::-1]))%10==0)",
     (9, 8, 9, 10, 8)),
    ("print(1-__import__('math').prod((365-i)/365 for i in range(23)))",
     (8, 9, 7, 10, 9)),
    ("print(1-sum(1/k for k in range(51,101)))",
     (8, 9, 6, 10, 10)),
    ("print(sorted(['1.10','1.9','1.2'],key=lambda v:[int(x) for x in v.split('.')]))",
     (8, 6, 9, 10, 8)),
    ("print(list(zip(*[[1,2,3],[4,5,6],[7,8,9]][::-1])))",
     (7, 7, 8, 10, 9)),
    ("print(__import__('functools').reduce(int.__xor__,[2,3,4,2,3]))",
     (7, 7, 8, 10, 9)),
    ("print([i*i for i in range(1,11)])",
     (7, 8, 6, 10, 10)),
    ("print(sum((-1)**k/__import__('math').factorial(k) for k in range(10)))",
     (7, 8, 6, 10, 8)),
    ("print([p for p in range(2,50) if (__import__('math').factorial(p-1)+1)%p==0])",
     (7, 9, 5, 10, 8)),
    ("print(''.join(str(len(list(g)))+k for k,g in __import__('itertools').groupby('1211')))",
     (7, 8, 5, 10, 8)),
    ("print(__import__('functools').reduce(lambda a,_:a+[a[-1]+a[-2]],range(8),[0,1]))",
     (7, 7, 6, 10, 7)),
    ("print(-sum((c:='hello world'.count(ch)/11)*__import__('math').log2(c) for ch in set('hello world')))",
     (7, 7, 7, 10, 6)),
    ("print(__import__('functools').reduce(lambda a,_:a+[(a[-1]//2 if a[-1]%2==0 else 3*a[-1]+1)],range(15),[27]))",
     (7, 7, 5, 10, 6)),
    ("print([(k,len(list(g))) for k,g in __import__('itertools').groupby('aaabbbccdaa')])",
     (6, 6, 7, 10, 8)),
    ("print(sum(map(int,str(2**1000))))",
     (6, 6, 5, 10, 10)),
]

# The gate requires 1-500 characters of non-whitespace UTF-8 text, one line.


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 500, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        # Highest total, then the judge's own order (surprise first),
        # then the shorter text.
        key = (total, scores[1], -len(text))
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-500 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 500, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
