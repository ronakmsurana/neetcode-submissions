# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val
        def depth(root):
            if not root: return 0
            nonlocal res
            ld = max(depth(root.left),0)
            rd = max(depth(root.right),0)

            res = max(res,ld+rd+root.val)
            return max(ld,rd)+root.val
        depth(root)
        return res