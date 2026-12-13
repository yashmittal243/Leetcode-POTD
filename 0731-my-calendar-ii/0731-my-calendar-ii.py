class _Node:
    __slots__ = ("left", "right", "max_val", "lazy")

    def __init__(self) -> None:
        self.left: _Node | None = None
        self.right: _Node | None = None
        self.max_val: int = 0
        self.lazy: int = 0


class MyCalendarTwo:
    MAX_BOUND = 10**9 + 1

    def __init__(self) -> None:
        self.root = _Node()

    def _push(self, node: _Node, l: int, r: int) -> None:
        if node.lazy != 0:
            if r - l > 1:
                if node.left is None:
                    node.left = _Node()
                if node.right is None:
                    node.right = _Node()
                node.left.max_val += node.lazy
                node.left.lazy += node.lazy
                node.right.max_val += node.lazy
                node.right.lazy += node.lazy
            node.lazy = 0

    def _query_max(self, node: _Node | None, l: int, r: int, ql: int, qr: int) -> int:
        if node is None or qr <= l or r <= ql:
            return 0
        if ql <= l and r <= qr:
            return node.max_val
        self._push(node, l, r)
        mid = (l + r) // 2
        return max(
            self._query_max(node.left, l, mid, ql, qr),
            self._query_max(node.right, mid, r, ql, qr),
        )

    def _update(self, node: _Node, l: int, r: int, ql: int, qr: int, val: int) -> None:
        if ql <= l and r <= qr:
            node.max_val += val
            node.lazy += val
            return
        self._push(node, l, r)
        mid = (l + r) // 2
        if ql < mid:
            if node.left is None:
                node.left = _Node()
            self._update(node.left, l, mid, ql, qr, val)
        if qr > mid:
            if node.right is None:
                node.right = _Node()
            self._update(node.right, mid, r, ql, qr, val)
        left_max = node.left.max_val if node.left else 0
        right_max = node.right.max_val if node.right else 0
        node.max_val = max(left_max, right_max)

    def book(self, startTime: int, endTime: int) -> bool:
        if self._query_max(self.root, 0, self.MAX_BOUND, startTime, endTime) >= 2:
            return False
        self._update(self.root, 0, self.MAX_BOUND, startTime, endTime, 1)
        return True