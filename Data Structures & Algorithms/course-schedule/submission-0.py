class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i:[] for i in range(numCourses)}

        for course, pre in prerequisites:
            preMap.get(course, []).append(pre)
        
        visited = set()
        def dfs(course):
            if course in visited:
                return False

            if preMap[course] == []:
                return True
            
            visited.add(course)
            for req in preMap[course]:
                if not dfs(req): return False
            visited.remove(course)
            preMap[course] = [] # Since can be completed, set to [] to save computation
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True
            