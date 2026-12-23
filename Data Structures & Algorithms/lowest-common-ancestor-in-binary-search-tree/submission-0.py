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
        l = self.ancLists(root.left,p,q,pl[:],ql[:],found_p,found_q)
        r = self.ancLists(root.right,p,q,pl[:],ql[:],found_p,found_q)
        pl = l[0] if l[2] == 1 else r[0]
        ql = l[1] if l[3] == 1 else r[1] 
        found_p = l[2] or r[2] or found_p
        found_q = l[3] or r[3] or found_q
        # print(*(i.val for i in l[0]),sep=" ")
        # print(*(i.val for i in l[1]),sep=" ")
        # print(*(i.val for i in r[0]),sep=" ")
        # print(*(i.val for i in r[1]),sep=" ")
        # print(l[2:],r[2:],"hiii\n")
        return pl,ql,found_p,found_q
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pl,ql,a,b =  self.ancLists(root,p,q,[],[],0,0)
        i = 0
        common = root
        while i<min(len(pl),len(ql)) and pl[i] == ql[i]:
            common = pl[i]
            i += 1
        return common
        
