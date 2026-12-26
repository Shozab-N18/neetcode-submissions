class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        fMap = {}

        for t in tasks:
            fMap[t] = fMap.get(t, 0) + 1
        
        heap = [-v for v in fMap.values()]
        q = deque([]) # time, freq
        time = 0
        heapq.heapify(heap)

        while heap or q:
            time += 1

            # pick most freq task
            if heap:
                freq = heapq.heappop(heap) + 1
                if freq < 0:
                    q.append((time + n, freq))
            
            if q and q[0][0] == time:
                time, freq = q.popleft()
                heapq.heappush(heap, freq)

        return time