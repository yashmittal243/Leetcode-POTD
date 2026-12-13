class _DSU:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(
        self, n: int, edges: list[list[int]]
    ) -> list[list[int]]:
        indexed_edges = [(u, v, w, i) for i, (u, v, w) in enumerate(edges)]
        indexed_edges.sort(key=lambda item: item[2])

        def kruskal(skip_idx: int = -1, force_edge: tuple[int, int, int, int] | None = None) -> int:
            dsu = _DSU(n)
            total_weight = 0

            if force_edge is not None:
                fu, fv, fw, _ = force_edge
                if dsu.union(fu, fv):
                    total_weight += fw

            for u, v, w, idx in indexed_edges:
                if idx == skip_idx:
                    continue
                if dsu.union(u, v):
                    total_weight += w

            return total_weight if dsu.components == 1 else float("inf")

        mst_weight = kruskal()
        critical: list[int] = []
        pseudo_critical: list[int] = []

        for edge in indexed_edges:
            _, _, _, idx = edge
            if kruskal(skip_idx=idx) > mst_weight:
                critical.append(idx)
            elif kruskal(force_edge=edge) == mst_weight:
                pseudo_critical.append(idx)

        return [critical, pseudo_critical]