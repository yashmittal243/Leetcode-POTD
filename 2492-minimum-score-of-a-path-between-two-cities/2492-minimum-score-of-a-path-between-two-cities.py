class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
        for a, b, dist in roads:
            adj[a].append((b, dist))
            adj[b].append((a, dist))

        visited = [False] * (n + 1)
        visited[1] = True
        stack = [1]
        best = float("inf")

        while stack:
            city = stack.pop()
            for neighbor, dist in adj[city]:
                if dist < best:
                    best = dist
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

        return int(best)