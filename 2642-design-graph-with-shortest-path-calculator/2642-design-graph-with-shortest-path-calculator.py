import heapq


class Graph:
    def __init__(self, n: int, edges: list[list[int]]):
        self.n = n
        self.adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, cost in edges:
            self.adj[u].append((v, cost))

    def addEdge(self, edge: list[int]) -> None:
        u, v, cost = edge
        self.adj[u].append((v, cost))

    def shortestPath(self, node1: int, node2: int) -> int:
        if node1 == node2:
            return 0

        inf = 10**18
        dist = [inf] * self.n
        dist[node1] = 0
        pq: list[tuple[int, int]] = [(0, node1)]

        while pq:
            d, u = heapq.heappop(pq)
            if u == node2:
                return d
            if d > dist[u]:
                continue
            for v, cost in self.adj[u]:
                nd = d + cost
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        return -1