class Solution:
    def flatten(self, root):
        if root is None:
            return

        if root.left:
            self.flatten(root.left)

        if root.right:
            self.flatten(root.right)

        left = root.left
        right = root.right

        root.left = None
        root.right = left

        curr = root

        while curr.right:
            curr = curr.right

        curr.right = right