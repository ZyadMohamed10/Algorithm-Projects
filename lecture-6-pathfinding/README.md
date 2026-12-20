# Lecture 6: Pathfinding with UCS, Greedy and A*

The pitch is a 60 x 40 grid and defenders (from real shot freeze frames) block cells. The three searches find a path from the shot position to the goal, and the script counts expanded cells and path length.

- `pitch_pathfinding_lab.py`: the code
- `test_pitch_pathfinding.py`: unit tests
- `shots.csv`: the data (StatsBomb Open Data)
- `result.png`: UCS vs Greedy vs A* on one real shot
- `report.docx`: the report

Run: `python pitch_pathfinding_lab.py` and `python -m unittest`
