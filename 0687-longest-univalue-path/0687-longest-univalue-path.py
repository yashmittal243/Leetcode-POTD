class Solution:
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        best = 0

        def dfs(node: TreeNode | None) -> int:
            nonlocal best
            if not node:
                return 0

            left_len = dfs(node.left)
            right_len = dfs(node.right)

            left_arrow = left_len + 1 if node.left and node.left.val == node.val else 0
            right_arrow = right_len + 1 if node.right and node.right.val == node.val else 0

            best = max(best, left_arrow + right_arrow)
            return max(left_arrow, right_arrow)

        dfs(root)
        return best