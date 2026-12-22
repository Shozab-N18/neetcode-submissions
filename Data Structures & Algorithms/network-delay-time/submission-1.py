class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {i: [] for i in range(1, n + 1)}

        for u, v, w in times:
            graph[u].append((v, w))
        
        # Track best known distance to node
        dist = {node: float("inf") for node in range(1, n + 1)}

        def dfs(node, time):
            # prune if we already found a better path
            if time >= dist[node]:
                return
            
            dist[node] = time
            for nei, w in graph[node]:
                dfs(nei, time + w)
        
        dfs(k, 0)
        
        res = 0
        for node in range(1, n + 1):
            if dist[node] == float('inf'):
                return -1
            res = max(res, dist[node])
        return res