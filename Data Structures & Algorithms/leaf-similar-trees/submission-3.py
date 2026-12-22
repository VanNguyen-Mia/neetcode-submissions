# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def dfs(root) -> list:
            if not root:
                return []

            if not root.left and not root.right:
                return [root.val]

            left = dfs(root.left)
            right = dfs(root.right)
            return left + right
        
        leaves1 = dfs(root1)
        leaves2 = dfs(root2)
        return leaves1 == leaves2
        
        
        # def dfs(root, leaves) -> list:
        #     if not root:
        #         return

        #     if not root.left and not root.right:
        #         leaves.append(root.val)

        #     dfs(root.left, leaves)
        #     dfs(root.right, leaves)

        # leaves1 = []
        # leaves2 = []
        # dfs(root1, leaves1)
        # dfs(root2, leaves2)

        # return leaves1 == leaves2



