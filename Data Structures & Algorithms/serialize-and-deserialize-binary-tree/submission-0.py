# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Codec:

    # Serialize: Tree -> String
    def serialize(self, root):
        result = []

        def dfs(node):
            if node is None:
                result.append("N")
                return

            result.append(str(node.val))

            dfs(node.left)
            dfs(node.right)

        dfs(root)

        return ",".join(result)


    # Deserialize: String -> Tree
    def deserialize(self, data):

        values = data.split(",")
        self.index = 0

        def dfs():

            if values[self.index] == "N":
                self.index += 1
                return None

            node = TreeNode(int(values[self.index]))
            self.index += 1

            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()
