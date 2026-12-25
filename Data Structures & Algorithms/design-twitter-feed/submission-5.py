class Twitter:

    def __init__(self):
        self.follows = dict()
        self.tweets = []
        self.t = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append((userId,tweetId))
        self.t += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        k=10
        i = self.t - 1
        res = []
        while i>=0 and k>0:
            x = self.tweets[i]
            if x[0] in self.follows.get(userId,set()) or userId==x[0]:
                res.append(x[1]) 
                k -= 1
            i -= 1
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows.setdefault(followerId,set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows.setdefault(followerId,set()).discard(followeeId)
