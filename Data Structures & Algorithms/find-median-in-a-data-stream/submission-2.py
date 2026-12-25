import heapq
class MedianFinder:

    def __init__(self):
        self.minn = 0
        self.maxn = 0
        self.minheap = []
        self.maxheap = []
        self.median = 0

    def addNum(self, num: int) -> None:
        if not self.minheap:
            self.minheap.append(num)
            self.minn += 1
        elif not self.maxheap:
            if num > self.minheap[0]:
                heapq.heappush(self.minheap,num)
                num = heapq.heappop(self.minheap)
            self.maxheap.append(num)
            self.maxn += 1
        else:
            if self.minn == self.maxn:
                if num < self.maxheap[0]:
                    heapq.heappush_max(self.maxheap,num)
                    num = heapq.heappop_max(self.maxheap)
                heapq.heappush(self.minheap,num)
                self.minn += 1
            else:
                if num > self.minheap[0]:
                    heapq.heappush(self.minheap,num)
                    num = heapq.heappop(self.minheap)
                heapq.heappush_max(self.maxheap,num)
                self.maxn += 1
    def findMedian(self) -> float:
        if self.minn == self.maxn:
            return (self.minheap[0] + self.maxheap[0])/2
        else:
            return self.minheap[0]
        
        