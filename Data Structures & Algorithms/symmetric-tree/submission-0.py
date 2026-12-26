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

        queue = deque()
        queue.append(root)

        while len(queue) > 0:
            arr = []
            for _ in range(len(queue)):
                cur = queue.popleft()
                if not cur.left:
                    arr.append(101)
                if cur.left:
                    queue.append(cur.left)
                    arr.append(cur.left.val)
                if not cur.right:
                    arr.append(101)
                if cur.right:
                    queue.append(cur.right)
                    arr.append(cur.right.val)

            n = len(arr)
            print("arr:", arr)
            if n % 2 != 0:
                print(1)
                return False
            for i in range(0, n//2):
                if arr[i] != arr[n-1-i]:
                    print(i)
                    return False
        
        return True

