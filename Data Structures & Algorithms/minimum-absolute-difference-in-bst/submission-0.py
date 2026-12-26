# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        arr = []

        def sortBST(root):
            nonlocal arr
            if not root:
                return
            if root.left:
                sortBST(root.left)
            arr.append(root.val)
            if root.right:
                sortBST(root.right)
        
        sortBST(root)

        minDiff = 10**6
        for i in range(len(arr)-1):
            j = i + 1
            diff = arr[j] - arr[i]
            if diff < minDiff:
                minDiff = diff
        return minDiff
        
