"""Autocomplete from a trie.

A trie is a tree of letters. Each node holds one letter and a map of the
letters that can follow it. Words with the same start share the same nodes,
so a prefix lookup walks only the letters of the prefix, not every word.

Run:  python3 autocomplete.py
"""

from __future__ import annotations

WORDS = [
    "algo", "algorithm", "algorithms", "alignment", "array", "arrays",
    "binary", "branch", "data", "database", "dataframe", "dataset",
    "debug", "debugger", "dict", "dictionary", "graph", "graphs",
    "heap", "list", "lists", "loop", "loops", "python", "pythonic",
    "queue", "queues", "recursion", "recursive", "search", "sort",
    "sorting", "stack", "stacks", "string", "strings", "tree", "trees",
    "trie", "tries", "tuple",
]


class TrieNode:
    """One letter in the trie."""

    __slots__ = ("children", "is_word")

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.is_word = False


class Trie:
    """A prefix tree that stores words and answers prefix queries."""

    def __init__(self, words: list[str] | None = None) -> None:
        self.root = TrieNode()
        self.size = 0
        for word in words or ():
            self.insert(word)

    def insert(self, word: str) -> bool:
        """Add one word. Return True when the word is new."""
        word = word.strip().lower()
        if not word:
            return False
        node = self.root
        for letter in word:
            if letter not in node.children:
                node.children[letter] = TrieNode()
            node = node.children[letter]
        if node.is_word:
            return False
        node.is_word = True
        self.size += 1
        return True

    def _walk(self, prefix: str) -> TrieNode | None:
        """Follow the letters of the prefix. Return the last node or None."""
        node = self.root
        for letter in prefix:
            node = node.children.get(letter)
            if node is None:
                return None
        return node

    def contains(self, word: str) -> bool:
        """True when the exact word is stored."""
        node = self._walk(word.strip().lower())
        return node is not None and node.is_word

    def _collect(self, node: TrieNode, prefix: str,
                 found: list[str], limit: int) -> None:
        """Depth-first walk below one node, in alphabetical order."""
        if len(found) >= limit:
            return
        if node.is_word:
            found.append(prefix)
        for letter in sorted(node.children):
            self._collect(node.children[letter], prefix + letter, found, limit)

    def suggest(self, prefix: str, limit: int = 5) -> list[str]:
        """Return up to limit words that start with prefix."""
        prefix = prefix.strip().lower()
        node = self._walk(prefix)
        if node is None:
            return []
        found: list[str] = []
        self._collect(node, prefix, found, limit)
        return found

    def count_with_prefix(self, prefix: str) -> int:
        """How many stored words start with this prefix."""
        node = self._walk(prefix.strip().lower())
        if node is None:
            return 0
        total = 0
        stack = [node]
        while stack:
            current = stack.pop()
            if current.is_word:
                total += 1
            stack.extend(current.children.values())
        return total


def scan_list(words: list[str], prefix: str, limit: int = 5) -> tuple[list[str], int]:
    """The slow way: check words from the start of a list.

    Return the matches and how many words were checked.
    """
    prefix = prefix.strip().lower()
    hits: list[str] = []
    checked = 0
    for word in words:
        checked += 1
        if word.startswith(prefix):
            hits.append(word)
            if len(hits) >= limit:
                break
    return hits, checked


def show_walk(trie: Trie, prefix: str) -> None:
    """Print the nodes visited while walking one prefix."""
    node = trie.root
    print(f'  root has {len(node.children)} letter(s): {sorted(node.children)}')
    for step, letter in enumerate(prefix, start=1):
        node = node.children.get(letter)
        if node is None:
            print(f"  step {step}: letter {letter!r} is not in the tree")
            return
        following = sorted(node.children)
        print(f"  step {step}: letter {letter!r} -> next letters {following}")


def main() -> None:
    trie = Trie(WORDS)

    print("Autocomplete from a trie")
    print("=" * 52)
    print(f"Words loaded: {len(WORDS)}    trie size: {trie.size}")
    print()

    print("Suggestions (limit 5)")
    for prefix in ("py", "data", "str", "al", "zz"):
        hits = trie.suggest(prefix, limit=5)
        answer = ", ".join(hits) if hits else "no match"
        print(f"  {prefix:<8} -> {answer}")

    print()
    print("Words with a prefix")
    for prefix in ("a", "data", "st", "zz"):
        print(f"  {prefix:<8} {trie.count_with_prefix(prefix):>2}")

    print()
    print('Walk for the prefix "data"')
    show_walk(trie, "data")

    print()
    print("List scan versus trie walk")
    print(f'  {"prefix":<10}{"list checks":>12}{"trie letters":>14}{"same answer":>13}')
    for prefix in ("s", "data", "py", "zz"):
        hits, checked = scan_list(WORDS, prefix, limit=5)
        same = hits == trie.suggest(prefix, limit=5)
        print(f"  {prefix:<10}{checked:>12}{len(prefix):>14}{str(same):>13}")

    print()
    print("A list must check every word when few matches exist:")
    print(f'  "py" checks {scan_list(WORDS, "py")[1]} words, trie walks 2 letters')
    print()
    print(f'Stored "python" twice: {trie.insert("python")} (False means already there)')
    print(f'Unknown word "java": {trie.contains("java")}')
    print(f"Trie size after the repeat: {trie.size}")


if __name__ == "__main__":
    main()
