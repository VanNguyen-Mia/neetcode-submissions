# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        arr = []
        queue = deque()
        if root:
            queue.append(root)
        while len(queue) > 0:
            for _ in range(len(queue)):
                cur = queue.popleft()
                arr.append(cur.val)
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right)
        arr.sort()
        res = 1000000
        for i in range(len(arr)-1):
            j = i + 1
            tmp = arr[j] - arr[i]
            if tmp < res:
                res = tmp
        return res



        
        

        

        