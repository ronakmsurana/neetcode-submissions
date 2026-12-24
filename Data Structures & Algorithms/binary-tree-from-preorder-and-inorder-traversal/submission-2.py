# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        map = dict()
        x = 0
        for i in inorder:
            map[i] = x
            x += 1
        pre_idx = 0
        def build(li,hi):
            nonlocal pre_idx
            if not preorder or li>hi: 
                # print(preorder,inorder,li,hi,"stop")
                return None
            val = preorder[pre_idx]
            pre_idx += 1
            index = map[val]
            root = TreeNode(val)
            # print(val,preorder,inorder,li,hi,index)
            # if len(preorder)>1 and li<=map.get(preorder[1],index)<index: 
            #     # print(val,"noo. ",preorder,inorder,li,hi,index,"--",val)
            root.left = build(li,index-1)
            # if len(preorder)>1 and hi>=map.get(preorder[1],index)>index: 
            #     # print(val,"hii. ",preorder,inorder,li,hi,index,"--",val)
            root.right = build(index+1,hi)
            return root
        return build(0, len(inorder)-1)