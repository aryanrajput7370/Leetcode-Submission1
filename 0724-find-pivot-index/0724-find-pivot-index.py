class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
#         total = sum(nums)
# left = 0

# for i in range(len(nums)):
#     right = total - left - nums[i]

#     if left == right:
#         print(i)
#         break

#     left += nums[i]
# else:
#     print(-1)


        total = sum(nums)
        left = 0

        for i in range(len(nums)):
            right = total - left - nums[i]

            if left == right:
                return i
                break
            left += nums[i]
        else:
            return -1