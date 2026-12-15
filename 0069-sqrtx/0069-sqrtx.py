# class Solution:
#     def mySqrt(self, x: int) -> int:
        # low = 0
        # high = x
        # ans = 0

        # while low <= high:
        #     mid = low + high // 2

        #     if mid * mid <= x:
        #         ans = mid
        #         low = mid + 1
        #     else:
        #         high = mid - 1
        # return ans


        # low = 0
        # high = x // 2 + 1

        # while low <= high:
        #     mid = low + high // 2

        #     if mid * mid == x:
        #         return mid
        #     elif mid * mid < x:
        #         high = mid +1
        #     else:
        #         high = mid - 1

        # return high


class Solution:
    def mySqrt(self, x: int) -> int:
        low = 0
        high = x
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            midsq = mid * mid

            if midsq == x:
                return mid
            elif midsq > x:
                high = mid - 1
            else:
                ans = mid
                low = mid + 1

        return ans