class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx_map = {val: i for i, val in enumerate(inorder)}
        pre_idx = 0

        def build(li: int, hi: int) -> Optional[TreeNode]:
            nonlocal pre_idx
            if li > hi:
                return None

            val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(val)
            mid = idx_map[val]

            root.left = build(li, mid - 1)
            root.right = build(mid + 1, hi)
            return root

        return build(0, len(inorder) - 1)