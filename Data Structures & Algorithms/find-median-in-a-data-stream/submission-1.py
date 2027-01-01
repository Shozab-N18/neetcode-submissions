class MedianFinder:
    def __init__(self):
        self.maxHeap = [] # First half
        self.minHeap = [] # Second half
        self.count = 0
    
    def addNum(self, num: int) -> None:
        if self.count == 0:
            heapq.heappush(self.maxHeap, -num)
        elif self.count == 1:
            heapq.heappush(self.minHeap, num)
        
        self.count += 1
        if self.count <= 2:
            return

        if num > self.maxHeap[0] and num < self.minHeap[0]:
            heapq.heappush(self.maxHeap, -num)
        
        # Move smaller items than num to first half
        while self.minHeap and num > self.minHeap[0]:
            val = self.minHeap[0]
            heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -val)

        # Add num to second half
        heapq.heappush(self.minHeap, num)
        
    def findMedian(self) -> float:
        if self.count % 2 == 0:
            return (-self.maxHeap[0] + self.minHeap[0]) / 2
        else:
            return -self.maxHeap[0]
        