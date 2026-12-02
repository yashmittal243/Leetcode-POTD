class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        total = 3 * (1 << (n - 1)) if n > 0 else 0
        if k > total:
            return ""

        chars = ("a", "b", "c")
        path: list[str] = []

        def build(rem_k: int) -> str:
            if len(path) == n:
                return "".join(path)

            remaining_after_pick = n - len(path) - 1
            block_size = 1 << remaining_after_pick

            for ch in chars:
                if path and path[-1] == ch:
                    continue
                if rem_k <= block_size:
                    path.append(ch)
                    return build(rem_k)
                rem_k -= block_size

            return ""

        return build(k)