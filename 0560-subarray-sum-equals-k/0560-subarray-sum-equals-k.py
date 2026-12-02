class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_count: dict[int, int] = {0: 1}
        curr_sum = 0
        total = 0

        for num in nums:
            curr_sum += num
            total += prefix_count.get(curr_sum - k, 0)
            prefix_count[curr_sum] = prefix_count.get(curr_sum, 0) + 1

        return total