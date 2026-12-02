class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        open_indices: list[int] = []
        invalid_indices: set[int] = set()

        for i, ch in enumerate(s):
            if ch == "(":
                open_indices.append(i)
            elif ch == ")":
                if open_indices:
                    open_indices.pop()
                else:
                    invalid_indices.add(i)

        invalid_indices.update(open_indices)
        return "".join(ch for i, ch in enumerate(s) if i not in invalid_indices)