# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return None
        
        left, right = self.maxPathSum(root.left), self.maxPathSum(root.right)
        if left is None and right is None:
            return root.val
        if left is None:
            return max(right, right + root.val, root.val)
        if right is None:
            return max(left, left + root.val, root.val)
        return max(left, right, left + right + root.val)