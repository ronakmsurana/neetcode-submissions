class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def com(a,b):
            return sum(wordList[a][i] != wordList[b][i] for i in range(len(wordList[a])))
        if endWord not in wordList:
            return 0
        wordList = [beginWord] + wordList
        wordList = list(set(wordList))
        n = len(wordList)
        adj = [[] for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                if com(i,j) == 1:
                    adj[i].append(j)
                    adj[j].append(i)
        # print(wordList,adj)
        dis = [0]*n
        q = deque([wordList.index(beginWord)])
        dis[wordList.index(beginWord)] = 1
        t = wordList.index(endWord)
        while(q):
            x = q.popleft()
            if x == t:
                return dis[t]
            for i in adj[x]:
                if not dis[i]:
                    q.append(i)
                    dis[i] = 1 + dis[x]
        return 0