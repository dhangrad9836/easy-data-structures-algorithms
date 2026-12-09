"""Word counter: count the words in a text with a hash map (a Python dict).

Project 4 of Python Project Lab. Standard library only, Python 3.8 or newer.

Run the built-in sample:

    python3 word_counter.py

Count a file of your own:

    python3 word_counter.py notes.txt
"""

from __future__ import annotations

import string
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Tuple

SAMPLE = (
    "A hash map stores pairs of keys and values. You give it a key, and it "
    "returns the value for that key in about one step. The word counter uses "
    "a hash map to count how often each word appears in a text. Each word is "
    "a key. The number of times the word appears is the value. When the text "
    "is long, a hash map keeps the count fast: one lookup per word, not one "
    "scan of the whole table per word. A list of pairs would work, but each "
    "lookup would walk the list from the start. The hash map jumps straight "
    "to the pair it needs."
)

LIMIT = 5


def clean_words(text: str) -> List[str]:
    """Lower case the text, turn punctuation into spaces, then split."""
    lowered = text.lower()
    table = str.maketrans({char: " " for char in string.punctuation})
    cleaned = lowered.translate(table)
    return cleaned.split()


def count_words(words: List[str]) -> Dict[str, int]:
    """Count each word. This dict is the hash map of the project."""
    counts: Dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts: Dict[str, int], limit: int = LIMIT) -> List[Tuple[str, int]]:
    """Return the most common words. Ties are sorted by the word itself."""
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:limit]


def single_words(counts: Dict[str, int]) -> List[str]:
    """Return the words that appear exactly once, in alphabetical order."""
    return sorted(word for word, count in counts.items() if count == 1)


def longest_word(words: List[str]) -> str:
    """Return the longest word. On a tie, the first one found wins."""
    return max(words, key=len, default="")


def agrees_with_counter(words: List[str], counts: Dict[str, int]) -> bool:
    """Check our own count against collections.Counter, as a test."""
    return Counter(words) == counts


def share(count: int, total: int) -> str:
    """Return the share of the text as a small percentage string."""
    if total == 0:
        return "0.0%"
    return f"{100 * count / total:.1f}%"


def report(text: str, limit: int = LIMIT) -> List[str]:
    """Build the lines of the report for one text."""
    words = clean_words(text)
    counts = count_words(words)

    lines = [
        "Words in the text:   " + str(len(words)),
        "Unique words:        " + str(len(counts)),
        "Words used once:     " + str(len(single_words(counts))),
        "Longest word:        " + longest_word(words),
        "",
        "Top " + str(limit) + " words:",
    ]
    for rank, (word, count) in enumerate(top_words(counts, limit), start=1):
        row = f"  {rank}. {word:<10} {count:>3}  ({share(count, len(words))})"
        lines.append(row)

    once = single_words(counts)
    if once:
        shown = ", ".join(once[:8])
        more = len(once) - 8
        lines.append("")
        lines.append("Used once: " + shown + (f" (+{more} more)" if more > 0 else ""))

    lines.append("")
    lines.append("Counter agrees: " + str(agrees_with_counter(words, counts)))
    return lines


def main(argv: List[str]) -> int:
    """Read the text, print the report, and return an exit code."""
    if len(argv) > 1:
        path = Path(argv[1])
        if not path.is_file():
            print(f"File not found: {path}")
            return 1
        text = path.read_text(encoding="utf-8")
        print(f"File: {path}")
    else:
        text = SAMPLE
        print("Sample text:")

    print(text.strip())
    print("-" * 58)
    for line in report(text):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
