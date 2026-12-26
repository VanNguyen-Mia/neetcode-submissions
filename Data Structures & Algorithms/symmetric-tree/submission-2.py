# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root.left and not root.right:
            return True
        
        leftTree = []
        rightTree = []

        def dfs(root, tree, branch):
            if not root:
                tree.append(None)
                return 
                
            tree.append(root.val)
            if branch == "left":
                dfs(root.left, tree, "left")
                dfs(root.right, tree, "left")
            if branch == "right":
                dfs(root.right, tree, "right")
                dfs(root.left, tree, "right")
            return tree
        
        leftTree = dfs(root.left, leftTree, "left")
        rightTree = dfs(root.right, rightTree, "right")

        return leftTree == rightTree

# Approach 1: BFS --> time: O(n), space: O(n)
        # if not root.left and not root.right:
        #     return True

        # queue = deque()
        # queue.append(root)

        # while len(queue) > 0:
        #     arr = []
        #     for _ in range(len(queue)):
        #         cur = queue.popleft()
        #         if not cur.left:
        #             arr.append(101)
        #         if cur.left:
        #             queue.append(cur.left)
        #             arr.append(cur.left.val)
        #         if not cur.right:
        #             arr.append(101)
        #         if cur.right:
        #             queue.append(cur.right)
        #             arr.append(cur.right.val)

        #     n = len(arr)
        #     if n % 2 != 0:
        #         return False
        #     for i in range(0, n//2):
        #         if arr[i] != arr[n-1-i]:
        #             return False
        
        # return True

