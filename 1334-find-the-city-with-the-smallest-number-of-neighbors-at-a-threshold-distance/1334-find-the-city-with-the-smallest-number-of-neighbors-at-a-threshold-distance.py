class Solution:
    def findTheCity(
        self, n: int, edges: list[list[int]], distanceThreshold: int
    ) -> int:
        inf = 10**9
        dist = [[inf] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0

        for u, v, w in edges:
            if w < dist[u][v]:
                dist[u][v] = w
                dist[v][u] = w

        for k in range(n):
            dist_k = dist[k]
            for i in range(n):
                dist_i = dist[i]
                ik = dist_i[k]
                if ik == inf:
                    continue
                for j in range(n):
                    alt = ik + dist_k[j]
                    if alt < dist_i[j]:
                        dist_i[j] = alt

        best_city = -1
        min_neighbors = n + 1

        for i in range(n):
            neighbors = sum(
                1 for j in range(n) if j != i and dist[i][j] <= distanceThreshold
            )
            if neighbors <= min_neighbors:
                min_neighbors = neighbors
                best_city = i

        return best_city