class Solution:
    def decodeString(self, s: str) -> str:
        n = len(s)
        idx = 0

        def parse() -> str:
            nonlocal idx
            parts: list[str] = []
            num = 0

            while idx < n:
                ch = s[idx]
                if ch.isdigit():
                    num = num * 10 + int(ch)
                    idx += 1
                elif ch == "[":
                    idx += 1  # Skip '['
                    inner = parse()
                    parts.append(inner * num)
                    num = 0
                elif ch == "]":
                    idx += 1  # Skip ']'
                    return "".join(parts)
                else:
                    parts.append(ch)
                    idx += 1

            return "".join(parts)

        return parse()