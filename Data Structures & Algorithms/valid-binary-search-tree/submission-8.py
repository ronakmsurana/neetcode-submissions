# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def check(root):
            cur = root.val
            cr,maxr,minr = check(root.right) if root.right else (True,cur,cur)
            cl,maxl,minl = check(root.left) if root.left else (True,cur,cur)
            if not cr or root.right and minr <= cur:
                return False,0,0
            if not cl or root.left and maxl >= cur:
                return False,0,0
            return True,max(maxr,maxl),min(minr,minl)
        return check(root)[0]