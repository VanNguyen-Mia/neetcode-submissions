# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        arr = []

        def sortBST(root):
            nonlocal arr
            if not root:
                return
            sortBST(root.left)
            arr.append(root.val)
            sortBST(root.right)

        sortBST(root)
        print(arr)
        for i in range(len(arr)):
            target = k - arr[i]
            if target in arr[i+1:]:
                print(target, i)
                return True
        return False
