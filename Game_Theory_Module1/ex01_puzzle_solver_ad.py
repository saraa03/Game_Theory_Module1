
import random
import sys
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def print_board(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])


def is_solvable(state):
    numbers = [x for x in state if x != 0]
    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = []

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in directions:
        nr = row + dr
        nc = col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_pos = nr * 3 + nc
            new_state = list(state)

            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            moves.append(tuple(new_state))

    return moves


def solve_bfs(start):
    queue = deque([start])

    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == GOAL:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return None


def main():
    if len(sys.argv) == 10:
        try:
            initial = tuple(map(int, sys.argv[1:10]))
        except ValueError:
            print("Invalid input!")
            return
    elif len(sys.argv) == 1:
        initial = list(range(9))
        random.shuffle(initial)
        initial = tuple(initial)
    else:
        print("Usage: python3 puzzle_solver_ad.py [9 numbers]")
        return

    if sorted(initial) != list(range(9)):
        print("Invalid puzzle!")
        return

    print("Initial state of the puzzle:")
    print_board(initial)

    print("\nSolving the puzzle...")

    if not is_solvable(initial):
        print("\nPuzzle is unsolvable!")
        return

    solution = solve_bfs(initial)

    if solution is None:
        print("Puzzle is unsolvable!")
        return

    moves = len(solution) - 1

    print(f"Shortest path found: {moves} moves")

    for step, state in enumerate(solution[1:], 1):
        print(f"\nStep {step}:")
        print_board(state)


if __name__ == "__main__":
    main()
