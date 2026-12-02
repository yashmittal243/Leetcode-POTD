class Solution:
    def shortestPalindrome(self, s: str) -> str:
        n = len(s)
        if n <= 1:
            return s

        base = 131
        mod = 10**9 + 7

        fwd_hash = 0
        rev_hash = 0
        power = 1
        best_len = 1  # Any single char s[0] is a palindrome of length 1

        for i, ch in enumerate(s):
            val = ord(ch) - ord("a") + 1
            fwd_hash = (fwd_hash * base + val) % mod
            rev_hash = (rev_hash + val * power) % mod

            if fwd_hash == rev_hash:
                best_len = i + 1

            power = (power * base) % mod

        suffix_to_prepend = s[best_len:][::-1]
        return suffix_to_prepend + s