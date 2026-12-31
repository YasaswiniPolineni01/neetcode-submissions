# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder, inorder):

        # Store inorder values and their indices
        inorder_map = {
            value: index for index, value in enumerate(inorder)
        }

        self.preIndex = 0

        def build(left, right):

            # Base case: no nodes
            if left > right:
                return None

            # First preorder element is the root
            root_value = preorder[self.preIndex]
            self.preIndex += 1

            root = TreeNode(root_value)

            # Find root position in inorder
            mid = inorder_map[root_value]

            # Build left subtree
            root.left = build(left, mid - 1)

            # Build right subtree
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
        