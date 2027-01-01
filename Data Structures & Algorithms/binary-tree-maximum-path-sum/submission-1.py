# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return float('-inf')
        
        a, b = self.maxPathSum(root.left), self.maxPathSum(root.right)
        return max(a, b, a + b + root.val, root.val)