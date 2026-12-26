"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        d = {}
        v = set()
        d[1] = Node(1)
        def dfs(node):
            if node.val in v:
                return
            newNode = d[node.val]
            v.add(node.val)
            # print(node.val,newNode.val)
            for i in node.neighbors:
                if not (temp:=d.get(i.val)):
                    temp = Node(i.val)
                    d[i.val] = temp
                newNode.neighbors.append(temp)
                dfs(i)
            if newNode.val == 1:
                return newNode
        return dfs(node)
