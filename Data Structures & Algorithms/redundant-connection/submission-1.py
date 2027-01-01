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
        
        for node in range(n, 0, -1):
            for nei in list(graph[node]): 
                graph[node].remove(nei) # remove edge and check cycle is gone
                graph[nei].remove(node)
                seen = set()
                if dfs(1, -1) and len(seen) == n: return edges[node - 1]
                graph[node].add(nei) # backtrack
                graph[nei].add(node)
        
        return []
