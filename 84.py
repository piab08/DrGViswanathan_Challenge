class Solution:
    def isValidBST(self, root):
        
        def validate(node, low, high):
            if not node:
                return True

            # Check whether current node is within valid range
            if not (low < node.val < high):
                return False

            # Left subtree: values must be smaller
            # Right subtree: values must be greater
            return (validate(node.left, low, node.val) and
                    validate(node.right, node.val, high))

        return validate(root, float('-inf'), float('inf'))
