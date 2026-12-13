class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end: bool = False


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        root = _TrieNode()

        # Insert every string into the Trie
        for word in strs:
            if not word:
                return ""
            curr = root
            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = _TrieNode()
                curr = curr.children[ch]
            curr.is_end = True

        # Walk along the single unbranched path from root
        prefix: list[str] = []
        curr = root
        for ch in strs[0]:
            if curr.is_end or len(curr.children) != 1:
                break
            curr = curr.children[ch]
            prefix.append(ch)

        return "".join(prefix)