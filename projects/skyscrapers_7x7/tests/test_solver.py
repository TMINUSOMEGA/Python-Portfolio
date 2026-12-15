import unittest

from projects.skyscrapers_7x7.solve_puzzle import solve_puzzle


def visible_count(values):
    tallest = 0
    visible = 0
    for value in values:
        if value > tallest:
            tallest = value
            visible += 1
    return visible


def clues_for(grid):
    n = len(grid)
    columns = [[grid[r][c] for r in range(n)] for c in range(n)]
    top = [visible_count(col) for col in columns]
    right = [visible_count(reversed(row)) for row in grid]
    bottom = [visible_count(reversed(columns[c])) for c in reversed(range(n))]
    left = [visible_count(grid[r]) for r in reversed(range(n))]
    return top + right + bottom + left


class SolverTests(unittest.TestCase):
    def test_solver_returns_grid_satisfying_all_edge_clues(self):
        n = 7
        expected = [[(r + c) % n + 1 for c in range(n)] for r in range(n)]
        clues = clues_for(expected)

        result = solve_puzzle(clues)

        self.assertIsNotNone(result)
        self.assertEqual(len(result), n)
        expected_values = set(range(1, n + 1))
        for row in result:
            self.assertEqual(set(row), expected_values)
        for c in range(n):
            self.assertEqual({result[r][c] for r in range(n)}, expected_values)
        self.assertEqual(clues_for(result), clues)


if __name__ == "__main__":
    unittest.main()
