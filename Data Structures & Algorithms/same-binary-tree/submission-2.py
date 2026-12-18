# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        Pqueue = deque()
        Qqueue = deque()

        if p and q:
            Pqueue.append(p)
            Qqueue.append(q)
        elif not p and not q:
            return True
        else:
            return False
        
        while Pqueue and Qqueue:
            for i in range(len(Pqueue)):
                nodeP = Pqueue.popleft()
                nodeQ = Qqueue.popleft()

                if nodeP is None and nodeQ is None:
                    continue
                if nodeP is None or nodeQ is None or nodeP.val != nodeQ.val:
                    return False
                Pqueue.append(nodeP.left)
                Pqueue.append(nodeP.right)
                Qqueue.append(nodeQ.left)
                Qqueue.append(nodeQ.right)
        return True


# Approach 1: dfs --> O(n) & O(n) 
        # tree1 = []
        # tree2 = []

        # def dfs(root, tree):
        #     if not root:
        #         tree.append(None)
        #         return

        #     tree.append(root.val)
        #     dfs(root.left, tree)
        #     dfs(root.right, tree)
        #     return tree

        # tree1 = dfs(p, tree1)
        # tree2 = dfs(q, tree2)

        # return True if tree1 == tree2 else False