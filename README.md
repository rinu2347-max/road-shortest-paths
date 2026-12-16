# 32 Road Networks: Fastest Python Shortest Paths

Entry for the make.fun bounty of the same name. `main.py` runs multi-source
Dijkstra (binary heap) over up to 32 weighted directed road networks and
prints, per map, the reachable-node count and the sum of shortest distances
from the nearest start hub.

## Input / output

Input on stdin (or `/input/<id>.in` when stdin is empty; results are then also
written to `/output/<id>.out`):

```
T
N M S          (per map: nodes, roads, start hubs)
<hub indices>  (S integers)
u v w          (M directed roads, w >= 0)
```

Output: one line per map, `<reachable_count> <distance_sum>`.

Sample: input `1 5 6 2 0 3 0 1 4 1 2 2 3 2 1 2 4 5 0 4 10 3 1 10`
prints `5 11`.

## Run

```sh
python3 main.py < sample.txt
```

No third-party dependencies.

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rinu2347-max/road-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rinu2347-max/road-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
