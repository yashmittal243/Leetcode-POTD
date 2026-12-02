class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        n = len(heights)
        answer = [0] * n
        stack: list[int] = []  # Monotonically decreasing heights to the right

        for i in range(n - 1, -1, -1):
            h = heights[i]
            visible = 0

            # Every shorter person to the right is visible and gets blocked by h
            while stack and stack[-1] < h:
                stack.pop()
                visible += 1

            # If someone taller remains, person i can see that first taller person too
            if stack:
                visible += 1

            answer[i] = visible
            stack.append(h)

        return answer