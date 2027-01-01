class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i:[] for i in range(numCourses)}

        for course, pre in prerequisites:
            graph[course].append(pre)
        
        def dfs(course, visited):
            if course in visited:
                return False

            if graph[course] == []:
                return True
            
            visited.add(course)
            for req in graph[course]:
                if not dfs(req, visited): return False
            # visited.remove(course)
            graph[course] = [] # Since can be completed, set to [] to save computation
            return True
        
        for course in range(numCourses):
            if not dfs(course, set()):
                return False
        
        return True
            