# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxValue):
            if not node:
                return 0
            
            good = 1 if maxValue <= node.val else 0

            maxValue = max(maxValue, node.val)
            left = dfs(node.left, maxValue)
            right = dfs(node.right, maxValue)

            return good + left + right
        return dfs(root, root.val)