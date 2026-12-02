class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        result: list[str] = []
        parts: list[str] = []

        def backtrack(start: int, seg: int) -> None:
            if seg == 4:
                if start == n:
                    result.append(".".join(parts))
                return

            rem_chars = n - start
            rem_segs = 4 - seg
            if rem_chars < rem_segs or rem_chars > rem_segs * 3:
                return

            max_len = min(3, rem_chars - (rem_segs - 1))
            for length in range(1, max_len + 1):
                if length > 1 and s[start] == "0":
                    break

                octet_str = s[start : start + length]
                if int(octet_str) <= 255:
                    parts.append(octet_str)
                    backtrack(start + length, seg + 1)
                    parts.pop()

        backtrack(0, 0)
        return result