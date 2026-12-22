# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # dfs(i, maxVal) = good + left + right
        
        def dfs(node, maxVal):
            if not node:
                return 0
            
            good = 1 if node.val >= maxVal else 0
            
            maxVal = max(maxVal, node.val)
            left, right = dfs(node.left, maxVal), dfs(node.right, maxVal)

            return good + left + right
        return dfs(root, root.val)