# Analysis of Algorithms: lecture projects

Mini projects for the Analysis of Algorithms course, supervised by Dr. Mohamed Abdelfattah.
Each lecture has its own folder with the code, the data, a plot, and a written report (`report.docx`).
The projects use real football data: FIFA 19 players and StatsBomb World Cup 2018 events.

| Lecture | Topic | Project |
| --- | --- | --- |
| 1 | Algorithm analysis | Insertion Sort on real player ratings |
| 2 | Divide and conquer | Hybrid Merge/Insertion Sort and the best cutoff |
| 3 | Heaps | Running median of player market values with two heaps |
| 4 | Graphs | Pass network from the World Cup 2018 knockout stage: BFS vs DFS |
| 5 | Greedy algorithms | Huffman coding on player names |
| 6 | Informed search | UCS, Greedy and A* pathfinding on real shot positions |

## How to run

```
pip install -r requirements.txt
cd lecture-2-hybrid-sort
python hybrid_sort_lab.py
python -m unittest
```

Run each script from inside its own folder so it can find its data file.

## Data

- FIFA 19 players (name, rating, club, market value): a public dataset, reduced to about 2,000 players.
- StatsBomb Open Data (World Cup 2018): passes and shots from six knockout matches. Data provided by StatsBomb.
