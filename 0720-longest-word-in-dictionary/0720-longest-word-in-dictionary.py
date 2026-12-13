class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end: bool = False


class Solution:
    def longestWord(self, words: list[str]) -> str:
        root = _TrieNode()
        for word in words:
            curr = root
            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = _TrieNode()
                curr = curr.children[ch]
            curr.is_end = True

        best = ""
        path: list[str] = []

        def dfs(node: _TrieNode) -> None:
            nonlocal best
            if path:
                candidate = "".join(path)
                if len(candidate) > len(best) or (
                    len(candidate) == len(best) and candidate < best
                ):
                    best = candidate

            for code in range(ord("a"), ord("z") + 1):
                ch = chr(code)
                child = node.children.get(ch)
                if child is not None and child.is_end:
                    path.append(ch)
                    dfs(child)
                    path.pop()

        dfs(root)
        return best