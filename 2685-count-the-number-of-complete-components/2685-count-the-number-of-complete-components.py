class Solution:
    def countCompleteComponents(self, n: int, edges: list[list[int]]) -> int:
        adj: list[list[int]] = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = [False] * n
        complete_count = 0

        for start in range(n):
            if visited[start]:
                continue

            visited[start] = True
            stack = [start]
            v_count = 0
            deg_sum = 0

            while stack:
                u = stack.pop()
                v_count += 1
                deg_sum += len(adj[u])
                for nxt in adj[u]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)

            if deg_sum == v_count * (v_count - 1):
                complete_count += 1

        return complete_count