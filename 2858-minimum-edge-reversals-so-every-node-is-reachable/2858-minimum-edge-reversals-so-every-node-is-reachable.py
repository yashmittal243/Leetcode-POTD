from collections import defaultdict, deque


class Solution:
    def minEdgeReversals(self, n: int, edges: list[list[int]]) -> list[int]:
        # adj[u] stores (v, cost) to traverse from u to v:
        # cost = 0 if u -> v is in edges, cost = 1 if v -> u is in edges
        adj: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for u, v in edges:
            adj[u].append((v, 0))
            adj[v].append((u, 1))

        ans = [0] * n
        visited = [False] * n
        visited[0] = True
        stack = [0]

        while stack:
            u = stack.pop()
            for v, cost in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    ans[0] += cost
                    stack.append(v)

        # Reroot from u to v:
        # If u -> v had cost 0, rerooting to v means v -> u now needs reversal (+1).
        # If u -> v had cost 1 (meaning v -> u), rerooting to v saves a reversal (-1).
        q: deque[int] = deque([0])
        rerooted = [False] * n
        rerooted[0] = True

        while q:
            u = q.popleft()
            for v, cost in adj[u]:
                if not rerooted[v]:
                    rerooted[v] = True
                    ans[v] = ans[u] + (1 if cost == 0 else -1)
                    q.append(v)

        return ans