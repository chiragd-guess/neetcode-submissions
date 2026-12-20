
class Solution:
    def search(self, nums: List[int], target: int) -> int:

        lo, hi = 0, len(nums) - 1

        while lo <= hi:
            mid = (lo + hi) // 2
            mid_num = nums[mid]

            if mid_num == target:
                return mid

            elif mid_num < target:
                lo = mid + 1

            else:
                hi = mid - 1

        return -1
