class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        
        r = 0
        count = 0

        for n in nums:
            if n == 0 :
                count = 0
            else:
                count+= 1

            if r < count:
                r = count

        return r