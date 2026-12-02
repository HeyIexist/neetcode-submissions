class Twitter:

    def __init__(self):
        self.followMap = {}
        self.tweetMap = {}
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.counter -= 1
        if userId not in self.tweetMap:
            self.tweetMap[userId] = [(self.counter, tweetId)]
        else:
            self.tweetMap[userId].append((self.counter, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        newsfeed = []
        heap = []
        if userId in self.tweetMap:
            for tweetpair in self.tweetMap[userId]:
                heapq.heappush(heap, tweetpair)
        if userId in self.followMap:
            for followee in self.followMap[userId]:
                for tweetpair in self.tweetMap[followee]:
                    heapq.heappush(heap,tweetpair)
        while heap and len(newsfeed) < 10:
            newsfeed.append(heapq.heappop(heap)[1])
        return newsfeed
    def follow(self, followerId: int, followeeId: int) -> None:

        if followerId not in self.followMap:
            self.followMap[followerId] = {followeeId}
        else:
            self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followMap:
            self.followMap[followerId].discard(followeeId)
