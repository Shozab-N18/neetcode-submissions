class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda t: t[1])
        currPassengers = 0
        h = []
        for n, s, e in trips:
            while h and h[0][0] <= s:
                currPassengers -= heapq.heappop(h)[1]
            currPassengers += n
            if currPassengers > capacity:
                return False
            
            heapq.heappush(h, (e, n))
            
        return True
            
            