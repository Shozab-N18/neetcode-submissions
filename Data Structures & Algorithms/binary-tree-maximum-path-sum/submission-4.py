# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return 0
            
            left, right = dfs(node.left), dfs(node.right)
            
            maxSum = 0
            if left:
                maxSum = max(maxSum, left + node.val, left)
            if right:
                maxSum = max(maxSum, right + node.val, right) 
            if left and right:
                maxSum = max(maxSum, right + left + node.val)
            return max(maxSum, node.val) 
        
        return dfs(root)