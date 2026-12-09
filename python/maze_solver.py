"""Solve a maze with breadth-first search.

Breadth-first search (BFS) visits every cell one step from the start, then
every cell two steps away, and so on. The first time it reaches the goal,
the route it took is a shortest route.

Run:  python3 maze_solver.py
"""

from __future__ import annotations

from collections import deque

Cell = tuple[int, int]

MAZE = [
    "S..#.....",
    "##...###.",
    "...#...#.",
    ".#####.#.",
    ".....#...",
    "####.####",
    "...#.....",
    ".#.#####.",
    ".#......E",
]

BLOCKED = [
    "S#.",
    "##.",
    "..E",
]


def find_symbol(maze: list[str], symbol: str) -> Cell:
    """Return the (row, column) of one symbol. Raise if it is missing."""
    for row, line in enumerate(maze):
        column = line.find(symbol)
        if column != -1:
            return (row, column)
    raise ValueError(f"the maze has no {symbol!r}")


def neighbours(maze: list[str], cell: Cell) -> list[Cell]:
    """Return the open cells up, down, left and right of this cell."""
    row, column = cell
    result: list[Cell] = []
    for d_row, d_column in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + d_row, column + d_column
        if 0 <= r < len(maze) and 0 <= c < len(maze[0]) and maze[r][c] != "#":
            result.append((r, c))
    return result


def rebuild(came_from: dict[Cell, Cell | None], goal: Cell) -> list[Cell]:
    """Walk the parent links back from the goal and flip the result."""
    path: list[Cell] = []
    cell: Cell | None = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return path


def solve(maze: list[str]) -> tuple[list[Cell] | None, list[Cell]]:
    """Return the shortest path and the cells visited in search order."""
    start = find_symbol(maze, "S")
    goal = find_symbol(maze, "E")

    queue: deque[Cell] = deque([start])
    came_from: dict[Cell, Cell | None] = {start: None}
    order: list[Cell] = []

    while queue:
        cell = queue.popleft()
        order.append(cell)
        if cell == goal:
            return rebuild(came_from, goal), order
        for nxt in neighbours(maze, cell):
            if nxt not in came_from:
                came_from[nxt] = cell
                queue.append(nxt)
    return None, order


def draw(maze: list[str], path: list[Cell] = (), seen: list[Cell] = ()) -> str:
    """Draw the maze. Mark the visited cells 'o' and the path '*'."""
    on_path = set(path)
    visited = set(seen)
    lines: list[str] = []
    for row, line in enumerate(maze):
        marks = []
        for column, char in enumerate(line):
            if char in "SE":
                marks.append(char)
            elif (row, column) in on_path:
                marks.append("*")
            elif (row, column) in visited:
                marks.append("o")
            else:
                marks.append(char)
        lines.append("".join(marks))
    return "\n".join(lines)


def main() -> None:
    print("Maze solver with breadth-first search")
    print("=" * 44)
    print(f"Grid: {len(MAZE)} rows x {len(MAZE[0])} columns")
    print(f"Start: {find_symbol(MAZE, 'S')}    Goal: {find_symbol(MAZE, 'E')}")

    print()
    print("The maze")
    print(draw(MAZE))

    path, order = solve(MAZE)
    print()
    print(f"Cells visited: {len(order)} of {sum(row.count('.') for row in MAZE) + 2}")
    if path is None:
        print("No route from start to goal.")
        return

    steps = len(path) - 1
    print(f"Cells on the path: {len(path)}    moves: {steps}")
    print()
    print("The search wave (o = reached)")
    print(draw(MAZE, seen=order))
    print()
    print("The shortest path (*)")
    print(draw(MAZE, path=path))
    print()
    print("First five moves, as (row, column):")
    for cell in path[:5]:
        print(f"  {cell}")
    print(f"  ... last cell {path[-1]}")

    blocked_path, blocked_order = solve(BLOCKED)
    print()
    print("A maze with no route")
    print(draw(BLOCKED))
    print(f"Cells visited before giving up: {len(blocked_order)}")
    print(f"Result: {blocked_path}")


if __name__ == "__main__":
    main()
