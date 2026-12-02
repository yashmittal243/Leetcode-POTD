# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxProduct(self, root: TreeNode | None) -> int:
        MOD = 10**9 + 7

        def total_tree_sum(node: TreeNode | None) -> int:
            if not node:
                return 0
            return node.val + total_tree_sum(node.left) + total_tree_sum(node.right)

        total_sum = total_tree_sum(root)
        best_product = 0

        def dfs(node: TreeNode | None) -> int:
            nonlocal best_product
            if not node:
                return 0
            sub_sum = node.val + dfs(node.left) + dfs(node.right)
            product = sub_sum * (total_sum - sub_sum)
            if product > best_product:
                best_product = product
            return sub_sum

        dfs(root)
        return best_product % MOD