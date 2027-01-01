class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i:[] for i in range(numCourses)}
        
        for a, b in prerequisites:
            graph[a].append(b)
        
        visited = set()
        def dfs(node):
            if node in visited:
                return False
            
            if len(graph) == len(visited):
                return True
            
            visited.add(node)
            for nei in graph[node]:
                if not dfs(nei):
                    return False
            return True
            
        return dfs(0)
        