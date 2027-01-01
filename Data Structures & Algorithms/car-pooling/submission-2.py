class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips = sorted([(s, e, n) for (n, s, e) in trips])
        currPassengers = 0
        h = []
        for i in range(len(trips)):
            s, e, n = trips[i]
            if i > 0 and s < trips[i - 1][1] and currPassengers + n > capacity:
                return False
            
            if h: 
                t, passengers = heapq.heappop(h)
                if t >= s:
                    currPassengers -= passengers
            heapq.heappush(h, (s, n))
            currPassengers += n
        return True
            
            