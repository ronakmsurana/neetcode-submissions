class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        map = dict()
        for i in tasks:
            map.setdefault(i,0)
            map[i] += 1
        mapi = dict()
        i = max(map.values())
        mapi = sum(1 for x in map.keys() if map[x] == i)
        return max(n*(i-1)+i+mapi-1 ,len(tasks))