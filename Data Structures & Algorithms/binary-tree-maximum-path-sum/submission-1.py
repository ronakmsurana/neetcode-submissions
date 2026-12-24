# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = -1000
        def depth(root):
            if not root: return 0
            nonlocal res
            res = max(res,root.val)
            ld = depth(root.left) + root.val
            rd = depth(root.right) + root.val

            res = max(res,ld,rd,ld+rd-root.val)
            return max(ld,rd,root.val)
        depth(root)
        return res