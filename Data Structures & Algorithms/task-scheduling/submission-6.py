class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        map = dict()
        for i in tasks:
            map.setdefault(i,0)
            map[i] += 1
        mapi = dict()
        for i in map.keys():
            mapi.setdefault(map[i],0)
            mapi[map[i]] += 1
        print(mapi)
        return max(max(n*(i-1)+i+mapi[i]-1 for i in mapi.keys()),len(tasks))