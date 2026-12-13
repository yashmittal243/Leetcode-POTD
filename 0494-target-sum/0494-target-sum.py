class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total_sum = sum(nums)
        if total_sum + target < 0 or (total_sum + target) % 2 != 0:
            return 0

        sub_target = (total_sum + target) // 2
        dp = [0] * (sub_target + 1)
        dp[0] = 1

        for num in nums:
            for s in range(sub_target, num - 1, -1):
                dp[s] += dp[s - num]

        return dp[sub_target]