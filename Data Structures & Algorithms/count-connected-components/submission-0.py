class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i:[] for i in range(n)}

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        visited = set()
        total = 0
        def dfs(i):
            if i in visited:
                return False
            
            visited.add(i)
            for j in graph[i]:
                dfs(j)
            
            return True
            
        for i in range(n):
            if dfs(i):
                total += 1
        
        return total
            