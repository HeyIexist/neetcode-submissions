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
        newsfeed = []
        self.followMap[userId].add(userId)
        for followee in self.followMap[userId]:
            if followee in self.tweetMap:
                index = len(self.tweetMap[followee]) - 1
                count, tweetid = self.tweetMap[followee][index]

                heap.append([count, tweetid, followee, index - 1])
        heapq.heapify(heap)

        while heap and len(newsfeed) < 10:
            count, tweetid, followee, index = heapq.heappop(heap)
            newsfeed.append(tweetid)
            if index >= 0:
                count, tweetid = self.tweetMap[followee][index]
            
                heapq.heappush(heap, [count, tweetid, followee, index - 1])
        return newsfeed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)        
