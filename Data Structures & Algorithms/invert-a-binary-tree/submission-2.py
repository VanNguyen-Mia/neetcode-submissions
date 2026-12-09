# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # Approach 3: Iterative DFS
        if not root:
            return None
        
        stack = [root]
        while stack:
            node = stack.pop()
            node.left, node.right = node.right, node.left

            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        
        return root

# Approach 2: Depth-first search
        # if not root:
        #     return None
        
        # root.left, root.right = root.right, root.left
        # self.invertTree(root.left)
        # self.invertTree(root.right)

        # return root

# Approach 1: Breadth-first search
        # queue = deque()
        # if root:
        #     queue.append(root)
        # while len(queue) > 0:
        #     for i in range(len(queue)):
        #         cur = queue.popleft()

        #         dummy = cur.left
        #         cur.left = cur.right
        #         cur.right = dummy

        #         if cur.left:
        #             queue.append(cur.left)
        #         if cur.right:
        #             queue.append(cur.right)
        # return root