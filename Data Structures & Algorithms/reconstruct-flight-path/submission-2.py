class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        air = {}
        for i,j in tickets:
            if i not in air:
                air[i] = []
            heapq.heappush(air[i],j)
        s = ['JFK']
        path = []
        while s:
            x = s[-1]
            if not air.get(x):
                path.append(s.pop())
                continue
            s.append(heapq.heappop(air[x]))
        return path[::-1]


        
