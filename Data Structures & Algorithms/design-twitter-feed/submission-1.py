class Twitter:
    RECENT_TWEET_COUNT = 10
    def __init__(self) -> None:
        self.time = 0
        self.userPostMap = {} # userId -> [(time, tweetIds)]
        self.connections = {} # followerId -> set(followeeIds)
    
    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.userPostMap:
            self.userPostMap[userId] = []
        self.userPostMap[userId].append((self.time, tweetId))
        self.time += 1
            
    def getNewsFeed(self, userId: int) -> List[int]:
        maxHeap = []

        followees = set(self.connections.get(userId, set()))
        followees.add(userId)

        for followeeId in followees:
            tweets = self.userPostMap.get(followeeId)
            if tweets:
                index = len(tweets) - 1
                t, tweetId = tweets[index]
                heapq.heappush(maxHeap, (-t, tweetId, followeeId, index))

        res = []
        while maxHeap and len(res) < self.RECENT_TWEET_COUNT:
            time, tweetId, followeeId, index = heapq.heappop(maxHeap)
            res.append(tweetId)

            if index > 0:
                newTime, newTweetId = self.userPostMap[followeeId][index - 1]
                heapq.heappush(maxHeap, (-newTime, newTweetId, followeeId, index - 1))

        return res
    
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.connections:
            self.connections[followerId] = set()
        self.connections[followerId].add(followeeId)
    
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.connections:
            self.connections[followerId].remove(followeeId)
            if len(self.connections[followerId]) == 0:
                del self.connections[followerId]

    