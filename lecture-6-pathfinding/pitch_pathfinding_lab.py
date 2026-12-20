import csv
import heapq
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

CELL = 2
COLS = 60
ROWS = 40
GOAL = (59, 20)


def load_shots():
    shots = []
    with open("shots.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            defenders = []
            if row["defenders"]:
                for part in row["defenders"].split(";"):
                    x, y = part.split(":")
                    defenders.append((float(x), float(y)))
            shots.append({
                "match": row["match_id"],
                "team": row["team"],
                "shooter": row["shooter"],
                "minute": int(row["minute"]),
                "x": float(row["x"]),
                "y": float(row["y"]),
                "outcome": row["outcome"],
                "defenders": defenders,
            })
    return shots


def to_cell(x, y):
    return min(int(x // CELL), COLS - 1), min(int(y // CELL), ROWS - 1)


def blocked_cells(defenders):
    blocked = set()
    for x, y in defenders:
        cx, cy = to_cell(x, y)
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            blocked.add((cx + dx, cy + dy))
    return blocked


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def search(start, goal, blocked, mode):
    g = {start: 0}
    parent = {start: None}
    closed = set()
    counter = 0
    frontier = [(0, counter, start)]
    while frontier:
        priority, _, cell = heapq.heappop(frontier)
        if cell in closed:
            continue
        closed.add(cell)
        if cell == goal:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parent[cell]
            return path[::-1], closed
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = (cell[0] + dx, cell[1] + dy)
            if nb[0] < 0 or nb[0] >= COLS or nb[1] < 0 or nb[1] >= ROWS:
                continue
            if nb in blocked or nb in closed:
                continue
            new_g = g[cell] + 1
            if nb not in g or (mode != "greedy" and new_g < g[nb]):
                g[nb] = new_g
                parent[nb] = cell
                if mode == "ucs":
                    p = new_g
                elif mode == "greedy":
                    p = manhattan(nb, goal)
                else:
                    p = new_g + manhattan(nb, goal)
                counter += 1
                heapq.heappush(frontier, (p, counter, nb))
    return None, closed


def run_shot(shot):
    start = to_cell(shot["x"], shot["y"])
    blocked = blocked_cells(shot["defenders"])
    blocked.discard(start)
    blocked.discard(GOAL)
    results = {}
    for mode in ["ucs", "greedy", "astar"]:
        path, closed = search(start, GOAL, blocked, mode)
        results[mode] = (path, closed)
    return start, blocked, results


def draw_example(shot):
    start, blocked, results = run_shot(shot)
    titles = {"ucs": "UCS (blind)", "greedy": "Greedy (h)", "astar": "A* (g + h)"}
    cmap = ListedColormap(["#f2f2f2", "#9ecae1", "#333333", "#e6550d"])
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
    for ax, mode in zip(axes, ["ucs", "greedy", "astar"]):
        path, closed = results[mode]
        grid = [[0] * COLS for _ in range(ROWS)]
        for (cx, cy) in closed:
            grid[cy][cx] = 1
        for (cx, cy) in blocked:
            if 0 <= cx < COLS and 0 <= cy < ROWS:
                grid[cy][cx] = 2
        for (cx, cy) in path:
            grid[cy][cx] = 3
        ax.imshow(grid, origin="lower", cmap=cmap, vmin=0, vmax=3, aspect="equal")
        ax.set_title(titles[mode] + ": " + str(len(closed)) + " cells expanded, path " + str(len(path) - 1) + " steps")
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle(shot["shooter"] + ", minute " + str(shot["minute"]) + " (" + shot["outcome"] + "): path from the shot position to the goal")
    plt.tight_layout()
    plt.savefig("result.png", dpi=120)
    plt.show()


if __name__ == "__main__":
    shots = load_shots()
    print(len(shots), "shots with defender positions")

    total = {"ucs": 0, "greedy": 0, "astar": 0}
    steps = {"ucs": 0, "greedy": 0, "astar": 0}
    used = 0
    greedy_longer = 0
    extra_steps = 0
    for shot in shots:
        start, blocked, results = run_shot(shot)
        if results["astar"][0] is None:
            continue
        used += 1
        for mode in total:
            total[mode] += len(results[mode][1])
            steps[mode] += len(results[mode][0]) - 1
        assert len(results["astar"][0]) == len(results["ucs"][0])
        diff = len(results["greedy"][0]) - len(results["astar"][0])
        if diff > 0:
            greedy_longer += 1
            extra_steps += diff

    print(used, "shots had a free path to the goal,", len(shots) - used, "were blocked completely")
    print("\nalgorithm, avg cells expanded, avg path steps")
    for mode in total:
        print(mode, round(total[mode] / used, 1), round(steps[mode] / used, 2))
    print("\nA* expands", round(100 * (1 - total["astar"] / total["ucs"]), 1), "% fewer cells than UCS")
    print("greedy path longer than optimal in", greedy_longer, "of", used, "shots, extra steps on average:",
          round(extra_steps / greedy_longer, 2) if greedy_longer else 0)

    example = None
    for shot in shots:
        if shot["shooter"].startswith("Kylian") and shot["outcome"] == "Goal":
            example = shot
    draw_example(example)
