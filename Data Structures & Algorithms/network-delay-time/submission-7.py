class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        if not times or n <= 0 or k <= 0:
            return 0
        
        graph = {i:[] for i in range(n + 1)}

        for u, v, w in times:
            graph[u].append((v, w))
        
        heap = [(k, 0)]
        seen = set()
        time = 0

        while heap and len(seen) != n:
            node, w = heapq.heappop(heap)
            seen.add(node)

            time += w

            for nei, w in graph[node]:
                if nei not in seen:
                    heapq.heappush(heap, (nei, w))
        
        return time if len(seen) == n else -1