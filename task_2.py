from collections import deque

from transport_network import TransportNetwork


def bfs_path(graph, source: str, target: str) -> list[str]:
    """Breadth-first search path (fewest edges)."""
    if source not in graph or target not in graph:
        return []

    visited = {source}
    queue = deque([(source, [source])])

    while queue:
        node, path = queue.popleft()
        if node == target:
            return path
        for neighbor in sorted(graph.neighbors(node)):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return []


def dfs_path(graph, source: str, target: str) -> list[str]:
    """Depth-first search path (depends on exploration order)."""
    if source not in graph or target not in graph:
        return []

    visited = set()
    stack = [(source, [source])]

    while stack:
        node, path = stack.pop()
        if node == target:
            return path
        if node in visited:
            continue
        visited.add(node)
        for neighbor in sorted(graph.neighbors(node), reverse=True):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
    return []


def compare_paths(network: TransportNetwork, source: str, target: str) -> None:
    g = network.graph
    bfs = bfs_path(g, source, target)
    dfs = dfs_path(g, source, target)

    print(f"Source: {source}")
    print(f"Target: {target}")
    print("-" * 50)
    print(f"BFS path (fewest edges): {bfs} | edges: {max(len(bfs) - 1, 0)}")
    print(f"DFS path (depends on order): {dfs} | edges: {max(len(dfs) - 1, 0)}")
    print()
    print(
        "BFS expands level by level, so it finds the path with the smallest number "
        "of hops. DFS dives deep along one branch before backtracking, so the path "
        "you see reflects the neighbor order rather than optimality."
    )


def main() -> None:
    network = TransportNetwork()
    source, target = "Center", "Stadium"
    compare_paths(network, source, target)


if __name__ == "__main__":
    main()
