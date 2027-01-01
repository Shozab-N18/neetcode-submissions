class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        fMap = [0] * 26

        for t in tasks:
            fMap[ord(t) - ord('A')] += 1
        
        maxH = [-cnt for cnt in fMap]
        heapq.heapify(maxH)

        q = deque()
        time = 0

        while maxH or q:
            time += 1

            if maxH:
                newCnt = 1 + heapq.heappop(maxH)
                if newCnt != 0:
                    q.append((newCnt, time + n))
            
            if q and q[0][1] == time:
                heapq.heappush(q.popleft()[0])
        return time