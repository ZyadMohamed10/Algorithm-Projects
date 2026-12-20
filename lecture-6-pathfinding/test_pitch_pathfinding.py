import unittest
from pitch_pathfinding_lab import search, manhattan, load_shots, run_shot, GOAL


def valid_path(path, blocked):
    for i in range(len(path) - 1):
        if manhattan(path[i], path[i + 1]) != 1:
            return False
    for cell in path:
        if cell in blocked:
            return False
    return True


class TestPathfinding(unittest.TestCase):
    def test_open_grid_straight_line(self):
        path, closed = search((10, 10), (15, 10), set(), "astar")
        self.assertEqual(len(path) - 1, 5)

    def test_start_equals_goal(self):
        path, closed = search((3, 3), (3, 3), set(), "astar")
        self.assertEqual(path, [(3, 3)])

    def test_wall_forces_detour(self):
        wall = {(5, y) for y in range(0, 8)}
        ucs, _ = search((2, 4), (8, 4), wall, "ucs")
        astar, _ = search((2, 4), (8, 4), wall, "astar")
        self.assertEqual(len(ucs), len(astar))
        self.assertGreater(len(astar) - 1, manhattan((2, 4), (8, 4)))
        self.assertTrue(valid_path(astar, wall))

    def test_greedy_returns_valid_path(self):
        wall = {(5, y) for y in range(0, 8)}
        path, _ = search((2, 4), (8, 4), wall, "greedy")
        self.assertTrue(valid_path(path, wall))

    def test_unreachable_goal(self):
        goal = (20, 20)
        ring = {(19, 20), (21, 20), (20, 19), (20, 21)}
        path, closed = search((0, 0), goal, ring, "astar")
        self.assertIsNone(path)

    def test_astar_expands_less_than_ucs(self):
        _, ucs = search((10, 10), (30, 10), set(), "ucs")
        _, astar = search((10, 10), (30, 10), set(), "astar")
        self.assertLess(len(astar), len(ucs))

    def test_real_shots(self):
        shots = load_shots()
        self.assertEqual(len(shots), 161)
        for shot in shots[:30]:
            start, blocked, results = run_shot(shot)
            if results["astar"][0] is not None:
                self.assertEqual(len(results["astar"][0]), len(results["ucs"][0]))
                self.assertTrue(valid_path(results["astar"][0], blocked))


if __name__ == "__main__":
    unittest.main()
