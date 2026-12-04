class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = {}
        self.following = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.time, tweetId))


    def getNewsFeed(self, userId: int) -> List[int]:
        maxheap= []
        group = set([userId])

        if userId in self.following:
            for x in self.following[userId]:
                group.add(x)
        
        for x in group:
            if x in self.tweets:
                for time, tweet in self.tweets[x]:
                    heapq.heappush(maxheap, (-time, tweet))

        res = []
        count = 0
        while count < 10 and maxheap:
            count += 1
            time, tweet = heapq.heappop(maxheap)
            res.append(tweet)
        
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        self.following[followerId].add(followeeId)
            

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)
        
