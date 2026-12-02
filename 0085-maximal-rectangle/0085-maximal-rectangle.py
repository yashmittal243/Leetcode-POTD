class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        cols = len(matrix[0])
        heights = [0] * cols
        max_area = 0

        def largest_histogram_area(h: list[int]) -> int:
            stack: list[int] = []  # Indices with increasing heights
            best = 0
            for i, val in enumerate(h + [0]):  # Sentinel 0 flushes remaining bars
                while stack and h[stack[-1]] >= val:
                    top = stack.pop()
                    bar_h = h[top]
                    width = i if not stack else i - stack[-1] - 1
                    best = max(best, bar_h * width)
                stack.append(i)
            return best

        for row in matrix:
            for c in range(cols):
                heights[c] = heights[c] + 1 if row[c] == "1" else 0
            area = largest_histogram_area(heights)
            if area > max_area:
                max_area = area

        return max_area