class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for num in nums:
            freqMap[num] = freqMap.get(num, 0) + 1
        
        maxHeap = [(-cnt, num) for num, cnt in freqMap.items()]
        heapq.heapify(maxHeap)
        
        res = []
        for i in range(0, k):
            res.append(heapq.heappop(maxHeap)[1])
        return res