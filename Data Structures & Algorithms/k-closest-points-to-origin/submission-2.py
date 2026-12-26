class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
            h = []

            for point in points:
                x, y = point
                dist = x ** 2 + y ** 2
                heapq.heappush(h, (-dist, point))
                
                if len(h) > k:
                    heapq.heappop(h)
            
            return [point for _, point in h]