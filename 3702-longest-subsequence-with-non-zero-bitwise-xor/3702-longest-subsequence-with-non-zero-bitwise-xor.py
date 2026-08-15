from typing import List

class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        total_xor = 0
        has_non_zero = False
        
        # Calculate the total XOR and check if there's any non-zero element
        for num in nums:
            total_xor ^= num
            if num != 0:
                has_non_zero = True
                
        # Case 1: The entire array already has a non-zero XOR
        if total_xor != 0:
            return len(nums)
            
        # Case 2: Total XOR is 0, but we have all 0s
        if not has_non_zero:
            return 0
            
        # Case 3: Total XOR is 0, we remove exactly one non-zero element
        return len(nums) - 1