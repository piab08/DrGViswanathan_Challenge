class Solution:
    def hasPathSum(self, root, targetSum):
        if root is None:
            return False

        # Check if current node is a leaf
        if root.left is None and root.right is None:
            return targetSum == root.val

        # Search left and right subtrees
        remaining = targetSum - root.val

        return (self.hasPathSum(root.left, remaining) or
                self.hasPathSum(root.right, remaining))