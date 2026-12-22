class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for num in nums:
            freqMap[num] = freqMap.get(num, 0) + 1
        
        minHeap = []
        for num, cnt in freqMap.items():
            heapq.heappush(minHeap, (cnt, num))

            if len(minHeap) > k:
                heapq.heappop(minHeap)
        return [num for _, num in minHeap]
        