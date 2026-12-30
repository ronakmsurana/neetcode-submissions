class Solution:

  def foreignDictionary(self, words: List[str]) -> str:
    n = len(words)
    adj = [set() for _ in range(26)]
    nodes = list({ord(c) - 97 for word in words for c in word})
    inc = [0]*26
    for i in range(n - 1):
      x = words[i]
      y = words[i + 1]
      nx = len(x)
      ny = len(y)
      k = 0
      while k < min(nx, ny):
        if x[k] != y[k]:
          break
        k += 1
      if k == nx:
        continue
      if k == ny:
        return ""

      u = ord(x[k]) - 97
      v = ord(y[k]) - 97
      if v not in adj[u]:
        adj[u].add(v)
        inc[v] += 1
    res= []
    q = deque()
    for i in nodes:
        if inc[i] == 0:
            q.append(i)
    while q:
        x = q.popleft()
        res.append(chr(x+97))
        for i in adj[x]:
            inc[i] -= 1
            if inc[i] == 0:
                q.append(i)
    if len(res)!= len(nodes): res=[]
    return "".join(res)
