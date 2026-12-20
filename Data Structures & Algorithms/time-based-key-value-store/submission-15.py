class TimeMap:

    def __init__(self):
        self.vals = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.vals.setdefault(key,[]).append((value,timestamp))

    def get(self, key: str, timestamp: int) -> str:
        times = self.vals.get(key,"")
        if times == "":
            return times
        n = len(times)
        l=0
        r=n-1
        if timestamp < times[l][1]:
            return ""
        if timestamp > times[r][1]:
            return times[r][0]
        m = 0
        while l<=r:
            m = (l+r)//2
            b = times[m][1]
            if timestamp == b:
                return times[m][0]
            if timestamp < b:
                r = m - 1
            else:
                l = m + 1
        return times[l-1][0]