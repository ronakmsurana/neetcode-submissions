# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        a = []
        x = deque([root])
        while x:
            cur = x.popleft()

            if cur:
                a.append(str(cur.val))
                x.append(cur.left)
                x.append(cur.right)
            else:
                a.append("a")
        return ",".join(a)
    # Decodes your encoded data to tree.
    from collections import deque
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data[0] == 'a':
            return None
        a = data.split(",")
        root = TreeNode(int(a[0]))
        q = deque([root])
        i = 1
        while q:
            curr = q.popleft()
            if a[i] != 'a':
                curr.left = TreeNode(int(a[i]))
                q.append(curr.left)
            i += 1
            if a[i] != 'a':
                curr.right = TreeNode(int(a[i]))
                q.append(curr.right)
            i += 1  
        return root
