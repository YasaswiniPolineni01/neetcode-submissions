# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root):
        def validate(node, minimum, maximum):

            # Empty tree is valid
            if node is None:
                return True

            # Check whether node value is within range
            if node.val <= minimum or node.val >= maximum:
                return False

            # Check left and right subtrees
            return (validate(node.left, minimum, node.val) and
                    validate(node.right, node.val, maximum))

        return validate(root, float('-inf'), float('inf'))
        