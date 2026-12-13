class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 1:
            return 0

        visited = [False] * n
        min_dist = [float("inf")] * n
        min_dist[0] = 0
        total_cost = 0

        for _ in range(n):
            # Pick unvisited node with smallest connection cost
            u = -1
            best_d = float("inf")
            for i in range(n):
                if not visited[i] and min_dist[i] < best_d:
                    best_d = min_dist[i]
                    u = i

            visited[u] = True
            total_cost += best_d

            # Relax distances to remaining unvisited points
            ux, uy = points[u]
            for v in range(n):
                if not visited[v]:
                    vx, vy = points[v]
                    d = abs(ux - vx) + abs(uy - vy)
                    if d < min_dist[v]:
                        min_dist[v] = d

        return int(total_cost)