"""Leaderboard: sort game scores two ways.

The app keeps a table of players. Each record is a tuple:
    (name, score, level)

Two hand-written algorithms sort the table, highest score first, and name
A to Z when two scores are equal:

    insertion_sort()  simple, O(n^2), good for short lists
    merge_sort()      divide and conquer, O(n log n)

Both count their comparisons. The app also times them against Python's
built-in sorted() on a bigger list, so you can see the difference.

Standard library only. Run it with:  python3 leaderboard.py
"""

from __future__ import annotations

import random
import time
from typing import List, Sequence, Tuple

Record = Tuple[str, int, int]


# --------------------------------------------------------------------------
# The ordering rule
# --------------------------------------------------------------------------

def comes_before(first: Record, second: Record) -> bool:
    """Return True when ``first`` must stand above ``second``.

    A higher score wins. On a tie, the name that comes first in the
    alphabet wins.
    """
    if first[1] != second[1]:
        return first[1] > second[1]
    return first[0] < second[0]


class Tally:
    """A small counter. One object, one number, one method."""

    def __init__(self) -> None:
        self.count = 0

    def add(self, step: int = 1) -> None:
        self.count += step


# --------------------------------------------------------------------------
# Insertion sort
# --------------------------------------------------------------------------

def insertion_sort(records: Sequence[Record]) -> Tuple[List[Record], int]:
    """Sort records with insertion sort. Return (sorted list, comparisons).

    Insertion sort walks the list once. For every record it shifts the
    records above it down by one place until the record fits in its slot.
    """
    items = list(records)
    tally = Tally()

    for index in range(1, len(items)):
        current = items[index]
        position = index - 1

        while position >= 0:
            tally.add()
            if comes_before(current, items[position]):
                items[position + 1] = items[position]
                position -= 1
            else:
                break

        items[position + 1] = current

    return items, tally.count


# --------------------------------------------------------------------------
# Merge sort
# --------------------------------------------------------------------------

def merge_sort(records: Sequence[Record]) -> Tuple[List[Record], int]:
    """Sort records with merge sort. Return (sorted list, comparisons)."""
    tally = Tally()
    items = _sort_half(list(records), tally)
    return items, tally.count


def _sort_half(items: List[Record], tally: Tally) -> List[Record]:
    """Sort one half of the list, then return it.

    A list with zero or one record is already sorted. That is the stop
    rule that ends the recursion.
    """
    if len(items) <= 1:
        return items

    middle = len(items) // 2
    left = _sort_half(items[:middle], tally)
    right = _sort_half(items[middle:], tally)
    return _merge(left, right, tally)


def _merge(left: List[Record], right: List[Record], tally: Tally) -> List[Record]:
    """Join two sorted halves into one sorted list."""
    merged: List[Record] = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        tally.add()
        if comes_before(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# --------------------------------------------------------------------------
# Small app functions
# --------------------------------------------------------------------------

def top_three(sorted_records: Sequence[Record]) -> List[Record]:
    """Return the first three records. The list must be sorted already."""
    return list(sorted_records[:3])


def format_table(records: Sequence[Record], limit: int = 0) -> str:
    """Return the records as a text table with rank numbers."""
    rows = records[:limit] if limit else records
    lines = [f"{'RANK':>4}  {'PLAYER':<8}{'SCORE':>7}{'LEVEL':>7}"]
    for rank, (name, score, level) in enumerate(rows, start=1):
        lines.append(f"{rank:>4}  {name:<8}{score:>7}{level:>7}")
    return "\n".join(lines)


def build_big_list(size: int = 2000) -> List[Record]:
    """Make a list of random records for the timing check."""
    rng = random.Random(7)
    names = ["ada", "arlo", "ines", "mira", "neel", "ravi", "tom", "zoe"]
    return [
        (f"{rng.choice(names)}{index % 97}", rng.randint(100, 3000), rng.randint(1, 20))
        for index in range(size)
    ]


def best_time(function, records: Sequence[Record]) -> float:
    """Run a sort three times and return the fastest time in milliseconds."""
    fastest = float("inf")
    for _ in range(3):
        start = time.perf_counter()
        function(records)
        fastest = min(fastest, time.perf_counter() - start)
    return fastest * 1000


def timing_check(records: Sequence[Record]) -> None:
    """Time insertion sort, merge sort and sorted() on the same records."""
    print(f"\nTiming check on {len(records)} records (fastest of 3 runs)")
    insert_ms = best_time(lambda rows: insertion_sort(rows), records)
    merge_ms = best_time(lambda rows: merge_sort(rows), records)
    builtin_ms = best_time(lambda rows: sorted(rows, key=tally_key), records)

    print(f"  insertion sort   {insert_ms:8.2f} ms")
    print(f"  merge sort       {merge_ms:8.2f} ms")
    print(f"  built-in sorted  {builtin_ms:8.2f} ms")
    print(f"  merge sort is {insert_ms / merge_ms:5.1f} times faster here")


def tally_key(record: Record) -> Tuple[int, str]:
    """Key function for sorted(). It mirrors comes_before()."""
    return (-record[1], record[0])


# --------------------------------------------------------------------------
# The app
# --------------------------------------------------------------------------

def main() -> None:
    players: List[Record] = [
        ("mira", 1840, 12),
        ("arlo", 2210, 15),
        ("zoe", 1975, 13),
        ("neel", 2210, 14),
        ("ines", 1420, 9),
        ("tom", 1755, 11),
        ("ada", 2600, 18),
        ("ravi", 1420, 8),
    ]

    print("Starting table (unsorted)")
    print(format_table(players))

    by_insertion, insert_checks = insertion_sort(players)
    by_merge, merge_checks = merge_sort(players)

    print("\nAfter insertion sort")
    print(format_table(by_insertion))
    print(f"\ncomparisons: insertion {insert_checks}, merge {merge_checks}")

    print("\nTop three")
    print(format_table(top_three(by_merge)))

    both_agree = by_insertion == by_merge
    print(f"\nBoth algorithms agree: {both_agree}")

    timing_check(build_big_list(2000))


if __name__ == "__main__":
    main()
