# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.n = 0
        
        def dfs(node):
            if not node:
                return None
            
            left = dfs(node.left)
            self.n += 1

            if self.n == k:
                return node.val
            
            right = dfs(node.right)
            return left or right
        
        return dfs(root)
            
