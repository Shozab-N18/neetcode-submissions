"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        oldToCopy = {}

        def dfs(curr):
            if curr in oldToCopy:
                return 
            copy = Node(curr.val)
            oldToCopy[curr] = copy
            for nei in curr.neighbors:
                dfs(nei)
        
        dfs(node)

        for old, copy in oldToCopy.items():
            newNei = []
            for oldNei in old.neighbors:
                newNei.append(oldToCopy[oldNei])
            copy.neighbors = newNei
        
        return oldToCopy[node]