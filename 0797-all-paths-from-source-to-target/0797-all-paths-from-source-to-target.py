class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        target = len(graph) - 1
        result: list[list[int]] = []
        path = [0]

        def dfs(node: int) -> None:
            if node == target:
                result.append(path.copy())
                return

            for nxt in graph[node]:
                path.append(nxt)
                dfs(nxt)
                path.pop()

        dfs(0)
        return result