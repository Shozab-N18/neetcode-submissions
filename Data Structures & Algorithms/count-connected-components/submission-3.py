class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i:[] for i in range(n)}

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        visited = set()

        def dfs(node, prev):
            if node in visited:
                return False
            
            visited.add(node)

            for nei in graph[node]:
                dfs(nei, node)
            
            return True

        components = 0
        for i in range(n):
            if i not in visited:
                dfs(i, -1)
                components += 1
        
        return components