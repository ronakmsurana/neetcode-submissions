from typing import List


class Solution:

  def has_cycle_directed(self, adj, nodes):
    state = [0] * 26  # 0: unvisited, 1: visiting, 2: visited

    def dfs(u):
      state[u] = 1
      for v in adj[u]:
        if state[v] == 1:
          return True
        if state[v] == 0 and dfs(v):
          return True
      state[u] = 2
      return False

    for i in nodes:
      if state[i] == 0:
        if dfs(i):
          return True
    return False

  def foreignDictionary(self, words: List[str]) -> str:
    n = len(words)
    adj = [[] for _ in range(26)]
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
      adj[u].append(v)
      inc[v] += 1

    if self.has_cycle_directed(adj, nodes):
      return ""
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
    return "".join(res)
