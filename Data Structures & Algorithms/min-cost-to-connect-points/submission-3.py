class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        if not points:
            return 0
        
        heap = [(0, 0)] # (cost, index)
        seen = set()

        totalCost = 0

        while heap and len(seen) != len(points):
            cost, i = heapq.heappop(heap)

            if i in seen:
                continue
            
            seen.add(i)
            totalCost += cost
            x1, y1 = points[i]
            for j in range(len(points)):
                if j not in seen and j != i:
                    x2, y2 = points[j]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    heapq.heappush(heap, (dist, j))
        return totalCost

