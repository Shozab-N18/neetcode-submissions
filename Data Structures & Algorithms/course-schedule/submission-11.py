class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i:[] for i in range(numCourses)}
        
        for a, b in prerequisites:
            graph[a].append(b)
        
        visited = set()
        def dfs(node):
            if node in visited:
                return False
            
            if graph[node] == []:
                return True
            
            visited.add(node)
            for nei in graph[node]:
                if not dfs(nei):
                    return False
            visited.remove(node)
            graph[node] = []
            return True
            
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True
        