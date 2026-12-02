class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x == root_y:
                return
            if rank[root_x] < rank[root_y]:
                parent[root_x] = root_y
            elif rank[root_x] > rank[root_y]:
                parent[root_y] = root_x
            else:
                parent[root_y] = root_x
                rank[root_x] += 1

        result: list[bool] = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                result.append(True)
                continue

            allowed = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == root_u and ry == root_v) or (rx == root_v and ry == root_u):
                    allowed = False
                    break

            if allowed:
                union(root_u, root_v)
            result.append(allowed)

        return result