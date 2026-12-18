# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtreeCorrect(self, root, subRoot):
        isCorrect = False
        if not root and not subRoot:
            return True
        elif (root and not subRoot) or (not root and subRoot):
            return False
        

        if root.val == subRoot.val:
            isCorrect = self.isSubtreeCorrect(root.left, subRoot.left) and self.isSubtreeCorrect(root.right, subRoot.right)
        else:
            return False
        return isCorrect

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        isCorrect = False
        if not root and not subRoot:
            return True
        elif (root and not subRoot) or (not root and subRoot):
            return False

        if root.val == subRoot.val:
            print(1, "root.val: ", root.val)
            isCorrect = self.isSubtreeCorrect(root.left, subRoot.left) and self.isSubtreeCorrect(root.right, subRoot.right)

        print(2, ",", "root.val: ", root.val, ", subroot.val: ", subRoot.val if subRoot else None)
        isCorrect = isCorrect  or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

        return isCorrect