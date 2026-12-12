class MedianFinder:

    #maintain one maxHeap one meanHeap, add becomes O(log(n)) and query remains O(1), remove also becomes O(log(n))
    def __init__(self):
        self.small, self.large = [], []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -1 * num)

        ##check if small <= large, one just added is bigger than the large
        if self.small and self.large and (-1 * self.small[0]) > self.large[0]:
            val = heapq.heappop(self.small) * -1
            heapq.heappush(self.large, val) 
        
        #both should be around the same size
        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop(self.small) * -1
            heapq.heappush(self.large, val) 
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, val * -1) 

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        else:
            small_val = -1 * self.small[0]
            return small_val + (self.large[0] - small_val) / 2
        
        