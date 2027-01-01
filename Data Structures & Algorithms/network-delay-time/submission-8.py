class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        if not times or n <= 0 or k <= 0:
            return 0
        
        graph = {i:[] for i in range(n + 1)}

        for u, v, w in times:
            graph[u].append((v, w))
        
        heap = [(0, k)]
        seen = set()
        time = 0

        while heap and len(seen) != n:
            currTime, node = heapq.heappop(heap)
            
            
            seen.add(node)
            time = currTime
            for nei, w in graph[node]:
                if nei not in seen:
                    heapq.heappush(heap, (currTime + w, nei))
        
        return time if len(seen) == n else -1