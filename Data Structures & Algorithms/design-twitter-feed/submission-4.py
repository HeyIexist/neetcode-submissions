class Twitter:

    def __init__(self):
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.count, tweetId))
        self.count-=1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        result = []
        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1
                count, tweetid = self.tweetMap[followeeId][index]
                heap.append([count, tweetid, index-1, followeeId])
        heapq.heapify(heap)

        while heap and len(result) < 10:
            count, tweetid, index, followeeId = heapq.heappop(heap)
            result.append(tweetid)
            if index >= 0:
                count, tweetid = self.tweetMap[followeeId][index]
                heapq.heappush(heap, [count, tweetid, index - 1, followeeId])
        return result
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        self.followMap[followerId].discard(followeeId)
