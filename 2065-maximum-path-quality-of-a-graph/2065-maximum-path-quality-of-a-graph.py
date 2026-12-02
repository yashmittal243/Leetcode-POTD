import heapq


class Solution:
    def maximalPathQuality(
        self, values: list[int], edges: list[list[int]], maxTime: int
    ) -> int:
        n = len(values)
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, t in edges:
            adj[u].append((v, t))
            adj[v].append((u, t))

        # Shortest return time from every node back to node 0
        min_dist = [float("inf")] * n
        min_dist[0] = 0
        pq: list[tuple[int, int]] = [(0, 0)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > min_dist[u]:
                continue
            for v, t in adj[u]:
                if d + t < min_dist[v]:
                    min_dist[v] = d + t
                    heapq.heappush(pq, (d + t, v))

        visited = [0] * n
        visited[0] = 1
        best = values[0]

        def dfs(u: int, curr_time: int, curr_quality: int) -> None:
            nonlocal best
            if u == 0 and curr_quality > best:
                best = curr_quality

            for v, t in adj[u]:
                if curr_time + t + min_dist[v] <= maxTime:
                    visited[v] += 1
                    added = values[v] if visited[v] == 1 else 0
                    dfs(v, curr_time + t, curr_quality + added)
                    visited[v] -= 1

        dfs(0, 0, values[0])
        return best