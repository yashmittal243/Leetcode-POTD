class Solution:
    def longestPrefix(self, s: str) -> str:
        n = len(s)
        if n <= 1:
            return ""

        base = 131
        mod = 10**9 + 7

        prefix_hash = 0
        suffix_hash = 0
        power = 1
        best_len = 0

        # Check proper prefix/suffix lengths from 1 to n - 1
        for length in range(1, n):
            left_val = ord(s[length - 1]) - ord("a") + 1
            right_val = ord(s[n - length]) - ord("a") + 1

            prefix_hash = (prefix_hash * base + left_val) % mod
            suffix_hash = (suffix_hash + right_val * power) % mod

            if prefix_hash == suffix_hash:
                best_len = length

            power = (power * base) % mod

        return s[:best_len]