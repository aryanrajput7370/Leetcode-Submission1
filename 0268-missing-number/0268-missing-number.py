class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        n = len(nums)
        xor = 0

        for i in range(n + 1):
            xor = xor ^ i
        
        for i in nums:
            xor = xor ^ i

        return xor