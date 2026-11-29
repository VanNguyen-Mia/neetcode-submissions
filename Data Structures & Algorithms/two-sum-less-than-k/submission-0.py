class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        sums = []
        nums.sort(reverse = True)
        for i in range(len(nums)):
            if nums[i] < k:
                for j in range(i+1, len(nums)):
                    if nums[i] + nums[j] < k:
                        sums.append(nums[i] + nums[j])
                        break
        return max(sums) if len(sums) >= 1 else -1
