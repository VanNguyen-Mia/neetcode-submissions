class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:

        fst_ix = 0
        lst_ix = len(nums) - 1
        mid_ix = (lst_ix - fst_ix) // 2
        if len(nums) < 1:
            return

        root = TreeNode(nums[mid_ix])

        root.left = self.sortedArrayToBST(nums[fst_ix:mid_ix])
        root.right = self.sortedArrayToBST(nums[mid_ix+1:lst_ix+1])

        return root