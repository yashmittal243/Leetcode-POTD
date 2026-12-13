class Solution:
    MOD = 10**9 + 7

    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        def kadane(nums: list[int]) -> int:
            best = 0
            curr = 0
            for x in nums:
                curr = max(0, curr + x)
                if curr > best:
                    best = curr
            return best

        max_one = kadane(arr)
        if k == 1:
            return max_one % self.MOD

        total_sum = sum(arr)

        max_prefix = 0
        running = 0
        for x in arr:
            running += x
            if running > max_prefix:
                max_prefix = running

        max_suffix = 0
        running = 0
        for x in reversed(arr):
            running += x
            if running > max_suffix:
                max_suffix = running

        cross_sum = max_suffix + max_prefix
        if total_sum > 0:
            cross_sum += (k - 2) * total_sum

        return max(0, max_one, cross_sum) % self.MOD