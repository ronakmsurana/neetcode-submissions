# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def maxDepth(root: Optional[TreeNode]) -> (int,int):
            if not root:
                return (0,0)
            rdi, rh = maxDepth(root.right)
            ldi, lh = maxDepth(root.left)
            return max(rdi,ldi,rh+lh),1+max(rh,lh)
        return maxDepth(root)[0]