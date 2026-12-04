class Solution:
    def isMajorityElement(self, nums: List[int], target: int) -> bool:
        counts = {}
        for num in nums:
            if num not in counts.keys():
                counts[num] = 1
            else:
                counts[num] += 1
        if target in counts.keys():
            n = counts[target]
            if n > len(nums)/2:
                return True

        return False