class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            first, second = -heapq.heappop(maxHeap), -heapq.heappop(maxHeap)

            if first > second:
                heapq.heappush(maxHeap, -(first - second))
        
        return -maxHeap[0] if len(maxHeap) else 0