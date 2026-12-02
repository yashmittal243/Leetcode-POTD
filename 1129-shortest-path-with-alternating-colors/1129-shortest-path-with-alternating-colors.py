from collections import deque


class Solution:
    def shortestAlternatingPaths(
        self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]
    ) -> list[int]:
        # color 0 -> red, color 1 -> blue
        adj: list[list[list[int]]] = [[[] for _ in range(n)] for _ in range(2)]
        for u, v in redEdges:
            adj[0][u].append(v)
        for u, v in blueEdges:
            adj[1][u].append(v)

        inf = 10**9
        dist = [[inf, inf] for _ in range(n)]
        dist[0][0] = 0
        dist[0][1] = 0

        q: deque[tuple[int, int]] = deque([(0, 0), (0, 1)])

        while q:
            u, last_color = q.popleft()
            next_color = 1 - last_color
            next_dist = dist[u][last_color] + 1

            for v in adj[next_color][u]:
                if next_dist < dist[v][next_color]:
                    dist[v][next_color] = next_dist
                    q.append((v, next_color))

        return [
            -1 if min(dist[i]) == inf else min(dist[i])
            for i in range(n)
        ]