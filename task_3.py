import heapq
from collections import defaultdict
from typing import Dict, List, Tuple

from transport_network import TransportNetwork

Graph = TransportNetwork


def dijkstra(graph, source: str) -> Tuple[Dict[str, float], Dict[str, str | None]]:
    """Return shortest distances and predecessors from source using Dijkstra."""
    distances: Dict[str, float] = defaultdict(lambda: float("inf"))
    previous: Dict[str, str | None] = {source: None}
    distances[source] = 0.0

    heap: List[Tuple[float, str]] = [(0.0, source)]

    while heap:
        current_distance, node = heapq.heappop(heap)
        if current_distance > distances[node]:
            continue 

        for neighbor, data in graph[node].items():
            weight = data.get("weight", 1.0)
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = node
                heapq.heappush(heap, (new_distance, neighbor))

    return dict(distances), previous


def rebuild_path(previous: Dict[str, str | None], target: str) -> List[str]:
    """Reconstruct path from predecessor map."""
    if target not in previous:
        return []
    path = []
    node: str | None = target
    while node is not None:
        path.append(node)
        node = previous.get(node)
    return list(reversed(path))


def all_pairs_shortest_paths(graph) -> Dict[str, Dict[str, List[str]]]:
    """Compute shortest paths for every pair of nodes."""
    results: Dict[str, Dict[str, List[str]]] = {}
    for source in graph.nodes():
        _, prev = dijkstra(graph, source)
        paths = {target: rebuild_path(prev, target) for target in graph.nodes()}
        results[source] = paths
    return results


def main() -> None:
    network = TransportNetwork()
    g = network.graph

    print("Dijkstra shortest paths (by total weight)")
    print("-" * 60)
    all_paths = all_pairs_shortest_paths(g)

    for source, paths in all_paths.items():
        print(f"From {source}:")
        for target, path in paths.items():
            if not path:
                print(f"  to {target}: no path")
                continue

            distance = 0.0
            for u, v in zip(path, path[1:]):
                distance += g[u][v]["weight"]
            path_str = " -> ".join(path)
            print(f"  to {target}: {path_str} | total weight: {distance:.1f}")
        print()


if __name__ == "__main__":
    main()
