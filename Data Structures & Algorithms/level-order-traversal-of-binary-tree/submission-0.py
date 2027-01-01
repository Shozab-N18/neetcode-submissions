# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        q = deque([(root, 0)])

        while q:
            node, depth = q.popleft()

            if not node:
                continue
            print(res, depth)
            if depth == len(res):
                res.append([])
            
            res[depth].append(node.val)

            q.append((node.left, depth + 1))
            q.append((node.right, depth + 1))
        
        return res