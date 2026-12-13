class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0

        while left < right:
            h_left, h_right = height[left], height[right]
            width = right - left
            if h_left < h_right:
                area = width * h_left
                if area > best:
                    best = area
                left += 1
            else:
                area = width * h_right
                if area > best:
                    best = area
                right -= 1

        return best