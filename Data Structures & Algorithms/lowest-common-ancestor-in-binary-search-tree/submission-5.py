# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def ancLists(self,root,p,q,pl,ql,found_p,found_q):
        if (found_p and found_q) or not root:
           return pl,ql,found_p,found_q
        if not found_p:
            pl.append(root)
        if root == p:
            found_p = 1
        if not found_q:
            ql.append(root)
        if root == q:
            found_q = 1
        if found_p and found_q:
            return pl,ql,found_p,found_q
        if p.val < root.val and q.val < root.val:
            return self.ancLists(root.left,p,q,pl,ql,found_p,found_q)
        elif p.val > root.val and q.val > root.val:
            return self.ancLists(root.right,p,q,pl,ql,found_p,found_q)
        else:
            return pl,ql,found_p,found_q
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pl,ql,a,b =  self.ancLists(root,p,q,[],[],0,0)
        i = 0
        common = root
        while i<min(len(pl),len(ql)) and pl[i] == ql[i]:
            common = pl[i]
            i += 1
        return common
        
