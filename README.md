# goit-algo-hw-06

## Task 1 — Transport Network Graph
- Implemented the `TransportNetwork` class (`transport_network.py`) that builds an undirected graph of a city public transport network.
- `task_1.py` prints key graph characteristics (node count, edge count, average degree, degree per node) and visualizes the graph.

## Task 2 — DFS vs BFS Paths
- `task_2.py` reuses the same graph and finds paths using:
  - `bfs_path` — breadth-first search (finds a path with the fewest edges).
  - `dfs_path` — depth-first search (path depends on neighbor order, not optimality).
- The script prints BFS and DFS paths between `Center` → `Stadium` and explains the difference.

## Task 3 — Dijkstra Shortest Paths
- `task_3.py` adds Dijkstra’s algorithm over the weighted transport graph.
- Computes shortest paths between all pairs of nodes and prints each path with total weight.

### Conclusions
- BFS expands the graph level by level, so it finds the path with the smallest number of hops (edges) first. In this graph, that’s the shortest-by-edge-count route between `Center` and `Stadium`.
- DFS dives along one branch until it hits the target; the result reflects neighbor order rather than optimality. Changing neighbor order can change the DFS path.
- In weighted graphs, use algorithms like Dijkstra or A* to minimize total weight/time. Here, BFS is optimal only by edge count, not by total travel time.
