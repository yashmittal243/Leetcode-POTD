class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        last = [-1, -1, -1]
        ans = 0

        for i in range(len(s)):
            last[ord(s[i]) - ord('a')] = i

            if min(last) != -1:
                ans += min(last) + 1

        return ans