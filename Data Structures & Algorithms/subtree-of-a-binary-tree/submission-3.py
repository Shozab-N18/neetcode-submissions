# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(node, target):
            if not node and not target:
                return True
            
            if not node or not target:
                return False
            
            return dfs(node.left, target.left) and dfs(node.right, target.right)

        def find(node, target):
            if not node:
                return False
            
            if dfs(node, target):
                return True
            
            return find(node.left, target) or find(node.right, target)
        return find(root, subRoot)