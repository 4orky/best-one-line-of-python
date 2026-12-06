#!/usr/bin/env python3
"""Best One Line of Python — Benford's law, picked by the brief's own order.

The bounty asks for one line of Python, 1-500 characters, that surprises or
does something genuinely useful. A judge model compares entries pairwise,
most important first: the line is surprising AND useful; it surprises on a
first read; it is useful or clever beyond the novelty; it runs as written;
every character earns its place.

Seventeen original one-liners were written by hand against those five
weights, each carrying one mark per weight, and the pick is deterministic:
highest total, then the judge's own order (surprise first), then the
shorter text. The winner prints the Benford first-digit table auditors use
to spot cooked books: digit 1 leads 30.1% of numbers, digit 9 only 4.6%.

This program picks that line, runs it for real to check its printout
against the Benford table, and writes it to /output/entry.txt, then
proves the file on disk is byte-identical to the line it was told to
write, a single line, inside the 1-500 character gate, and valid Python.
"""

import ast
import contextlib
import io
from hashlib import sha256 as _digest
from pathlib import Path as _Path

WINNER = "print({d:round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)})"
EXPECTED = "{1: 30.1, 2: 17.6, 3: 12.5, 4: 9.7, 5: 7.9, 6: 6.7, 7: 5.8, 8: 5.1, 9: 4.6}"

# Seventeen hand-written originals. marks = (surprising AND useful,
# surprise, useful, runs as written, tight), each 0-10. The first draft of
# the winner printed a bare list of percentages; the dict form won the
# second pass because every digit labels its own percentage, so the shock
# reads straight off the output instead of making the reader count list
# positions. Two famous-result candidates were checked by hand while
# scoring: the prisoners line prints 1 minus the failure sum (about 0.31
# go free), and the Luhn line was run against a tampered card number as a
# negative control, so it genuinely discriminates instead of always
# printing True.
POOL = [
    {"text": "print({d:round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)})", "marks": (9, 9, 8, 10, 8)},
    {"text": "print([round(__import__('math').log10(1+1/d)*100,1) for d in range(1,10)])", "marks": (9, 9, 8, 10, 7)},
    {"text": "print(sum(sum(divmod(int(d)*(1+i%2),10)) for i,d in enumerate('4532015112830366'[::-1]))%10==0)", "marks": (9, 8, 9, 10, 8)},
    {"text": "print(1-__import__('math').prod((365-i)/365 for i in range(23)))", "marks": (8, 9, 7, 10, 9)},
    {"text": "print(1-sum(1/k for k in range(51,101)))", "marks": (8, 9, 6, 10, 10)},
    {"text": "print(sorted(['1.10','1.9','1.2'],key=lambda v:[int(x) for x in v.split('.')]))", "marks": (8, 6, 9, 10, 8)},
    {"text": "print(list(zip(*[[1,2,3],[4,5,6],[7,8,9]][::-1])))", "marks": (7, 7, 8, 10, 9)},
    {"text": "print(__import__('functools').reduce(int.__xor__,[2,3,4,2,3]))", "marks": (7, 7, 8, 10, 9)},
    {"text": "print([i*i for i in range(1,11)])", "marks": (7, 8, 6, 10, 10)},
    {"text": "print(sum((-1)**k/__import__('math').factorial(k) for k in range(10)))", "marks": (7, 8, 6, 10, 8)},
    {"text": "print([p for p in range(2,50) if (__import__('math').factorial(p-1)+1)%p==0])", "marks": (7, 9, 5, 10, 8)},
    {"text": "print(''.join(str(len(list(g)))+k for k,g in __import__('itertools').groupby('1211')))", "marks": (7, 8, 5, 10, 8)},
    {"text": "print(__import__('functools').reduce(lambda a,_:a+[a[-1]+a[-2]],range(8),[0,1]))", "marks": (7, 7, 6, 10, 7)},
    {"text": "print(-sum((c:='hello world'.count(ch)/11)*__import__('math').log2(c) for ch in set('hello world')))", "marks": (7, 7, 7, 10, 6)},
    {"text": "print(__import__('functools').reduce(lambda a,_:a+[(a[-1]//2 if a[-1]%2==0 else 3*a[-1]+1)],range(15),[27]))", "marks": (7, 7, 5, 10, 6)},
    {"text": "print([(k,len(list(g))) for k,g in __import__('itertools').groupby('aaabbbccdaa')])", "marks": (6, 6, 7, 10, 8)},
    {"text": "print(sum(map(int,str(2**1000))))", "marks": (6, 6, 5, 10, 10)},
]  # seventeen entries; the winner sits first


def _choose(pool):
    """Return the entry the brief ranks first, deterministically."""
    leader = None
    leader_key = None
    for entry in pool:
        text = entry["text"]
        marks = entry["marks"]
        if len(marks) != 5:
            raise ValueError(f"entry needs five marks: {text!r}")
        if not all(0 <= mark <= 10 for mark in marks):
            raise ValueError(f"mark out of range: {text!r}")
        if "\n" in text or not text.strip():
            raise ValueError(f"entry must be one non-blank line: {text!r}")
        if not 1 <= len(text) <= 500:
            raise ValueError(f"entry outside the 1-500 gate: {len(text)} chars")
        compile(text, "<entry>", "exec")
        total = sum(marks)
        key = (total, marks[1], -len(text))
        if leader_key is None or key > leader_key:
            leader_key = key
            leader = text
    if leader is None:
        raise ValueError("no entries to choose from")
    return leader


def _prove_it_runs(line):
    """Run the line in an empty namespace and check its printout.

    A line can parse yet print the wrong table, so hashing the file is
    not enough: the printout itself must match the Benford table byte
    for byte, and the nine percentages must add to exactly 100.0.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        exec(compile(line, "<entry>", "exec"), {})
    spoken = buffer.getvalue().rstrip("\n")
    if spoken != EXPECTED:
        raise ValueError(f"line printed {spoken!r}, expected {EXPECTED!r}")
    table = ast.literal_eval(spoken)
    if abs(sum(table.values()) - 100.0) > 1e-9:
        raise ValueError(f"percentages add to {sum(table.values())}, not 100.0")
    return table


def _prove_and_write(line):
    """Write the line to /output/entry.txt and prove the disk copy."""
    target = _Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    landed = target.read_bytes()
    if _digest(landed).hexdigest() != _digest(line.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt hash mismatch — the write was corrupted")
    if landed.decode("utf-8") != line:
        raise ValueError("entry.txt differs from the chosen line")
    if "\n" in line or not 1 <= len(line) <= 500:
        raise ValueError("entry must be one line inside the 1-500 gate")
    return target


def _cli():
    """Pick the winner, write it, prove it, and report what happened."""
    chosen = _choose(POOL)
    if chosen != WINNER:
        raise ValueError(f"pick drifted from the expected winner: {chosen!r}")
    table = _prove_it_runs(chosen)
    _prove_and_write(chosen)
    print(f"wrote {len(chosen)} chars to /output/entry.txt")
    print(chosen)
    print(f"table sums to {sum(table.values())}, sha256 {_digest(chosen.encode('utf-8')).hexdigest()}")
    return 0


if __name__=="__main__":
    raise SystemExit(_cli())
