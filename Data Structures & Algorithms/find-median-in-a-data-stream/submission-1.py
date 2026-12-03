class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)
        self.nums.sort()

    def findMedian(self) -> float:
        length = len(self.nums)
        if len(self.nums) % 2 == 1:
            return self.nums[length//2]
        else:
            return (self.nums[length//2] + self.nums[(length//2)-1]) / 2
        