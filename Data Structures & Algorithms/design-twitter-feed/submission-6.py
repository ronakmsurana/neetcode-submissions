import heapq
from collections import defaultdict

class Twitter:
    def __init__(self):
        self.t = 0
        self.follows = defaultdict(set)
        self.tweets = defaultdict(list)  # userId -> [(timestamp, tweetId), ...]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.t, tweetId))
        self.t -= 1  # decrement so heapq acts as a max-heap

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        heap = []

        # temporarily include userId's own tweets
        users = self.follows[userId] | {userId}
        for u in users:
            if self.tweets[u]:
                idx = len(self.tweets[u]) - 1
                time, tid = self.tweets[u][idx]
                heap.append((time, tid, u, idx - 1))

        heapq.heapify(heap)
        while heap and len(res) < 10:
            time, tid, u, next_idx = heapq.heappop(heap)
            res.append(tid)
            if next_idx >= 0:
                nt, ntid = self.tweets[u][next_idx]
                heapq.heappush(heap, (nt, ntid, u, next_idx - 1))

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)