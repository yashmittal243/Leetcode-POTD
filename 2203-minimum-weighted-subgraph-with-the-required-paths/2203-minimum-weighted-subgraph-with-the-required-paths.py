import heapq


class Solution:
    def minimumWeight(
        self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int
    ) -> int:
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        rev_adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]

        for u, v, w in edges:
            adj[u].append((v, w))
            rev_adj[v].append((u, w))

        def dijkstra(start: int, graph: list[list[tuple[int, int]]]) -> list[int]:
            inf = 10**18
            dist = [inf] * n
            dist[start] = 0
            pq: list[tuple[int, int]] = [(0, start)]

            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, w in graph[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            return dist

        d1 = dijkstra(src1, adj)
        d2 = dijkstra(src2, adj)
        d_to_dest = dijkstra(dest, rev_adj)

        inf = 10**18
        best = inf
        for m in range(n):
            total = d1[m] + d2[m] + d_to_dest[m]
            if total < best:
                best = total

        return -1 if best >= inf else best