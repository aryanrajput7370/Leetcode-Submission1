class Solution:
    def search(self, nums: list[int], target: int) -> int:
        high = len(nums)-1
        low = 0

        while low <= high:
            mid = low + (high-low) // 2

            if  nums[mid] == target:
                return mid
                break
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        else:
            return -1