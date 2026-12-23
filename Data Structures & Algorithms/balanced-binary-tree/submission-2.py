# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> (int,bool):
        if not root:
            return 0,True
        hr, fr = self.maxDepth(root.right)
        hl, fl = self.maxDepth(root.left)
        f = abs(hr - hl)<=1
        return 1 + max(hr,hl), f and fr and fl
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return (not root) or self.maxDepth(root)[1]