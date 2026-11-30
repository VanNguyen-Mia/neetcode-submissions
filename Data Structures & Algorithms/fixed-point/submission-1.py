class Solution:
    def fixedPoint(self, arr: List[int]) -> int:
        res = []
        low = 0
        high = len(arr) - 1
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] > mid:
                high = mid - 1
            elif arr[mid] < mid:
                low = mid + 1
            else:
                res.append(mid)
                high = mid - 1
        return min(res) if len(res) > 0 else -1


            
