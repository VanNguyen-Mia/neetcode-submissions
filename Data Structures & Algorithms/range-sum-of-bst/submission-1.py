# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        res = 0
        queue = deque()
        if root:
            queue.append(root)
        while len(queue) > 0:
            cur = queue.popleft()
            if low <= cur.val <= high:
                res += cur.val
            
            if cur.left:
                queue.append(cur.left)
            if cur.right:
                queue.append(cur.right)
        return res



# Approach 1: DFS --> space: O(h), time: O(n) 
        # total = 0 

        # def dfs(root, low, high):
        #     nonlocal total

        #     if not root:
        #         return total
            
        #     if low <= root.val <= high:
        #         total += root.val
        #     dfs(root.left, low, high)
        #     dfs(root.right, low, high)
        #     return total
        
        # total = dfs(root, low, high)
        # return total

            
        