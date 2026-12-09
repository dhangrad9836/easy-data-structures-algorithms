"""Two small apps in one file.

1. Guess my number: a solver plays the guessing game and wins by halving the range.
2. Binary search: find a value in a sorted list by halving the range, and count steps.

Run it with:

    python3 binary_search.py

Everything here uses the standard library only.
"""

from typing import List, Tuple

LOWEST = 1
HIGHEST = 100
SECRET = 73

# A range of 100 numbers needs 7 guesses at most, because 2 ** 7 = 128.
MAX_GUESSES = 7


def solver_plays(secret: int = SECRET, low: int = LOWEST, high: int = HIGHEST) -> int:
    """Play guess my number by halving the range.

    The solver keeps two numbers: the smallest value the secret can have (low)
    and the largest (high). It guesses the middle value and drops the half that
    cannot hold the secret. It returns the number of guesses.
    """
    if not low <= secret <= high:
        raise ValueError(f"{secret} is outside the range {low}..{high}")

    guesses = 0
    while low <= high:
        guesses += 1
        guess = (low + high) // 2
        if guess == secret:
            print(f"  guess {guesses}: {guess:3d}  correct")
            return guesses
        if guess < secret:
            print(f"  guess {guesses}: {guess:3d}  too low, now {guess + 1}..{high}")
            low = guess + 1
        else:
            print(f"  guess {guesses}: {guess:3d}  too high, now {low}..{guess - 1}")
            high = guess - 1

    raise ValueError("the loop ended without a match")  # must not happen


def binary_search(items: List[int], target: int) -> Tuple[int, int]:
    """Search a sorted list and return (index, steps).

    The index is -1 when the target is not in the list. `steps` counts how many
    values the function looked at, so you can compare it with a linear search.
    """
    low = 0
    high = len(items) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        value = items[mid]

        if value == target:
            return mid, steps
        if value < target:
            low = mid + 1          # the target is to the right
        else:
            high = mid - 1         # the target is to the left

    return -1, steps


def linear_search(items: List[int], target: int) -> Tuple[int, int]:
    """Look at every value from left to right. Return (index, steps)."""
    for index, value in enumerate(items):
        if value == target:
            return index, index + 1
    return -1, len(items)


def worst_case_steps(size: int) -> int:
    """Return the most steps binary search needs for a list of `size` values.

    Each step halves the list, so the count is about log2(size). A list of 1000
    values needs 10 steps, because 2 ** 10 = 1024.
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    steps = 0
    while 2 ** steps < size:
        steps += 1
    return max(steps, 1)


def show_search(items: List[int], target: int) -> None:
    """Search for one target with both algorithms and print the result."""
    index, steps = binary_search(items, target)
    found = f"index {index}" if index != -1 else "not found"
    print(f"binary search for {target:3d}: {found:10s} after {steps} step(s)")

    index, steps = linear_search(items, target)
    found = f"index {index}" if index != -1 else "not found"
    print(f"linear search for {target:3d}: {found:10s} after {steps} step(s)")


def main() -> None:
    print("=== Guess my number ===")
    print(f"The secret is {SECRET}. The range is {LOWEST} to {HIGHEST}.")
    guesses = solver_plays(SECRET)
    print(f"Solved in {guesses} guesses. Worst case: {MAX_GUESSES}.")
    print()

    print("=== Binary search in a sorted list ===")
    numbers = list(range(10, 101, 10))          # 10, 20, 30, ... 100
    print(f"The list has {len(numbers)} values: {numbers}")
    show_search(numbers, 70)
    show_search(numbers, 75)                    # 75 is not in the list
    print()

    print("=== How the work grows ===")
    header = f"{'list size':>10}  {'binary steps':>12}"
    print(header + f"  {'linear steps':>12}  {'faster by':>10}")
    for size in (10, 100, 1000, 1_000_000):
        steps = worst_case_steps(size)
        print(f"{size:>10}  {steps:>12}  {size:>12}  {size // steps:>9}x")

    print()
    print("Binary search wins because it throws away half of the list every step.")


if __name__ == "__main__":
    main()
