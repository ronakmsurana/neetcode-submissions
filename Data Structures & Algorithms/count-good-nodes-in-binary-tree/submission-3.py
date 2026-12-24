# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        res = 0
        def dfs(root,maxi):
            nonlocal res
            if root.val >= maxi:
                res += 1
            if root.right: dfs(root.right,max(maxi,root.val))
            if root.left: dfs(root.left,max(maxi,root.val))
        dfs(root,-101)
        return res