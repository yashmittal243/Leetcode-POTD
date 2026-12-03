class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        new_node = TreeNode(val)
        if not root:
            return new_node

        curr = root
        while True:
            if val < curr.val:
                if not curr.left:
                    curr.left = new_node
                    return root
                curr = curr.left
            else:
                if not curr.right:
                    curr.right = new_node
                    return root
                curr = curr.right