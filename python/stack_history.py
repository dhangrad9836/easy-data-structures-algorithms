"""MiniEdit: a small text editor with undo, built on a stack.

Run the app:

    python3 stack_history.py

The editor keeps one string for the text and one stack of older strings.
Before each change it saves the current text on the stack. Undo takes the
newest saved text back. A stack is a last-in, first-out (LIFO) collection,
so the newest snapshot comes back first.

Only the standard library is used.
"""

from __future__ import annotations

MAX_UNDO = 10


class UndoStack:
    """A last-in, first-out collection of saved text snapshots."""

    def __init__(self, limit: int = MAX_UNDO) -> None:
        """Make an empty stack that holds at most ``limit`` snapshots."""
        self._items: list[str] = []
        self.limit = max(1, limit)

    def push(self, snapshot: str) -> None:
        """Put a snapshot on top of the stack, then drop the oldest one."""
        self._items.append(snapshot)
        while len(self._items) > self.limit:
            self._items.pop(0)

    def pop(self) -> str:
        """Remove the top snapshot and return it. Raise if the stack is empty."""
        if not self._items:
            raise IndexError("the undo stack is empty")
        return self._items.pop()

    def peek(self) -> str | None:
        """Read the top snapshot without removing it, or None if empty."""
        return self._items[-1] if self._items else None

    def __len__(self) -> int:
        """Let len(stack) return the number of saved snapshots."""
        return len(self._items)

    def snapshots(self) -> list[str]:
        """Return a copy of the snapshots, oldest first."""
        return list(self._items)


class MiniEdit:
    """A text buffer with an undo history."""

    def __init__(self, limit: int = MAX_UNDO) -> None:
        self.text = ""
        self.history = UndoStack(limit)

    def add_line(self, line: str) -> None:
        """Add one line of text to the end of the document."""
        line = line.strip()
        if not line:
            raise ValueError("a line cannot be empty")

        self.history.push(self.text)  # save the old text before the change
        self.text = f"{self.text}\n{line}" if self.text else line

    def clear(self) -> None:
        """Delete all text. The old text stays on the stack."""
        if not self.text:
            return
        self.history.push(self.text)
        self.text = ""

    def undo(self) -> str:
        """Restore the newest saved text and return it."""
        self.text = self.history.pop()
        return self.text

    def line_count(self) -> int:
        """Count the lines in the current text."""
        return len(self.text.splitlines()) if self.text else 0

    def describe_history(self) -> str:
        """Describe the stack as a short line of text, oldest first."""
        if len(self.history) == 0:
            return "empty"
        labels = []
        for index, snapshot in enumerate(self.history.snapshots(), start=1):
            count = len(snapshot.splitlines()) if snapshot else 0
            labels.append(f"{index}:{count}L")
        return " | ".join(labels)

    def show(self, action: str) -> None:
        """Print one line of state after an action."""
        used = f"{len(self.history)}/{self.history.limit}"
        print(f"\n{action}")
        print(f"  text  : {self.text!r}")
        print(f"  stack : {self.describe_history()}  ({used})")


def main() -> None:
    print("MiniEdit - undo with a stack")
    print("=" * 32)

    editor = MiniEdit(limit=4)
    editor.show("Start")

    editor.add_line("print('hello')")
    editor.show("Type: print('hello')")

    editor.add_line("for i in range(3):")
    editor.show("Type: for i in range(3):")

    editor.add_line("    print(i)")
    editor.show("Type:     print(i)")

    editor.undo()
    editor.show("Undo: the third line goes away")

    editor.undo()
    editor.show("Undo again: only the first line is left")

    editor.clear()
    editor.show("Clear the document")

    editor.undo()
    editor.show("Undo the clear")

    print("\nNow fill the stack past its limit of 4 snapshots.")
    for word in ("one", "two", "three", "four", "five"):
        editor.add_line(word)
    editor.show("Type five lines")

    print("\nNow empty the stack one undo at a time.")
    for step in range(4):
        editor.undo()
        print(f"  undo {step + 1} -> {editor.line_count()} line(s) of text")

    try:
        editor.undo()
    except IndexError as error:
        print(f"  undo 5 -> IndexError: {error}")

    print("\nDone. The stack never held more than 4 saved texts.")


if __name__ == "__main__":
    main()
