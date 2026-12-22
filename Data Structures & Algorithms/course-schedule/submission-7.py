class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if len(prerequisites) == 0:
            return True
        graph = {i:[] for i in range(numCourses)}

        for course, preReq in prerequisites:
            graph[course].append(preReq)
        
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