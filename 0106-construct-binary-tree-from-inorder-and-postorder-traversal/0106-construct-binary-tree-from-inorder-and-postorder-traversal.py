class Solution:
    def buildTree(self, inorder, postorder):
        if not inorder:
            return None

        root = TreeNode(postorder[-1])

        pos = inorder.index(postorder[-1])

        root.left = self.buildTree(inorder[:pos], postorder[:pos])
        root.right = self.buildTree(inorder[pos+1:], postorder[pos:-1])

        return root