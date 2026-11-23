class Solution:
    def deleteNode(self, root, key):
        if not root:
            return None

        # Search for the node
        if key < root.val:
            root.left = self.deleteNode(root.left, key)

        elif key > root.val:
            root.right = self.deleteNode(root.right, key)

        else:
            # Case 1: No left child
            if not root.left:
                return root.right

            # Case 2: No right child
            if not root.right:
                return root.left

            # Case 3: Two children
            # Find inorder successor (smallest in right subtree)
            successor = root.right

            while successor.left:
                successor = successor.left

            # Replace current node's value
            root.val = successor.val

            # Delete the successor node
            root.right = self.deleteNode(root.right, successor.val)

        return root
