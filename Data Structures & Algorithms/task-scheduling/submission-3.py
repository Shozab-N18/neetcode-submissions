class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqMap = {}
        for t in tasks:
            freqMap[t] = 1 + freqMap.get(t, 0)
        heap = [-v for v in freqMap.values()] # maxHeap to get most freq char
        q = deque([]) # [(time, freq)]
        heapq.heapify(heap)

        time = 0
        while q or heap:
            time += 1
            
            if heap:
                freq = heapq.heappop(heap) + 1
                if freq:
                    q.append((time + n, freq))
            
            if q and q[0][0] == time:
                time, freq = q.popleft()
                heapq.heappush(heap, freq)
        
        return time