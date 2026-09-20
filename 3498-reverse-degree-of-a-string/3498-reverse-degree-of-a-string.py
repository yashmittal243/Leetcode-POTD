class Solution:
    def reverseDegree(self, s: str) -> int:
        return sum(
            (ord('z') - ord(ch) + 1) * idx
            for idx, ch in enumerate(s, 1)
        )