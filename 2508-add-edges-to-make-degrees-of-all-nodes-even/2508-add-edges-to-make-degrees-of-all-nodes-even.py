class Solution:
    def isPossible(self, n: int, edges: list[list[int]]) -> bool:
        adj: list[set[int]] = [set() for _ in range(n + 1)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)

        odd = [i for i in range(1, n + 1) if len(adj[i]) % 2 == 1]

        if len(odd) == 0:
            return True

        if len(odd) == 2:
            a, b = odd
            if b not in adj[a]:
                return True
            return any(x != a and x != b and x not in adj[a] and x not in adj[b] for x in range(1, n + 1))

        if len(odd) == 4:
            a, b, c, d = odd
            return (
                (b not in adj[a] and d not in adj[c])
                or (c not in adj[a] and d not in adj[b])
                or (d not in adj[a] and c not in adj[b])
            )

        return False