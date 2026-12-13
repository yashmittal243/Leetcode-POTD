class Solution:
    def leftmostBuildingQueries(self, heights: list[int], queries: list[list[int]]) -> list[int]:
        n = len(heights)
        if n == 0:
            return []

        seg = [0] * (4 * n)

        def build(node: int, start: int, end: int) -> None:
            if start == end:
                seg[node] = heights[start]
                return
            mid = (start + end) // 2
            build(2 * node, start, mid)
            build(2 * node + 1, mid + 1, end)
            seg[node] = max(seg[2 * node], seg[2 * node + 1])

        def first_greater(node: int, start: int, end: int, min_idx: int, target: int) -> int:
            if end < min_idx or seg[node] <= target:
                return -1
            if start == end:
                return start
            mid = (start + end) // 2
            if min_idx <= mid:
                left_res = first_greater(2 * node, start, mid, min_idx, target)
                if left_res != -1:
                    return left_res
            return first_greater(2 * node + 1, mid + 1, end, min_idx, target)

        build(1, 0, n - 1)
        memo: dict[tuple[int, int], int] = {}
        ans = []

        for a, b in queries:
            left, right = (a, b) if a <= b else (b, a)
            key = (left, right)
            if key in memo:
                ans.append(memo[key])
                continue

            if left == right:
                res = left
            elif heights[left] < heights[right]:
                res = right
            else:
                res = first_greater(1, 0, n - 1, right + 1, heights[left])

            memo[key] = res
            ans.append(res)

        return ans