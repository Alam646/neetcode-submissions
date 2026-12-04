class Twitter:
    """
    Problem:
        Design a simplified version of Twitter where users can post tweets,
        follow or unfollow other users, and retrieve the 10 most recent tweet IDs
        in their news feed (ordered from most recent to least recent, including
        both their own tweets and tweets from users they follow).

    Pattern:
        Hash Map State Tracking + Local Max-Heap Top-K Merge.

    Intuition:
- Global Clock (`self.time`): Monotonically increments on every `postTweet`
          call so every tweet receives a unique, globally comparable timestamp.
- Tweet History Map (`self.tweets`): Maps each `userId` to a chronological
          list of `(timestamp, tweetId)` pairs, allowing O(1) appends on post.
- Follow Graph Map (`self.following`): Maps each `followerId` to a `set` of
          `followeeId`s, guaranteeing O(1) follow/unfollow operations, preventing
          duplicate follows, and allowing safe removal via `.discard()`.
- Author Deduplication (`group`): Merges `userId` and `self.following[userId]`
          into a single `set` before gathering tweets so self-follows never
          produce duplicate entries in the feed.
- Local Max-Heap (`maxheap`): Pushes `(-time, tweet)` tuples from every
          author in `group` so Python's Min-Heap surfaces the largest timestamps
          first, then pops up to 10 tweets (`while count < 10 and maxheap:`).

    Complexity:
- Time Complexity:
          - `postTweet`, `follow`, `unfollow`: O(1) average time via hash map
            and set operations.
          - `getNewsFeed`: O(F + T log T) — where `F` is the number of followees
            and `T` is the total number of tweets across `userId` and their
            followees (pushing all `T` tweets into the heap and popping up to 10).
- Space Complexity:
          - Overall Data Structure: O(U + E + N) — where `U` is unique users,
            `E` is total follow relationships, and `N` is total tweets stored.
          - `getNewsFeed` Auxiliary Space: O(F + T) — for the `group` set and
            local `maxheap`.
    """

    def __init__(self):
        # Global monotonic clock to order tweets chronologically across all users
        self.time = 0
        # Maps userId -> list of (timestamp, tweetId) tuples in chronological order
        self.tweets = {}
        # Maps followerId -> set of followeeIds (prevents duplicate follows)
        self.following = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        # Advance the global clock so this tweet gets a higher timestamp than all earlier ones
        self.time += 1
        # Initialize the user's tweet history list on their first post
        if userId not in self.tweets:
            self.tweets[userId] = []
        # Append the (timestamp, tweetId) pair to the user's history
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        # Local Max-Heap storing (-timestamp, tweetId) so the most recent tweets pop first
        maxheap = []
        # Collect all relevant authors: the user themselves plus everyone they follow
        group = set([userId])

        if userId in self.following:
            for x in self.following[userId]:
                group.add(x)

        # Gather candidate tweets from every author in the group into the Max-Heap
        for x in group:
            if x in self.tweets:
                for time, tweet in self.tweets[x]:
                    # Negate timestamp because Python's heapq is a Min-Heap by default
                    heapq.heappush(maxheap, (-time, tweet))

        # Extract up to the 10 most recent tweet IDs from the heap
        res = []
        count = 0
        while count < 10 and maxheap:
            count += 1
            time, tweet = heapq.heappop(maxheap)
            res.append(tweet)

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        # Initialize the follower's followee set if they haven't followed anyone yet
        if followerId not in self.following:
            self.following[followerId] = set()
        # Add followeeId (sets automatically ignore duplicates)
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # Guard against users who haven't followed anyone; discard safely ignores missing IDs
        if followerId in self.following:
            self.following[followerId].discard(followeeId)