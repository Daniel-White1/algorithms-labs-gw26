"""Complete the Lab 11 max-flow TODO. Keep inputs unchanged."""
from collections import deque


def bfs_path(residual, source, sink):
    """Provided: return parents along a fewest-edge path, or None."""
    parent = [None] * len(residual)
    parent[source] = source
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in range(len(residual)):
            if parent[v] is None and residual[u][v] > 0:
                parent[v] = u
                if v == sink:
                    return parent
                queue.append(v)
    return None


def edmonds_karp(capacity, source, sink):
    n = len(capacity)

    residual = [row[:] for row in capacity]

    total = 0
    parent = bfs_path(residual, source, sink)

    while parent is not None:
        bottleneck = float("inf")
        v = sink

        while v != source:
            u = parent[v]
            bottleneck = min(bottleneck, residual[u][v])
            v = u

        # Update the residual capacities along the path.
        v = sink

        while v != source:
            u = parent[v]
            residual[u][v] -= bottleneck
            residual[v][u] += bottleneck
            v = u

        total += bottleneck
        parent = bfs_path(residual, source, sink)

    # Convert residual capacities into the flow matrix.
    flow = [[0] * n for _ in range(n)]

    for u in range(n):
        for v in range(n):
            flow[u][v] = max(0, capacity[u][v] - residual[u][v])

    return total, flow


if __name__ == "__main__":
    from lab_checks import check_flow

    raise SystemExit(check_flow(edmonds_karp))
