class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        if not self.maxHeap:
            self.maxHeap.append(num)
        else:
            if num > self.maxHeap[0]:
                heapq.heappush(self.minHeap, num)
            else:
                heapq.heappush_max(self.maxHeap, num)
        if len(self.maxHeap) - len(self.minHeap) > 1:
            heapq.heappush(self.minHeap, heapq.heappop_max(self.maxHeap))
        if len(self.minHeap) - len(self.maxHeap) > 1:
            heapq.heappush_max(self.maxHeap, heapq.heappop(self.minHeap))

    def findMedian(self) -> float:
        if len(self.maxHeap) > len(self.minHeap):
            return self.maxHeap[0]
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        else: 
            return (self.maxHeap[0] + self.minHeap[0]) / 2
        