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
        def dfs(node):
            if node.val in d:
                return d[node.val]
            newNode = Node(node.val)
            d[node.val] = newNode
            # print(node.val,newNode.val)
            for i in node.neighbors:
                newNode.neighbors.append(dfs(i))
            return newNode
        return dfs(node)
