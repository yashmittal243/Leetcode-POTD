class Solution:
    PRIMES = {
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
        41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
    }

    def maximumPrimeDifference(self, nums: list[int]) -> int:
        first_idx = -1
        last_idx = -1

        for i, x in enumerate(nums):
            if x in self.PRIMES:
                if first_idx == -1:
                    first_idx = i
                last_idx = i

        return last_idx - first_idx if first_idx != -1 else 0