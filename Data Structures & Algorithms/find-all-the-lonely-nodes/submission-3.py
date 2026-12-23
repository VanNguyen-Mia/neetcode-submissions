# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getLonelyNodes(self, root: Optional[TreeNode]) -> List[int]:
        # Approach 2: BFS
        queue = deque()
        res = []
        if root:
            queue.append(root)
        
        while len(queue) > 0:
            for _ in range(len(queue)):
                cur = queue.popleft()

                if cur.left and not cur.right:
                    res.append(cur.left.val)
                if cur.right and not cur.left:
                    res.append(cur.right.val)

                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right)
        
        return res
                


# Approach 1: DFS -- constraints: 1000 times of recursion
        res = []

        def dfs(root):
            if not root.left and not root.right:
                return
            
            if root.left and not root.right:
                res.append(root.left.val)
            if root.right and not root.left:
                res.append(root.right.val)
            
            dfs(root.left)
            dfs(root.right)
        
        dfs(root)
        return res
