# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        left_height = self.maxDepth(root.left)
        right_height = self.maxDepth(root.right)
        max_depth = 1 + max(left_height, right_height)
        return max_depth


# Approach 3: 
        # res = 0
        # stack = [[root, 1]]

        # while stack:
        #     node, depth = stack.pop()
        #     if node:
        #         res = max(res, depth)
        #         stack.append([node.right, depth+1])
        #         stack.append([node.left, depth+1])
        #         depth += 1
        # return res

# Approach 2: DFS -- O(n) for time and O(h) for space
        # if not root:
        #     return 0
        # return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

# Approach 1: BFS -- O(n) 
        # queue = deque()
        # if root:
        #     queue.append(root)
        # level = 0
        # while len(queue) > 0:
        #     for i in range(len(queue)):
        #         cur = queue.popleft()
        #         if cur.left:
        #             queue.append(cur.left)
        #         if cur.right:
        #             queue.append(cur.right)
        #     level += 1
        # return level