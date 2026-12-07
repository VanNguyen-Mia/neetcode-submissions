class Solution:
    def isMajorityElement(self, nums: List[int], target: int) -> bool:
        # Approach 2: Binary search
        def lower_bound(nums, target):
            start = 0 
            end = len(nums) - 1
            index = len(nums)

            while start <= end:
                mid = (start + end) // 2
                if nums[mid] >= target:
                    end = mid - 1
                    index = mid
                else:
                    start = mid + 1
            return index
        
        first_index = lower_bound(nums, target)
        if first_index + len(nums) // 2 < len(nums) and nums[first_index + len(nums) // 2] == target:
            return True
        else:
            return False

            
        

# Approach 1: hash map --> O(n)
        # counts = {}

        # for num in nums:
        #     if num not in counts.keys():
        #         counts[num] = 1
        #     else:
        #         counts[num] += 1

        # if target in counts.keys():
        #     n = counts[target]
        #     if n > len(nums)/2:
        #         return True
        # return False