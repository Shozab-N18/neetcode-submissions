class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        if not edges:
            return []
        n = len(edges)

        graph = {i:set() for i in range(1, n + 1)}
        
        for a, b in edges:
            graph[a].add(b)
            graph[b].add(a)
        
        def dfs(node, prev):
            if node in seen:
                return False # cycle
            
            seen.add(node)
            for nei in graph[node]:
                if nei != prev and not dfs(nei, node):
                    return False
            return True
        
        for i in range(len(edges) - 1, -1, -1):
            a, b = edges[i]
            graph[a].remove(b) # remove edge and check cycle is gone
            graph[b].remove(a)
            seen = set()
            if dfs(1, -1) and len(seen) == n: return edges[i]
            graph[a].add(b) # backtrack
            graph[b].add(a)
        
        return []
