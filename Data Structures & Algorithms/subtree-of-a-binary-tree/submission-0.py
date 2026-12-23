# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        s = ((p and q) and p.val == q.val)
        return (s and self.isSameTree(p.right,q.right) and self.isSameTree(p.left,q.left)) or (not p) and (not q)
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        return self.isSameTree(root,subRoot) or (root.right != None and self.isSubtree(root.right,subRoot)) or (root.left != None and self.isSubtree(root.left,subRoot))