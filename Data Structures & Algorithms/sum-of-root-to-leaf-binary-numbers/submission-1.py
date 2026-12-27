# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:
        def dfs(node, value):
            if not node:
                return 0
            value = value * 2 + node.val
            if not node.left and not node.right:
                return value
            left = dfs(node.left, value)
            right = dfs(node.right, value)
            return left + right

        return dfs(root, 0)
            
            
