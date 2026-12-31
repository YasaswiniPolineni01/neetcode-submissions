# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.max_sum = float('-inf')

        def dfs(node):

            if not node:
                return 0

            # Get maximum contribution from left and right
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Maximum path passing through current node
            current_sum = node.val + left + right

            # Update global maximum
            self.max_sum = max(self.max_sum, current_sum)

            # Return maximum single-branch path to parent
            return node.val + max(left, right)

        dfs(root)

        return self.max_sum
        