# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxSum = float('-inf')

        def dfs(node):
            if not node:
                return 0
        
            left, right = max(dfs(node.left), 0), max(dfs(node.right), 0)
            
            # through node (split)
            self.maxSum = max(self.maxSum, node.val + right + left)
            
            # going up (no-split)
            return node.val + max(left, right)
        dfs(root)
        return self.maxSum