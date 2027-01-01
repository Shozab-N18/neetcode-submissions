# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def findNode(node, target):
            if not node or not target:
                return None
            
            if node.val == target.val:
                return node
            
            left = findNode(node.left, target)
            if left: return left

            right = findNode(node.right, target)
            if right: return right

        node = findNode(root, subRoot)

        def dfs(p, q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            if p.val != q.val:
                return False

            return dfs(p.left, q.left) and dfs(p.right, q.right)

        return dfs(node, subRoot)