# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def closestValue(self, root: Optional[TreeNode], target: float) -> int:
        res = 10*9
        min_diff = 10**9
        queue = deque()

        if root:
            queue.append(root)
        while len(queue) > 0:
            for i in range(len(queue)):
                cur = queue.popleft()
                tmp = abs(cur.val - target)

                if tmp < min_diff:
                    min_diff = tmp
                    res = cur.val
                if tmp == min_diff and cur.val < res:
                    res = cur.val
                
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right)
        
        return res


