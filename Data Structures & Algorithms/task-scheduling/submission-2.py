class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqMap = {}
        for t in tasks:
            freqMap[t] = 1 + freqMap.get(t, 0)
        heap = [(-v, k) for k, v in freqMap.items()] # maxHeap to get most freq char
        q = deque([]) # [(char, time)]
        heapq.heapify(heap)

        time = 0
        while q or heap:
            time += 1
            
            if heap:
                freq, char = heapq.heappop(heap)
                if freq + 1 != 0:
                    q.append((char, time + n, freq))
            
            if q and q[0][1] == time:
                c, time, freq = q.popleft()
                freq += 1
                if freq != 0:
                    heapq.heappush(heap, (freq, c))
        
        return time