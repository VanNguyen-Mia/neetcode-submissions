# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_dim = 0

        def findDepth(root):
            nonlocal max_dim

            if not root:
                return 0

            left_height = findDepth(root.left)
            right_height = findDepth(root.right)

            dim = left_height + right_height
            max_dim = max(dim, max_dim)

            max_depth = max(left_height, right_height)

            return 1 + max_depth

        findDepth(root) 

        return max_dim


        