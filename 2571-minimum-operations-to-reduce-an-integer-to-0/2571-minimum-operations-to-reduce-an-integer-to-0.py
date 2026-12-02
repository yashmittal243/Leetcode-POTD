class Solution:
    def minOperations(self, n: int) -> int:
        ops = 0

        while n > 0:
            if n & 1:
                ops += 1
                if (n >> 1) & 1:
                    n += 1  # Collapse consecutive 1s via carry
                else:
                    n -= 1  # Clear isolated 1 bit
            n >>= 1

        return ops