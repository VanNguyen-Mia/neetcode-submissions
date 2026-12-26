# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # Method 2: Iterative
        while root and root.val != val:
            root = root.left if val < root.val else root.right
        return root

# # Method 1: O(h) -- h: height
#         if not root:
#             return None

#         if val > root.val:
#             return self.searchBST(root.right, val)
#         elif val < root.val:
#             return self.searchBST(root.left, val)
#         else:
#             return root

