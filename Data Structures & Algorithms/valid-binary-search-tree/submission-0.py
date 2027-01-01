# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node):
            if not node.left or not node.right:
                return True
            
            if node.left.val > node.val or node.right.val < node.val:
                return False
            
            return valid(node.left) and valid(node.right)
        return valid(root)