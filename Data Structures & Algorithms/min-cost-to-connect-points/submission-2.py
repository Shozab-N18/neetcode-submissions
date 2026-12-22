class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        if not points:
            return 0
        
        graph = {tuple(point):[] for point in points}
        
        for i, (x1, y1) in enumerate(points):
            for j, (x2, y2) in enumerate(points):
                if i != j:
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    graph[(x1, y1)].append((x2, y2, dist))
                    graph[(x2, y2)].append((x1, y1, dist))
        
        heap = [(0, tuple(points[0]))] # (cost, (x, y))
        seen = set()

        totalCost = 0

        while heap and len(seen) != len(points):
            cost, point = heapq.heappop(heap)
            

            if point in seen:
                continue
            
            seen.add(point)
            totalCost += cost
            
            for x, y, dist in graph[point]:
                if (x, y) not in seen:
                    heapq.heappush(heap, (dist, (x, y)))
        return totalCost

