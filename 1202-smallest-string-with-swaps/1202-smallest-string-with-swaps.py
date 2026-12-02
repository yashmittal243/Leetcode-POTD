
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px != py:
                parent[px] = py

        # Step 1: Connect all pairs
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices by connected component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Step 3: Sort characters in each group
        ans = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            indices.sort()

            # Step 4: Place smallest characters at smallest indices
            for i, ch in zip(indices, chars):
                ans[i] = ch

        return ''.join(ans)
